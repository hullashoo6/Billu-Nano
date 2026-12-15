import os,sys,csv,json,hashlib,collections
from pathlib import Path as P
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
base=P.home()/'Billu-Nano/Workspace/V5'
sys.path.insert(0,str(base))
from infer import Billu
p=base/'m20.bin'
sha=hashlib.sha256(p.read_bytes()).hexdigest()
assert sha=='7cb00656d25b73cdb0bdc3d44e8dbe7bb42a5e8e3a017f6fd7172d2a8dd48ecf',sha
net=Billu(p)
out=P('14 Training data/CP08-review-v03');out.mkdir(exist_ok=True)
src=out.parent/'CP08-review-v02'
pred={}
for row in csv.DictReader((src/'blind.csv').open(encoding='utf-8-sig')):
 res=net.score(row['text'])
 assert res['execute'] is False
 pred[row['id']]=[res['intent'],res.get('mode','ABSTAIN')]
assert len(pred)==25000
(out/'predictions.json').write_text(json.dumps(pred))
tot=collections.Counter();same=collections.Counter();both=collections.Counter();dis=collections.Counter()
for line in (src/'candidates.jsonl').open(encoding='utf8'):
 r=json.loads(line);y=r['labels'];k=y['route'];u,m=pred[r['id']]
 tot[k]+=1;same[k]+=k==u;both[k]+=k==u and m==y['mode']
 if k!=u:dis[k,u]+=1
report=dict(model=sha,intent=sum(same.values()),joint=sum(both.values()),by_route={k:[same[k],both[k],tot[k]] for k in tot},missing=sorted(set(tot)-set(net.labels[0])),confusions=dis.most_common(12))
(P(__file__).parent/'comparison.json').write_text(json.dumps(report,indent=2))
print(report)
