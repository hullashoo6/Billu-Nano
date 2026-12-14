import tarfile,sys,numpy as np
from pathlib import Path as P
# Google FLEURS, CC BY 4.0. First 8 Hindi dev clips in archive order. Convert float audio to PCM16.
d={x.split('\t')[1]:x.split('\t')[2] for x in P(sys.argv[2]).read_text(encoding='utf8').splitlines()}
with tarfile.open(sys.argv[1],'r|gz') as t,open('fleurs.bin','wb') as out,open('clips.txt','w',encoding='utf8') as lst:
 for i,x in enumerate(t):
  if x.isdir():continue
  n=x.name.split('/')[-1];raw=t.extractfile(x).read()
  assert raw[20:28]==bytes([3,0,1,0,128,62,0,0])
  j=raw.index(b'data')+8
  pcm=np.clip(np.frombuffer(raw[j:],'<f4')*32767,-32768,32767).astype('<i2').tobytes()
  print(n,file=lst);out.write((d[n]+'\tNO_ACTION\t'+str(len(pcm))+'\n').encode()+pcm)
  if i==8:break
