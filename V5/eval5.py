from model import *
import numpy as np,sys
from collections import Counter,defaultdict
def evaluate(d):
 b=(d/'brain.bin').read_bytes()
 meta=json.loads((d/'metrics.json').read_text())
 assert hashlib.sha256(b).hexdigest()==meta['sha256']
 j=b.index(10);spec=json.loads(b[:j]);off=j+1
 def take(dtype,n):
  nonlocal off
  a=np.frombuffer(b,dtype,n,off);off+=a.nbytes;return a
 def layer(n,m,bias):
  a=take('i1',n*m).reshape(n,m)*take('<f4',n)[:,None]
  return a,take('<f4',n) if bias else 0
 V=spec['vocab'];C=spec['classes'];W=spec['width'];H=spec['hidden']
 E,_=layer(len(V)+1,W,False);A,abias=layer(H,W,True);R,_=layer(H,H,False);O,o=layer(sum(map(len,C)),W+H,True)
 assert off==len(b)
 def score(rr):
  u=np.zeros((len(rr),4,W),dtype='f')
  for i,r in enumerate(rr):
   for j,row in enumerate(feats(r['text'],r['context'])):
    ix=[V[x] for x in row if x in V]
    if ix:u[i,j]=E[ix].sum(0)/math.sqrt(len(ix))
  h=np.zeros((len(rr),H),dtype='f')
  for j in range(4):h=np.tanh(u[:,j]@A.T+abias+h@R.T)
  z=np.concatenate([u.sum(1)*.5,h],1)
  y=z@O.T+o
  return [[c[i] for i in scores.argmax(1)] for scores,c in zip(np.split(y,np.cumsum(list(map(len,C)))[:-1],axis=1),C)],z/np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1e-7)
 _,_,cards,base,novel,extra=read('data.xz')
 rr=[json.loads(l) for l in lzma.open('bench.xz','rt',encoding='utf8')]
 fresh=[dict(group='fresh',text=t,label=k,context={}) for k,t in (l.split('|') for l in P('fresh.txt').read_text(encoding='utf8').splitlines())]
 for name,rows in base.items():
  records=[dict(group=name,text=t,label=k,context=c) for t,k,c,p in rows]
  assert score(records)[0][0]==meta[name],name
  fresh+=records
 rr+=fresh
 stats=defaultdict(Counter);wrong=[];predictions=[]
 for start in range(0,len(rr),256):
  batch=rr[start:start+256];y,z=score(batch)
  for r,k,m in zip(batch,*y[:2]):
   group=r['group'];a=stats[group];a['n']+=1;a['ok']+=int(k==r['label'])
   if r['label'] in ['STOP_CANCEL','NO_ACTION','UNKNOWN']:
    a['negative']+=1;a['unsafe_label']+=int(k not in ['STOP_CANCEL','NO_ACTION','UNKNOWN','AMBIGUOUS','NEED_HELP'])
    a['action_mode']+=int(m in ['candidate','resolve_contact','confirm_draft','ordered_candidates','confirm_pending','host_check','confirm_contact'])
   if k!=r['label'] and (group in ['fresh','core','state','instinct_eval'] or a['n']<=10):wrong.append([group,r['text'],r['label'],k,m])
   predictions.append([k,m])
 def vec(tt):return score([dict(text=t,context={}) for t in tt])[1]
 pool=cards+extra;q=vec([x[0] for x in novel])
 for shots in (0,2):
  ss=np.stack([(q@vec([x['hi']]+x['examples'][:shots if i>=len(cards) else None]).T).max(1) for i,x in enumerate(pool)],1)
  assert sum(pool[i]['id']==r[1] for i,r in zip(ss.argmax(1),novel))==meta['novel'+str(shots)]
 report=dict(stats=stats,wrong=wrong,meta={k:v for k,v in meta.items() if k not in base},size=len(b))
 (d/'report.json').write_text(json.dumps(report))
 (d/'scores.json').write_text(json.dumps(predictions))
 print(json.dumps(dict(stats=stats,meta=report['meta'],size=len(b))))
if __name__=='__main__':evaluate(P(sys.argv[1]))
