from measure37 import *
import numpy as np,paired as p,runpy
def shrink(b):
 a=np.frombuffer(b,dtype='<i2')
 rms=np.sqrt((a[:len(a)//320*320].reshape(-1,320).astype(float)**2).mean(axis=1))
 idx=np.flatnonzero(rms>165)
 chunks=[];start=0
 for l,r in zip(idx,idx[1:]):
  if r-l>16:
   chunks.append(a[start:(l+5)*320]);start=(r-4)*320
 chunks.append(a[start:])
 return np.concatenate(chunks).tobytes()
def prepare():
 folder=work/'short37';folder.mkdir(exist_ok=True)
 rows=[]
 for x in generated:
  with wave.open(str(work/'generated37'/(x['pcm_sha256']+'.wav')),'rb') as w:b=w.readframes(w.getnframes())
  reduced=shrink(b)
  assert len(reduced)<=len(b)
  h=hashlib.sha256(reduced).hexdigest()
  with wave.open(str(folder/(h+'.wav')),'wb') as w:
   w.setparams((1,2,16000,0,'NONE','none'));w.writeframes(reduced)
  rows.append(dict(x,pcm_sha256=h,seconds=len(reduced)/32000))
 return rows
rows=prepare()
import paired as p
src=(here/'provider37.py').read_text()
exec(src[:src.index('try:\n old=p.pilot')])
try:
 p.pilot=work/'short37'
 run('short37_pipe',rows[20:],True,False)
 for part,name in [(generated[20:],'cmd37_pipe'),(rows[20:],'short37_pipe')]:
  report[name]=evaluate(part,name)
  print(name,report[name])
finally:
 print(cmd('uninstall',pkg))
 check();report['removed']=True
 (here/'pipe-pause.json').write_text(json.dumps(report,indent=2))
