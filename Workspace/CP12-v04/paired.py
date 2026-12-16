from pathlib import Path as P
import hashlib,json,subprocess as sp,sys,time,collections,os,wave
home=P.home();work=home/'Billu-CP12-local';pilot=home/'Billu-CP10-private-v04/pilot-1000'
here=P(__file__).resolve().parent
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert sha(pilot/'manifest.jsonl')=='edbb71cf66b74a8c1cc810cf396ab129545a933657c78ff9e46a9a45669b5c0c'
allrows=[json.loads(x) for x in (pilot/'manifest.jsonl').read_text(encoding='utf8').splitlines()]
groups=sorted({x['bucket'] for x in allrows});assert len(groups)==3
sample=[sorted((x for x in allrows if x['bucket']==g),key=lambda x:x['pcm_sha256'])[n] for n in range(10) for g in groups]
def wav(x):
 p=pilot/(x['pcm_sha256']+'.wav')
 with wave.open(str(p),'rb') as f:assert hashlib.sha256(f.readframes(f.getnframes())).hexdigest()==x['pcm_sha256']
 return p
def save(folder,x,hyp,t):
 (folder/(x['pcm_sha256']+'.json')).write_text(json.dumps(dict(text=hyp,elapsed=time.perf_counter()-t)),encoding='utf8')
if __name__=='__main__':
 model=home/'Billu-Nano/Workspace/CP04v3/vaani.bin'
 print(model.stat().st_size,sha(model),flush=True)
 assert sha(model)=='0c177e83f5924fcf9e94e729038314e1ba80e3e750ada5d379e977d79cd1ba74'
 exe=next((here.parent/'CP12-13-Whisper').rglob('whisper-cli.exe'))
 out=work/'vaani';out.mkdir(exist_ok=True)
 for j,x in enumerate(sample):
  p=wav(x);dest=out/p.stem
  if dest.with_suffix('.json').exists():continue
  t=time.perf_counter()
  res=sp.run([exe,'-m',model,'-l','hi','-t','2','-nt','-np','-bs','1','-bo','1','-nf','-otxt','-of',dest,'-f',p],capture_output=True,timeout=240)
  if res.returncode:raise RuntimeError(str(res.stderr[:360]))
  save(out,x,dest.with_suffix('.txt').read_text(encoding='utf8',errors='replace'),t)
  print(j,round(time.perf_counter()-t,2),flush=True)