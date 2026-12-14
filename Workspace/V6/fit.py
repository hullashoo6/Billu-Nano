import torch
torch.set_num_threads(2)
from collections import Counter
def fit(b,speech,clean):
 examples=[];labels=[];weights=[];counts=Counter()
 for source,t,key in speech+clean:
  x,k,m=features(b,t,{})
  y=int(key not in BLOCK and key==k and m not in ('withhold','refuse'))
  examples.append(x);labels.append(y);weights.append(1 if source=='text' else 6)
  counts[source+str(y)]+=1
 X=torch.tensor(np.stack(examples),dtype=torch.float32);Y=torch.tensor(labels,dtype=torch.float32)
 W=torch.tensor(weights,dtype=torch.float32)
 W=W/torch.where(Y>0,W[Y>0].sum(),W[Y==0].sum())
 w=torch.zeros(X.shape[1],requires_grad=True);a=torch.zeros((),requires_grad=True)
 opt=torch.optim.LBFGS([w,a],max_iter=80,line_search_fn='strong_wolfe')
 def closure():
  opt.zero_grad()
  loss=torch.nn.functional.binary_cross_entropy_with_logits(X@w+a,Y,weight=W,reduction='sum')+.004*w.square().sum()
  loss.backward()
  return loss
 opt.step(closure)
 return dict(base=b.spec['params'],weight=w.detach().tolist(),bias=float(a.detach()),counts=dict(counts),threshold=.7)
for path in Path('/kaggle/input').rglob('brain.bin'):
 model=Billu(path)
 n=round(model.spec['params']/1e6)
 if n in (20,30,40) and model.spec['version']==6:
  result=fit(model,rows['speech'],rows['clean'])
  Path('guard%d.json'%n).write_text(json.dumps(result))
  print(n,result['counts'],flush=True)
assert len(list(Path('.').glob('guard*.json')))==3
