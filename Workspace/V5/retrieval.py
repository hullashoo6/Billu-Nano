from infer import Billu
from model import feats, read
from pathlib import Path as P
import numpy as np,json,sys
_,_,native,_,novel,extra=read('data.xz')
for n in sys.argv[1:]:
 b=Billu('m'+n+'.bin')
 def vec(t):
  u=np.zeros((4,b.spec['width']),dtype='f')
  for j,seg in enumerate(feats(t,{})):
   ix=[b.vocab[k] for k in seg if k in b.vocab]
   if ix:u[j]=(b.E[ix]*b.scale[ix]).sum(0)/np.sqrt(len(ix))
  h=np.zeros(b.spec['hidden'],dtype='f')
  for v in u:h=np.tanh(v@b.A+b.a+h@b.R)
  z=np.r_[u.sum(0)*.5,h]
  return z/max(np.linalg.norm(z),1e-7)
 pool=native+extra
 texts={t for r in pool for t in [r['hi']]+r['examples']}|{r[0] for r in novel}
 V={t:vec(t) for t in texts}
 P('vectors'+n+'.json').write_text(json.dumps({t:x.tolist() for t,x in V.items()}))
P('probes.json').write_text(json.dumps([native,extra,novel],ensure_ascii=False))
