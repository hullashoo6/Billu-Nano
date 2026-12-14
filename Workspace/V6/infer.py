"""CPU-only INT8 research reader. Never dispatches a command."""
import numpy as np,json,sys,time
from pathlib import Path
from model import feats
class Billu:
 def __init__(self,path):
  self.buf=b=Path(path).read_bytes();n=b.index(10);self.spec=json.loads(b[:n]);p=n+1
  def array(t,n):
   nonlocal p
   r=np.frombuffer(b,t,n,p);p+=r.nbytes;return r
  def layer(h,w,bias):
   return array('i1',h*w).reshape(h,w),array('<f4',h)[:,None],array('<f4',h) if bias else 0
  s=self.spec;self.vocab=s['vocab'];self.labels=s['classes'];w=s['width'];h=s['hidden']
  self.E,self.scale,_=layer(len(self.vocab)+1,w,False)
  def dense(h,w,bias=True):
   x,s,b=layer(h,w,bias);return (x*s).T,b
  self.A,self.a=dense(h,w);self.R,_=dense(h,h,False);self.O,self.o=dense(sum(map(len,self.labels)),w+h)
  assert p==len(b)
 def score(self,t,c=None):
  if not t.strip() or len(t)>160:return {'execute':False,'intent':'ABSTAIN'}
  u=np.zeros((4,self.spec['width']),dtype='f');known=0
  for j,seg in enumerate(feats(t,c or {})):
   ix=[self.vocab[k] for k in seg if k in self.vocab]
   if ix:u[j]=(self.E[ix]*self.scale[ix]).sum(0)/np.sqrt(len(ix));known+=len(ix)
  if not known:return {'execute':False,'intent':'ABSTAIN'}
  h=np.zeros(self.spec['hidden'],dtype='f')
  for v in u:h=np.tanh(v@self.A+self.a+h@self.R)
  logits=np.r_[u.sum(0)*.5,h]@self.O+self.o
  parts=np.split(logits,np.cumsum(list(map(len,self.labels)))[:-1])
  tags=[labels[z.argmax()] for labels,z in zip(self.labels,parts)]
  out=dict(intent=tags[0],mode=tags[1],execute=False)
  if tags[0]=='COMPOUND':out['sequence']=tags[-2:]
  return out
if __name__=='__main__':
 b=Billu(sys.argv[1])
 for s in sys.argv[2:]:print(s,b.score(s))
