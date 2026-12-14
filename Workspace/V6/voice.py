import json,numpy as np
from pathlib import Path
from infer import Billu
from model import feats,norm
BLOCK={'NO_ACTION','STOP_CANCEL','UNKNOWN','AMBIGUOUS'}
def features(b,t,c):
 u=np.zeros((4,b.spec['width']),dtype='f')
 total=0;known=0
 for i,seg in enumerate(feats(t,c)):
  ix=[b.vocab[g] for g in seg if g in b.vocab]
  known+=len(ix);total+=len(seg)
  if ix:u[i]=(b.E[ix]*b.scale[ix]).sum(0)/np.sqrt(len(ix))
 h=np.zeros(b.spec['hidden'],dtype='f')
 for x in u:h=np.tanh(x@b.A+h@b.R+b.a)
 z=np.r_[u.sum(0)*.5,h]
 scores=z@b.O+b.o
 by=np.split(scores,np.cumsum(list(map(len,b.labels)))[:-1])
 k,m=[labels[x.argmax()] for labels,x in zip(b.labels,by)][:2]
 if not known or len(t)>160:k,m='ABSTAIN','clarify'
 mx=np.sort(by[0])
 extra=[min(len(t.split()),15)/5,known/max(total,1),mx[-1]/10,(mx[-1]-mx[-2])/5]
 return np.r_[z/max(np.linalg.norm(z),1e-7)*4,extra],k,m
def assess(b,head,t,c):
 x,k,m=features(b,t,c)
 p=float(1/(1+np.exp(-np.clip(x@head['weight']+head['bias'],-60,60))))
 route='review'
 if k in BLOCK or m in ('withhold','refuse'):route='hold'
 elif k=='ABSTAIN' or p<head['threshold']:route='repeat'
 return dict(intent=k,mode=m,route=route,score=round(p,5),execute=False)
if __name__=='__main__':
 import sys
 model=Billu(sys.argv[1]);head=json.loads(Path(sys.argv[2]).read_text())
 assert model.spec['params']==head['base']
 for t in sys.argv[3:]:print(t,assess(model,head,t,{}))
