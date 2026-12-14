import sys,json,collections
from pathlib import Path as P
from infer import Billu
for name in sys.argv[1:]:
 model=Billu(name)
 if model.spec['version']==5:
  import infer,importlib.util
  s=importlib.util.spec_from_file_location("old","old.py")
  m=importlib.util.module_from_spec(s);s.loader.exec_module(m);infer.feats=m.feats
 else:
  import infer
  from model import feats
  infer.feats=feats
 counts=collections.defaultdict(lambda:[0,0]);pred=[]
 def one(group,text,k):
  y=model.score(text)
  counts[group][0]+=int(y['intent']==k);counts[group][1]+=1
  return y
 for i,t,k in json.loads(P('external.json').read_text(encoding='utf8')):
  y=one(k,t,k);pred.append([i,k,y['intent']])
 counts['external']=[sum(v[j] for v in counts.values()) for j in range(2)]
 for file in ['phone20','limited20']:
  for line in open(file+'.txt',encoding='utf8'):
   if line.startswith('AUDIO'):
    _,t,k,_,s,*_=line.split('\t')
    if file=='phone20':one('clean',t,k)
    one(file,s,k)
 print(name,dict(counts))
 P('transfer'+str(model.spec['version'])+'-'+P(name).stem+'.json').write_text(json.dumps(dict(counts=counts,predictions=pred)))
