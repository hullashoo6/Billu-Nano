import shutil
from merge import *
import io
name='Billu-CP08-250000.jsonl'
bundle=O/'Billu-CP08-250000.zip'
def validate(stream):
 counts={k:collections.Counter() for k in ['track','script','source','task']}
 ids=set();seq=set();prompts=set();new=set();old=set();skips=set(json.loads(read(O/'excluded-legacy-ids.json')))
 baseids={v['id'] for v in lines(first)}
 state=0
 for line in stream:
  r=json.loads(line);i=r['id'];s=key(r);x=r['inputs'];y=r['labels']
  check(i not in ids and s not in seq and i not in skips,('duplicate/held',i))
  ids.add(i);seq.add(s)
  check(r['execute'] is False and r['persist'] is False and r['review_status']=='pending_independent_review')
  check(set(x)=={'text','history'} and x['text'].strip())
  check(all(set(h)=={'billu','user'} for h in x['history']))
  t=clean(x['text']);prompts.add(t)
  if r['task']=='routing':check(y['route'] and y['mode'])
  else:check(r['task']=='dialogue' and y['act'] and isinstance(y['reply'],str))
  if r['source']=='original_cp08_v06':
   check(t not in new and y['reply'].strip());new.add(t)
   z=y['session_state']
   if r['track']=='clock':
    n=z['start']+z['delta'];check('%02d:%02d'%divmod(n,60)==z['result'] and z['result'] in y['reply'])
   if r['track']=='shopping':
    n=z['quantity']*z['unit'];check(z['result']==(n if z['limit'] is None else z['limit']-n) and str(z['result']) in y['reply'])
  else:old.add(t)
  if r['track']=='legacy' and r['legacy_metadata']['context']:state+=1
  for field,c in counts.items():c[r[field]]+=1
 check(len(ids)==len(seq)==250000 and baseids<=ids)
 check(len(new)==48102 and not old&new and counts['track']['legacy']==101898)
 check(len(skips)==14532)
 return dict(total=len(ids),unique_user_turn_sequences=len(seq),distinct_final_prompts=len(prompts),new_prompts=len(new),legacy_context_review=state,native_approvals=0,**counts)
def verify_archive():
 with zipfile.ZipFile(bundle) as z:
  check(z.testzip() is None)
  for l in z.read('SHA256SUMS').decode().splitlines():
   expected,k=l.split('  ');digest1=hashlib.sha256()
   with z.open(k) as f:
    for part in iter(lambda:f.read(1048576),b''):digest1.update(part)
   check(digest1.hexdigest()==expected==sha(O/k))
  with z.open(name) as f:report=validate(f)
  check(report==json.loads(z.read('counts.json')))
 print('ZIP reopened and checked',bundle.stat().st_size,sha(bundle),flush=True)
def build():
 check(sha(first)==json.loads(read(B/'CP08-v05/artifacts.json'))[first.name])
 check(len(set(v['id'] for v in lines(cp)))==116430)
 retained=set(v['id'] for v in lines(O/'retained.jsonl'))
 excluded=set(json.loads(read(O/'excluded-legacy-ids.json')))
 check(not retained&excluded and retained|excluded=={v['id'] for v in lines(cp)})
 rng=random.Random(2406);selections=collections.defaultdict(list);counts=collections.Counter()
 order=[0]*100000+[1]*101898+[2]*48102
 rng.shuffle(order);sources=[lines(p) for p in (first,O/'retained.jsonl',O/'extra.jsonl')]
 tmp=O/'combined.tmp'
 with tmp.open('w',encoding='utf8',newline='\n') as f:
  for j in order:
   r=next(sources[j]);group=r['track'];counts[group]+=1
   if len(selections[group])<40:selections[group].append(r)
   else:
    pos=rng.randrange(counts[group])
    if pos<40:selections[group][pos]=r
   print(json.dumps(r,ensure_ascii=False,sort_keys=True,separators=(',',':')),file=f)
 check(all(next(it,None) is None for it in sources))
 with tmp.open('rb') as f:report=validate(f)
 print(report,flush=True)
 tmp.replace(O/name)
 put(D/'counts.json',report)
 def safe(t):return "'"+t if t.startswith(('=','+','-','@')) else t
 with (O/'sample.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['id','track','history','user','target','suggested_reply','meaning_ok','natural','notes'])
  for group,records in sorted(selections.items()):
   for r in records:
    x=r['inputs'];y=r['labels']
    w.writerow([r['id'],group,json.dumps(x['history'],ensure_ascii=False),safe(x['text']),y.get('route',y.get('act')),safe(y.get('reply',y.get('say','')) or ''),'','',''])
 for k in ['counts.json','reconciliation.json','DATASET.md','new-report.json']:shutil.copyfile(D/k,O/k)
 paths=[name,'counts.json','sample.csv','DATASET.md','reconciliation.json','new-report.json','excluded-legacy-ids.json']
 (O/'SHA256SUMS').write_text(''.join(sha(O/k)+'  '+k+'\n' for k in paths),encoding='ascii')
 with zipfile.ZipFile(bundle,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for k in paths+['SHA256SUMS']:z.write(O/k,k)
 verify_archive()
 put(D/'artifacts.json',{k:sha(O/k) for k in paths+['SHA256SUMS',bundle.name]})
if __name__=='__main__':build()
