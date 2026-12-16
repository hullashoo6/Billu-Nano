from names41 import *
from score import words,dist
import statistics,math
rows=json.loads((work/'names41/manifest.json').read_text())
assert len(rows)==len(names)==30
device=json.loads((here/'device.json').read_text())
assert device['removed'] and device['vosk']==device['vaani']==30
details=[];metrics={}
def norm(s):return ' '.join(words(s))
for m in ['vaani','vosk']:
 times=[];exact=[];full=[];cross=[];empty=[];tokens=edits=0
 for i,(name,x) in enumerate(zip(names,rows)):
  h=x['pcm_sha256']
  with wave.open(str(work/'names41'/(h+'.wav')),'rb') as f:assert hashlib.sha256(f.readframes(f.getnframes())).hexdigest()==h
  y=json.loads((work/('names41_'+m)/(h+'.json')).read_text())
  ref=norm(x['transcript']);hyp=norm(y['text'])
  assert ref==norm(name+' को फोन करो')
  times.append(y['ms']);tokens+=len(ref.split());edits+=dist(ref.split(),hyp.split())
  hits=[n for n in names if ' '+norm(n)+' ' in ' '+hyp+' ']
  if name in hits:exact.append(i)
  if hyp==ref:full.append(i)
  if any(n!=name for n in hits):cross.append(i)
  if not hyp:empty.append(i)
  if m=='vaani':details.append(dict(name=name,pcm=h))
  details[i][m]=dict(text=hyp,ms=y['ms'],matches=hits)
 metrics[m]=dict(name=exact,full=full,other_name=cross,empty=empty,median=statistics.median(times),p95=sorted(times)[28],edits=edits,words=tokens)
a,b=[set(x['name']) for x in metrics.values()]
print('both',len(a&b),'neither',len(set(range(30))-a-b))
for m,g in metrics.items():print(m,{k:len(v) if isinstance(v,list) else v for k,v in g.items()})
(here/'score41.json').write_text(json.dumps(dict(metrics=metrics,details=details),indent=2))
for i,d in enumerate(details):
 if i not in a&b:print(d['name'],'|',d['vaani']['text'],'|',d['vosk']['text'])
