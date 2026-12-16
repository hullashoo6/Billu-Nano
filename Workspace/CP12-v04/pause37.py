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
def main():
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
 p.pilot=folder
 p.sample=list({x['pcm_sha256']:x for x in rows}.values())
 sys.argv=['sherpa.py','indic','stream']
 runpy.run_path(str(here/'sherpa.py'),run_name='__main__')
 out={'changed':sum(x['seconds']!=y['seconds'] for x,y in zip(rows,generated))}
 for name in ['indic','stream']:
  out[name]={}
  for key,part in [('single',slice(0,20)),('paused',slice(20,30))]:
   out[name][key]={}
   for lbl,r in [('raw',generated),('short',rows)]:
    m=evaluate(r[part],name)
    out[name][key][lbl]=[m['edits'],m['words'],m['exact'],sum(m['suffix']),m['missing_mat']]
 print(out)
 (here/'pause.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':main()
