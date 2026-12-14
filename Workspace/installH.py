import sys,zipfile,hashlib,base64,io,lzma,subprocess,shutil,json,csv,os
from pathlib import Path as P
d=P(sys.argv[1]);w=P.cwd();root=d/'03 Handoffs';v=d/'14 Training data';t=v/'CP03-v1.2';h=root/'H002';r=w/'Continuity-H002';r.mkdir(exist_ok=True)
def unpack(key):return lzma.decompress(base64.b64decode(''.join(x.read_text(encoding='utf-8-sig') for x in sorted(w.glob('H002'+key+'*.txt')))))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,b):
 if p.exists():assert p.read_bytes()==b,p
 else:p.write_bytes(b)
def copy(a,b):write(b,a.read_bytes())
def run(p,script,*args):
 x=subprocess.run([sys.executable,'-X','utf8',script,*args],cwd=p,check=True,capture_output=True)
 return x.stdout.decode().strip()
def archive(path,entries):
 if not path.exists():
  with zipfile.ZipFile(path,'x',8) as z:
   for f,n in entries:z.write(f,n)
 with zipfile.ZipFile(path) as z:assert z.testzip()==None
def folder(p,dest,skip=()):
 archive(dest,[(f,f.relative_to(p)) for f in p.rglob('*') if f.is_file() and f.suffix not in ('.wav','.pyc','.log') and f.name not in skip])
with zipfile.ZipFile(io.BytesIO(unpack('kit'))) as z:
 assert z.testzip()==None
 z.extractall(r)
print('Kit OK')
for line in (r/'baseline.sha').read_text().splitlines():
 key,f=line.split();assert sha(P(f))==key,f
print('Six model hashes OK')
t.mkdir(exist_ok=True)
for f in (r/'build').iterdir():copy(f,t/f.name)
copy(v/'CP03-v1.1'/'candidate.jsonl',t/'base.jsonl')
print(run(t,'make.py'));print(run(t,'check.py'))
folder(t,v/'Billu-CP03-v1.2.zip')
b=d/'02 Benchmarks'/'CP02-v0.4'
raw=unpack('part');assert hashlib.sha256(raw).hexdigest()==(r/'verify.txt').read_text()
write(b/'overlap.csv',raw)
if not (b/'quarantine.csv').exists():
 with open(b/'quarantine.csv','w',newline='') as o:
  writer=csv.writer(o);writer.writerow(['id','family','similarity'])
  excluded={x['family'] for x in csv.DictReader(open(b/'family_audit.csv')) if x['excluded']=='1'}
  for x,y in zip(map(json.loads,open(b/'gold.jsonl',encoding='utf8')),csv.DictReader(open(b/'overlap.csv',encoding='utf-8-sig'))):
   if x['family'] in excluded:writer.writerow([x['id'],x['family'],y['nearest_cosine']])
assert len((b/'quarantine.csv').read_text().splitlines())==28301
print('Benchmarks restored')
h.mkdir(exist_ok=True)
for f in (r/'docs').iterdir():copy(f,h/f.name)
for n in ['01','02','03','Research']:(h/n).mkdir(exist_ok=True)
copy(d/'01 Requirements'/'Billu-CP01-v1.1.zip',h/'01'/'Billu-CP01-v1.1.zip')
copy(d/'01 Requirements'/'Billu-Scorecard.csv',h/'01'/'Scorecard.csv')
copy(d/'02 Benchmarks'/'Billu-V6-Comparison.csv',h/'Research'/'Billu-V6-Comparison.csv')
folder(b,h/'02'/'Billu-CP02-v0.4.zip')
for n in ['v1.0','v1.1']:folder(v/('CP03-'+n),h/'03'/('Billu-CP03-'+n+'.zip'))
copy(v/'Billu-CP03-v1.2.zip',h/'03'/'Billu-CP03-v1.2.zip')
files=[(f,f.relative_to(r/'reader')) for f in (r/'reader').rglob('*') if f.is_file()]
for name in ['V5','V6']:
 for f in list(P(name).glob('m*.bin'))+list(P(name).glob('*.xz')):
  if f.name in ['m10.bin','m20.bin','m28.bin','m30.bin','m40.bin','data.xz','training.jsonl.xz','bench.xz']:files.append((f,f))
archive(root/'Billu-Baselines.zip',files)
print('Baseline package OK')
