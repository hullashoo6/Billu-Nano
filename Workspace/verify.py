from pathlib import Path as P
import json,zipfile,hashlib,csv,sys
D=P(sys.argv[1])
index=[]
for v,ns in [('V5',[10,20,28]),('V6',[20,30,40])]:
 for n in ns:
  p=P(f'Releases/Billu-{v}-{n}M.zip')
  with zipfile.ZipFile(p) as z:
   assert set('MODEL.txt README.md Billu.html model.py infer.py comparison.csv data.xz bench.xz'.split())<=set(z.namelist())
   assert not z.testzip()
   b=z.read(f'm{n}.bin')
   h=hashlib.sha256(b).hexdigest()
   assert h==json.loads(z.read(f'pred{n}.json'))['sha256']
   if v=='V6':assert 'vosk-model-small-hi-0.22/am/final.mdl' in z.namelist()
   index.append([p.name,len(b),json.loads(b.split(b'\n',1)[0])['params'],p.stat().st_size,h,hashlib.sha256(p.read_bytes()).hexdigest()])
with open(D/'04 Release rules'/'RELEASE-INDEX.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['Local rebuilt ZIP','Model bytes','Parameters','ZIP bytes','Model SHA256','ZIP SHA256']);w.writerows(index)
print('Verified',len(index),'releases')
