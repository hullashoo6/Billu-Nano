from pathlib import Path as P
import numpy as np,scipy.sparse as sp
import csv,re,json,unicodedata,lzma,hashlib,collections,sys
def norm(x):return ' '.join(re.sub(r'[^a-z0-9\u0900-\u097f ]',' ',unicodedata.normalize('NFKC',x.lower()).replace('़','')).split())
def held(root):
 b=root/'02 Benchmarks';r=P.home()/'Billu-Nano';v=b/'CP02-v0.4'
 for p in (v/'inputs.jsonl',b/'CP02-v0.2/cases.jsonl',b/'CP02-v0.2/pilot.jsonl',b/'Pilot-01/pilot.jsonl'):
  for l in p.open(encoding='utf-8-sig'):
   x=json.loads(l)
   for k in ('input','text','command','reconstructed_hindi'):
    if isinstance(x.get(k),str):yield x[k]
   for t in x.get('turns',[]):
    if t.get('user'):yield t['user']
 for p in (r/'V5/bench.xz',r/'Workspace/V5/bench.xz',r/'Workspace/V6/bench.xz'):
  for l in lzma.open(p):yield json.loads(l)['text']
 for p,k in [(r/'Workspace/H008/coverage.csv','utterance'),(v/'prior/device.csv','request'),(v/'prior/Tauji.csv','input')]:
  for x in csv.DictReader(p.open(encoding='utf-8-sig')):yield x[k]
 for line in (v/'prior/social.txt').read_text(encoding='utf8').splitlines():
  for j in (1,3):yield line.split('|')[j]
 yield from ['सात और पाँच कितने होते हैं','बैटरी कितनी बची है','चौदह दिसंबर दो हजार छब्बीस को कौन सा दिन है','बीस दिसंबर दो हजार छब्बीस को कौन सा दिन है']
def grams(t):
 for w in t.split():
  w=' '+w+' '
  for n in (3,4):
   for j in range(max(1,len(w)-n+1)):yield w[j:j+n]
   if len(w)<=n:break
def matrix(texts,ids,weights=None):
 offsets=[0];indexes=[];vals=[]
 for t in texts:
  for g,c in collections.Counter(grams(t)).items():
   if weights is None:ids.setdefault(g,len(ids))
   if g in ids:indexes.append(ids[g]);vals.append(c)
  offsets.append(len(indexes))
 X=sp.csr_matrix((np.array(vals,dtype=np.float32),indexes,offsets),shape=(len(texts),len(ids)))
 if weights is None:weights=(1+np.log((1+len(texts))/(1+np.bincount(X.indices)))).astype(np.float32)
 X.data*=weights[X.indices]
 lengths=np.sqrt(X.multiply(X).sum(axis=1).A1)
 X.data/=np.repeat(np.maximum(lengths,1e-10),np.diff(X.indptr))
 return X,weights
def run(root,out):
 import generate as g
 old=root/'14 Training data/CP08-v01'
 g.bans=set(json.loads((old/'excluded.json').read_text()))|set(json.loads((old/'hold.json').read_text()))|{x['id'] for x in g.lines(old.parent/'CP05-H009-review/quarantine.jsonl')}
 hold=sorted(set(norm(x) for x in held(root) if x))
 ids={};X,w=matrix(hold,ids);T=X.T.tocsr();cache={};g.reject=set()
 print('reserved',len(hold),flush=True)
 for run_id in range(12):
  g.build(root,out)
  data=list(g.lines(out/'candidates.jsonl'))
  def terms(r):
   t=r['inputs']['text'];i=int(r['script']=='roman')
   core=next((t[len(p[i]):] for p in sorted(g.prefix,key=lambda x:-len(x[i])) if p[i] and t.startswith(p[i])),t)
   return set(map(norm,[t,core,*r['inputs']['prior_user']]))
  pending=sorted(set().union(*(terms(r) for r in data))-cache.keys())
  for j in range(0,len(pending),128):
   batch=pending[j:j+128];Q,_=matrix(batch,ids,w)
   scores=(Q@T).max(axis=1).toarray().ravel()
   cache.update(zip(batch,map(float,scores)))
  fail={v for r in data for v in terms(r) if cache[v]>=.85}
  print(run_id,len(pending),len(fail),flush=True)
  if not fail:
   g.write(g.D/'screen.json',dict(held=len(hold),held_sha256=hashlib.sha256('\n'.join(hold).encode()).hexdigest(),max_cosine=max(cache[v] for r in data for v in terms(r)),removed_forms=len(g.reject),sha256=g.sha(out/'candidates.jsonl')))
   return
  g.reject.update(fail)
 raise ValueError('not converged')
if __name__=='__main__':run(P(sys.argv[1]),P(sys.argv[2]))