from pathlib import Path as P
import sys,hashlib,json,csv,collections,random,unicodedata,os,zipfile,time
B=P('14 Training data');D=P(__file__).parent;O=B/'CP08-100K-v05';O.mkdir(exist_ok=True)
sys.path.insert(0,str(B/'CP08-v03'))
from recover import recovered,held,norm,canon,masks,matrix,digest,root,np
def lines(p):
 with p.open(encoding='utf-8-sig') as f:yield from map(json.loads,f)
def read(p):return p.read_text(encoding='utf-8-sig')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True),encoding='utf8')
def check(x,n='invariant'):
 if not x:raise ValueError(n)
def inventory():
 s={norm(t) for t in held(root) if t}
 for _,texts in recovered():s.update(norm(t) for t in texts if t)
 check(len(s)==71709 and digest('\n'.join(sorted(s)))==json.loads(read(B/'CP08-v03/report.json'))['set_hash'])
 for r in csv.DictReader((B/'CP08-v03/companion.psv').open(encoding='utf8'),delimiter='|'):
  s.update(norm(r[k]) for k in ['prior','user'] if r[k])
 check({digest(t) for t in s}==set(read(B/'CP08-review-v03/exclude.sha256').splitlines()))
 forbidden=set()
 for n in ['excluded','hold']:forbidden.update(json.loads(read(B/f'CP08-v01/{n}.json')))
 forbidden.update(r['id'] for r in lines(B/'CP05-H009-review/quarantine.jsonl'))
 for n in ['v01','v02']:forbidden.update(json.loads(read(B/f'CP08-v03/{n}-hold.json')))
 old=set()
 for path in ['CP03-v1.2/candidate.jsonl','CP05-H009-review/additions.jsonl','CP08-review-v02/candidates.jsonl','CP08-review-v04/companion.jsonl']:
  for r in lines(B/path):
   t=norm(r['text'] if 'text' in r else r['inputs']['text'])
   old.add(t)
   if r['id'] in forbidden:s.add(t)
 return s,old,forbidden
def scan():
 from scenarios import pool
 s,old,forbidden=inventory()
 idx={k for t in s for k in masks(t)}
 ids={};X,w=matrix(sorted(s),ids);T=X.T.tocsr()
 forms=set();seen=old.copy();plan=[];counts=collections.Counter()
 for tag,n,f in pool():
  r=random.Random(tag+'v05')
  target=n+max(36,n//100)
  local=set()
  for attempt in range(400000):
   row=f(r,attempt%2)
   if not row:continue
   text,history,*_=row
   v=norm(text)
   if v in seen or v in s:continue
   seq=[v]+[norm(x['user']) for x in history]
   if any(x in s or any(y in idx for y in masks(x)) for x in seq):continue
   seen.add(v);forms.update(seq);local.add(v)
   plan.append((tag,n,row))
   if len(local)==target:break
  check(len(local)==target,(tag,len(local),target));print(tag,len(local),flush=True)
 forms=sorted(forms);print('forms',len(forms),flush=True)
 cache=O/'screen-cache.json'
 version=digest('\n'.join(sorted(s)))
 scores={}
 if cache.exists():
  saved=json.loads(read(cache))
  if saved['version']==version:scores=saved['scores']
 pending=[x for x in forms if digest(x) not in scores]
 for j in range(0,len(pending),128):
  batch=pending[j:j+128];Q,_=matrix(batch,ids,w)
  for key,val in zip(batch,(Q@T).max(axis=1).toarray().ravel()):scores[digest(key)]=float(val)
  if j%8192==0:print('checked',j,flush=True);put(cache,dict(version=version,scores=scores))
 put(cache,dict(version=version,scores=scores))
 used=[];rejected=0;high=0
 for tag,n,row in plan:
  if counts[tag]>=n:continue
  t,h,y,g,lang,locale=row
  v=max(scores[digest(norm(x))] for x in [t]+[a['user'] for a in h])
  if v>=.85:rejected+=1;continue
  high=max(high,v);counts[tag]+=1
  x={'text':t,'history':h}
  used.append(dict(id=digest(json.dumps(x,sort_keys=True,ensure_ascii=False))[:24],inputs=x,labels=y,source='original_cp08_v05',track=tag,split_group=g,script=lang,locale_hint=locale))
 print(counts,'cosine holds',rejected,flush=True)
 check(len(used)==65149,len(used))
 put(D/'screen-report.json',dict(historical_and_modern=71709,with_companion=71740,all_reference_forms=len(s),blocked_ids=len(forbidden),max_retained_cosine=high,cosine_skips=rejected,track_counts=counts))
 with (O/'new.jsonl').open('w',encoding='utf8',newline='\n') as f:
  for x in used:print(json.dumps(x,ensure_ascii=False),file=f)
if __name__=='__main__':scan()
