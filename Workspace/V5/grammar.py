import json,random,re
from model import read
from pathlib import Path
def phrases():
 d=read('data.xz')[0];rng=random.Random(18);rng.shuffle(d);groups={}
 for t,k,c,*_ in d:
  if c or not 2<=len(t.split())<=9 or re.search('[^ऀ-ॿ ]',t):continue
  if len(groups.setdefault(k,[]))<7:groups[k].append(t)
 return sum(groups.values(),[])+['[unk]']
p=phrases();Path('grammar.json').write_text(json.dumps(p,ensure_ascii=False));print(len(p))
