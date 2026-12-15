from pathlib import Path as P
import sys,zipfile,json,hashlib,csv,collections,random,io,unicodedata
D=P(__file__).parent;B=P('14 Training data');old=B/'CP08-review-v04';O=B/'CP08-100K-v05'
name='Billu-CP08-100000.jsonl'
def check(x,msg='validation failed'):
 if not x:raise ValueError(msg)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return p.read_text(encoding='utf-8-sig')
def rows(p):
 with p.open(encoding='utf-8-sig') as f: yield from map(json.loads,f)
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf8')
def canonical(s):return ' '.join(unicodedata.normalize('NFKC',s).casefold().split())
def adapt(r):
 route='route' in r['labels'];x=r['inputs'];y=r['labels'].copy()
 if route:
  history=[dict(user=t,billu=None) for t in x['prior_user']]
  check(r['execute'] is False)
 else:
  history=x['history'];check(y.pop('execute') is False and y.pop('persist') is False)
 group=r.get('split_group',r.get('family'))
 return dict(id=r['id'],source=r['source'],task='routing' if route else 'dialogue',track=r.get('track','routing' if route else 'companion_v04'),script=r['script'].lower(),locale_hint=r.get('locale_hint',r.get('regional_cue','hi')),split_group=group,inputs=dict(text=x['text'],history=history),labels=y,execute=False,persist=False,review_status='pending_independent_review')
def verify(src):
 unique=set();seen=set();texts=set();newtexts=set();stats={k:collections.Counter() for k in ['source','task','track','script','locale_hint','act_or_route']};answers=set();groups=set();quiet=0;seenold=set()
 for line in src:
  r=json.loads(line);i=r['id'];check(i not in unique);unique.add(i)
  check(r['execute'] is False and r['persist'] is False and r['review_status']=='pending_independent_review')
  x=r['inputs'];y=r['labels'];t=x['text'];h=x['history'];check(set(x)=={'text','history'} and t.strip() and len(h)<=3)
  check(all(set(v)=={'user','billu'} and v['user'].strip() for v in h))
  check('{' not in t and '}' not in t)
  key=tuple(canonical(v['user']) for v in h)+(canonical(t),)
  check(key not in seen,('input collision',i));seen.add(key)
  texts.add(key[-1])
  if r['source']=='original_cp08_v05':
   check(key[-1] not in newtexts);newtexts.add(key[-1])
  else:seenold.add(key[-1])
  groups.add(r['split_group'])
  if r['task']=='dialogue':
   act=y['act'];reply=y['reply']
   check(isinstance(reply,str) and '{' not in reply and '}' not in reply)
   check((reply=='')==(act in ('quiet','silence')) and (y['gesture']=='quiet')==(reply==''))
   quiet+=not reply
   if reply:answers.add(reply)
   if act=='recall_recent':check(len(h)==2)
   if act=='admit_unknown':check('नहीं' in reply)
   if act=='draft_no_send':check(h and 'आप' in reply)
   if act=='correct_no_write':check('नहीं' in reply)
   if act=='tell_story':check('बिल्लू' in reply)
  else:
   act=y['route'];check(y['mode'] in ['candidate','clarify','withhold','resolve_contact','revise_pending','reply'])
  for k,c in stats.items():c[act if k=='act_or_route' else r[k]]+=1
 check(len(unique)==len(seen)==100000 and len(newtexts)==65149 and not newtexts&seenold)
 check(stats['task']=={'dialogue':75709,'routing':24291})
 return dict(total=len(seen),unique_final_prompts=len(texts),unique_new_prompts=len(newtexts),unique_nonempty_replies=len(answers),silent_turns=quiet,split_groups=len(groups),independent_signoffs=0,**stats)
def build():
 pins=json.loads(read(B/'CP08-v04/outputs.json'))
 files=[old/'reviewed-pool.jsonl',old/'companion.jsonl',O/'new.jsonl']
 for p in files[:2]:check(sha(p)==pins[p.name])
 ids=set(read(B/'CP08-review-v03/v02-retained.ids').splitlines())
 check({x['id'] for x in rows(files[0])}==ids)
 data=[adapt(r) for f in files for r in rows(f)]
 check(len(data)==100000)
 random.Random(23015).shuffle(data)
 tmp=O/'checked.tmp'
 with tmp.open('w',encoding='utf8',newline='\n') as f:
  for r in data:print(json.dumps(r,ensure_ascii=False,sort_keys=True,separators=(',',':')),file=f)
 del data
 with tmp.open('rb') as f:report=verify(f)
 tmp.replace(O/name);report['sha256']=sha(O/name)
 write(O/'counts.json',report);write(D/'counts.json',report)
 distribution=collections.Counter()
 with (O/'review-sample.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['id','prior_turns','text','expected_route_or_act','reply','meaning_ok','natural_hindi','comments'])
  for r in rows(O/name):
   k=(r['track'],r['script'])
   if distribution[k]>=50:continue
   distribution[k]+=1
   x=r['inputs'];y=r['labels'];w.writerow([r['id'],json.dumps(x['history'],ensure_ascii=False),x['text'],y.get('route',y.get('act')),y.get('reply',''),'','',''])
 check(sum(distribution.values())==1000)
 paths=[name,'counts.json','review-sample.csv','README.md']
 (O/'README.md').write_bytes((D/'DATASET.md').read_bytes())
 (O/'SHA256SUMS').write_text(''.join(sha(O/k)+'  '+k+'\n' for k in paths),encoding='ascii')
 archive=O/'Billu-CP08-100000.zip'
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for k in paths+['SHA256SUMS']:z.write(O/k,k)
 with zipfile.ZipFile(archive) as z:
  check(z.testzip() is None)
  for k in paths:check(hashlib.sha256(z.read(k)).hexdigest()==sha(O/k))
  with z.open(name) as f:check(verify(f)['total']==100000)
 write(D/'artifacts.json',{k:sha(O/k) for k in paths+[archive.name,'SHA256SUMS','new.jsonl']})
 print('VERIFIED',report['total'],report['task'],report['script'],report['unique_final_prompts'],report['unique_nonempty_replies'],report['silent_turns'],archive.stat().st_size,sha(archive))
if __name__=='__main__':build()
