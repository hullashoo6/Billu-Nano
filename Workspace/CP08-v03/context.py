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
basepred=json.loads((out/'predictions.json').read_text())
scores=collections.defaultdict(collections.Counter)
for line in (src/'candidates.jsonl').open(encoding='utf8'):
 r=json.loads(line);x=r['inputs'];t=x['text']
 if not x['prior_user']:continue
 prev=x['prior_user'][0]
 if 'alarm' in prev or 'अलार्म' in prev:pending='SET_ALARM'
 elif 'फोन' in prev or 'phone' in prev:pending='CALL_CONTACT'
 else:raise ValueError('unexpected prior')
 k=r['labels']['route']
 for age in (5,120):
  z=net.score(t,{'pending':pending,'age_seconds':age});assert z['execute'] is False
  row=scores[k+'/'+str(age)];row['total']+=1
  row['text_only']+=basepred[r['id']][0]==k
  row['intent']+=z['intent']==k
  row['revise_mode']+=z['mode']=='revise_pending'
  row['new_request']+=z['intent']==pending
print(dict(scores))
(P(__file__).parent/'context.json').write_text(json.dumps(scores,indent=2))
