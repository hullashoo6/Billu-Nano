from pathlib import Path as P
import hashlib,csv,json,collections,random,unicodedata,sys
D=P(__file__).parent
q=P('14 Training data/CP08-review-v04')
def read(p):return p.read_text(encoding='utf-8-sig')
def records(f):return list(map(json.loads,read(f).splitlines()))
def check(c):
 if not c:raise ValueError('Review integrity failed')
def key(x):return ' '.join(unicodedata.normalize('NFKC',x).casefold().split())
def verify():
 rows=records(q/'companion.jsonl');prior=records(q/'reviewed-pool.jsonl')
 check(len(prior)==24291 and len(rows)==10560)
 check({x['id'] for x in prior}==set(read(q.parent/'CP08-review-v03/v02-retained.ids').splitlines()))
 seen=set();events=[];prefs=[];groups=collections.defaultdict(list)
 prompts={key(x['inputs']['text']) for x in prior}
 check(len({x['id'] for x in rows})==len(rows))
 check(len(list(csv.DictReader((q/'ai-review.csv').open(encoding='utf-8-sig'))))==199)
 for r in rows:
  y=r['labels'];x=r['inputs'];h=x['history'];t=x['text'];act=y['act'];reply=y['reply']
  check(not y['execute'] and not y['persist'] and not r['speaker'] and len(h)<=3)
  check(set(x)=={'text','history'} and all(set(u)=={'user','billu'} for u in h))
  k=tuple([key(u['user']) for u in h]+[key(t)])
  check(k not in seen and k[-1] not in prompts);seen.add(k)
  check((not reply)==(act=='silence') and (y['gesture']=='quiet')==(act=='silence'))
  if act in ['listen','no_joke','privacy']:check('?' not in reply and 'म्याऊँ' not in reply)
  if r['split_group'].startswith('event_'):
   events.append(r);check(len(h)>=1)
   if act=='follow_detail':check(len(h)==2)
  else:
   prefs.append(r);groups[(r['split_group'],r['script'],act)].append(r)
   if len(h)==2:
    aa=next(z for z in mapping if h[0]['billu'].endswith(' '+z+'।'))
    bb=next(z for z in mapping if h[1]['billu'].endswith(' '+z+'।'))
    check(aa!=bb)
    check(y['session_state']['preference']==(aa if act=='undo' else bb))
    if act in ('recall_old','undo'):check(aa in reply)
    elif act in ('recall_new','play'):check(bb in reply)
    elif act=='distinguish':check(reply==f'पहले {aa}, फिर {bb}।')
    elif act=='clarify':check(reply.endswith('?'))
    else:raise ValueError(act)
 check(len(events)==960 and len(prefs)==9600)
 rng=random.Random(22);sample=events+sum([rng.sample(s,5) for s in groups.values()],[])
 rng.shuffle(sample);check(len(sample)==1920)
 with (q/'balanced-review.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['id','history','user','candidate_reply','meaning_ok','tone_ok','natural_hindi','regional_feedback','comment','reviewer_code'])
  for r in sample:w.writerow([r['id'],json.dumps(r['inputs']['history'],ensure_ascii=False),r['inputs']['text'],r['labels']['reply'],'','','','','',''])
 print('validated',len(rows),len(prior),len(sample))
mapping=sorted([z.split('/')[0] for line in read(D/'preferences.psv').splitlines() for z in line.split('|')[2:]],key=len,reverse=True)
if __name__=='__main__':verify()