"""Billu Nano E02. Run with Python 3.11+ and NumPy. No remote data."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import json,unicodedata,re,time,hashlib,collections,sys
from pathlib import Path
import numpy as np
def save(name,x):
 Path(name).write_text(json.dumps(x,ensure_ascii=False,separators=(',',':')),encoding='utf8')
def norm(t):
 return ' '.join(unicodedata.normalize('NFKC',t.lower()).replace('।',' ').replace(',',' ').replace('?',' ').replace('!',' ').split())
def grams(t,word):
 for w in norm(t).split():
  yield w
  if not word:
   a='^'+w+'$'
   for n in [2,3,4]:
    for i in range(len(a)-n+1):yield a[i:i+n]
def data(raw):
 splits=[[],[],[]]; labels=[];seen={}
 for line in raw.strip().splitlines():
  k,x=line.split(' ',1); labels.append(k)
  a=x.split('|')
  for j,items in enumerate((a[:-6],a[-6:-3],a[-3:])):
   for t in items:
    z=norm(t)
    if z in seen:raise ValueError((z,k,seen[z]))
    seen[z]=k;splits[j].append([t,k])
 for name,S in zip(['train','validation','test'],splits):save(name+'.json',S)
 return labels,splits
def features(S,vocab,word):
 X=np.zeros((len(S),len(vocab)),np.float32)
 for i,(t,k) in enumerate(S):
  for g in grams(t,word):
   if g in vocab:X[i,vocab[g]]=1
 return X/np.sqrt(np.maximum(X.sum(1,keepdims=True),1))
def forward(X,W):
 return X@W[0] if len(W)==1 else np.maximum(0,X@W[0])@W[1]
def acc(y,z):return round(float(np.mean(y==z.argmax(1))),5)
def fit(X,y,V,v,h,c,seed):
 rng=np.random.default_rng(seed)
 W=[np.zeros((X.shape[1],c),'f')] if not h else [rng.normal(0,.05,(X.shape[1],h)).astype('f'),rng.normal(0,.1,(h,c)).astype('f')]
 m=[np.zeros_like(w) for w in W];r=[w.copy()*0 for w in W]
 best=-1;step=0;history=[]
 for epoch in range(50):
  for batch in np.array_split(rng.permutation(len(X)),5):
   A=X[batch];A=A*(rng.random(A.shape)>.12).astype('f')
   B=np.maximum(0,A@W[0]) if h else A
   z=B@W[-1];p=np.exp(z-z.max(1,keepdims=True));p/=p.sum(1,keepdims=True)
   p[np.arange(len(p)),y[batch]]-=1;p/=len(batch)
   G=[B.T@p]
   if h:G.insert(0,A.T@((p@W[1].T)*(B>0)))
   step+=1
   for w,g,u,q in zip(W,G,m,r):
    u*=.9;u+=.1*g;q*=.999;q+=.001*g*g
    w-=(.025 if h else .065)*(1-.8*epoch/50)*u/(np.sqrt(q)+1e-7)
  z=forward(V,W);a=acc(v,z);history.append(a)
  if a>best:best=a;out=[w.copy() for w in W];be=epoch
  if epoch-be>=12:break
 return out,history
def train(raw):
 labels,(T,V,F)=data(raw)
 y,v,f=[np.array([labels.index(k) for t,k in S]) for S in (T,V,F)]
 summary=[];winner=None
 for name,word,h in [('words',True,0),('linear',False,0),('mlp32',False,32),('mlp96',False,96)]:
  vocab=sorted({g for t,k in T for g in grams(t,word)})
  d={g:i for i,g in enumerate(vocab)}
  X=features(T,d,word);A=features(V,d,word)
  start=time.perf_counter()
  W,hist=fit(X,y,A,v,h,len(labels),1212)
  np.savez(name+'.npz',*W)
  for bits in [32,16,8]:
   q=[];arrays=[]
   for w in W:
    scale=float(np.abs(w).max())/127 if bits==8 else 1
    b=np.round(w/scale).astype('int8') if bits==8 else w.astype('float'+str(bits))
    q.append(b.astype('f')*scale);arrays.append((scale,b.tolist()))
   z=forward(A,q);score=acc(v,z)
   row=dict(id=name+'-'+str(bits),validation=score,params=sum(w.size for w in W),weight_bytes=sum(w.size for w in W)*bits//8,epoch=hist.index(max(hist))+1,history=hist)
   summary.append(row)
   if bits==8:save(name+'.json',dict(version='0.1-E02',labels=labels,vocab=vocab,word=word,weights=arrays))
   key=(score,-row['weight_bytes'])
   if bits==8 and (not winner or key>winner[0]):winner=(key,name,d,word,q)
  print(name,score,len(vocab),round(time.perf_counter()-start,3),flush=True)
  save('experiments.json',summary)
 _,name,d,word,q=winner
 Path('model.json').write_bytes(Path(name+'.json').read_bytes())
 save('choice.json',dict(selected=name,sha256=hashlib.sha256(Path('model.json').read_bytes()).hexdigest(),seed=1212,sizes=list(map(len,[T,V,F])),numpy=np.__version__))
if __name__=='__main__':train(Path('phrases.txt').read_text(encoding='utf-8-sig'))
