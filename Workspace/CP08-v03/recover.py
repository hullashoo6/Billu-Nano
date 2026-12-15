import sys,zipfile,json,hashlib,collections,lzma
from pathlib import Path as P
root=P.cwd();repo=P.home()/'Billu-Nano';dl=P.home()/'Downloads'
sys.path.insert(0,str(root/'14 Training data/CP08-v02'))
from screen import norm,held
def extract(records):
 for r in records:
  for k in ['text','input','command','reconstructed_hindi']:
   if r.get(k):yield r[k]
  for y in r.get('turns',[]):
   if y.get('user'):yield y['user']
def recovered():
 with zipfile.ZipFile(dl/'Billu-Hindi-Hinglish-100K.zip') as z:
  for k in 'dev held valid regression unseen test'.split():
   yield k,[r[0] for r in json.loads(z.read(k+'.json'))]
  yield 'cards',[t for c in json.loads(z.read('evaluation-cards.json'))['cards'] for t in c['examples']]
  yield 'dialogue',list(extract(map(json.loads,z.read('dialogue_test.jsonl').splitlines())))
 yield 'field',list(extract(map(json.loads,(repo/'Workspace/field/field.jsonl').open(encoding='utf-8-sig'))))

 p=repo/'Workspace/V5/data.xz'
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='ec1c6372281243832598bf3f0776a1e3d695014a8322d51b83f7d8013a43808c'
 yield 'instinct_eval',[r[0] for r in json.loads(lzma.open(p).read())[3]['instinct_eval']]
import csv
from screen import matrix,np
from generate import prefix
from sys import path
path.insert(0,str(root/'14 Training data/CP08-v01'))
from overlap import masks,canon
D=P(__file__).resolve().parent
def legacy():
 b=root/'02 Benchmarks';v=b/'CP02-v0.4'
 for p in [b/'CP02-v0.2/cases.jsonl',b/'CP02-v0.2/pilot.jsonl',v/'gold.jsonl']:
  yield from extract(map(json.loads,p.open(encoding='utf-8-sig')))
 for p,k in [(v/'prior/device.csv','request'),(v/'prior/Tauji.csv','input')]:
  for x in csv.DictReader(p.open(encoding='utf-8-sig')):yield x[k]
 for line in (v/'prior/social.txt').read_text(encoding='utf-8-sig').splitlines():
  for j in (1,3):yield line.split('|')[j]
 for ver in ('V5','V6'):
  for line in lzma.open(repo/'Workspace'/ver/'bench.xz'):
   x=json.loads(line);yield x['text'] if isinstance(x,dict) else x[0]
def digest(x):return hashlib.sha256(x.encode()).hexdigest()
def main():
 old=set(norm(x) for x in held(root) if x)
 assert digest('\n'.join(sorted(old)))=='30f6948dd38cd325c11832fd1c43300e5bf5840190bcc3308e076d3c376425da'
 historical=set(norm(x) for x in legacy() if x)
 union=old.copy();counts={};idx=set();exact=set()
 for k,raw in recovered():
  new=set(norm(t) for t in raw if t)
  counts[k]=len(new-union);union.update(new);historical.update(new)
  for t in raw:
   exact.add(canon(t));idx.update(masks(t))
 report=dict(before=len(old),current=len(union),added=counts,legacy_rebuilt=len(historical),modern_only=len(union-historical),historical_gap=71693-len(historical),set_hash=digest('\n'.join(sorted(union))))
 print(report,flush=True)
 report['historical_hash']=digest('\n'.join(sorted(historical)))
 out=root/'14 Training data/CP08-review-v03';out.mkdir(exist_ok=True)
 (out/'recovered.sha256').write_text('\n'.join(sorted(map(digest,union-old))))
 ids={};X,w=matrix(sorted(union),ids);T=X.T.tocsr()
 for name,file in [('v02','CP08-review-v02/candidates.jsonl'),('v01','CP08-pilot-v01/pilot.jsonl')]:
  p=root/'14 Training data'/file
  assert hashlib.sha256(p.read_bytes()).hexdigest()=={'v02':'4a6087a237aea8221bdfa4a532a91b9d201742f533dba940cccad554eecada1f','v01':'d3dd1cac7241bb11205ee784fc3c27d64771cf0e2fb53afc01606bf046a85bd6'}[name]
  refs=collections.defaultdict(set);bad=collections.defaultdict(set);sessions=collections.defaultdict(set);n=0
  for line in p.open(encoding='utf8'):
   r=json.loads(line);n+=1;x=r['inputs'];t=x['text'];i=r['id']
   if r.get('session'):sessions[r['session']].add(i)
   forms=[t,*x['prior_user']]
   if name=='v02':
    for pr in sorted([s for pair in prefix for s in pair if s],key=len,reverse=True):
     if t.startswith(pr):forms.append(t[len(pr):]);break
   for s in forms:
    v=norm(s);refs[v].add(i)
    if v in union or canon(s) in exact:bad[i].add('exact')
    if any(m in idx for m in masks(s)):bad[i].add('one_token')
  keys=sorted(refs)
  for j in range(0,len(keys),128):
   batch=keys[j:j+128];Q,_=matrix(batch,ids,w)
   for key,score in zip(batch,(Q@T).max(axis=1).toarray().ravel()):
    if score>=.85:
     for i in refs[key]:bad[i].add('cosine')
  for group in sessions.values():
   if group.intersection(bad):
    for i in group:bad[i].add('linked_session')
  report[name]=dict(total=n,hold=len(bad),reasons=dict(collections.Counter(v for s in bad.values() for v in s)))
  (D/(name+'-hold.json')).write_text(json.dumps({i:sorted(v) for i,v in bad.items()},sort_keys=True))
  print(name,report[name],flush=True)
 (D/'report.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
