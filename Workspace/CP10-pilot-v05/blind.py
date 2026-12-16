from pathlib import Path as P
import subprocess as sp,concurrent.futures as cf,hashlib
w=P(__file__).resolve().parent.parent/'CP12-13-Whisper'
exe=next(w.rglob('whisper-cli.exe'))
model=w/'ggml-tiny-q5_1.bin'
root=P.home()/'Billu-CP10-private-v04'
out=root/'blind-asr-v05'
out.mkdir(exist_ok=True)
def decode(p):
 dest=out/p.stem
 if dest.with_suffix('.txt').exists():return True
 try:
  r=sp.run([exe,'-m',model,'-l','hi','-t','1','-nt','-np','-bs','1','-bo','1','-nf','-otxt','-of',dest,'-f',p],capture_output=True,timeout=65)
  if r.returncode:raise RuntimeError(str(r.stderr[-160:]))
  return dest.with_suffix('.txt').exists()
 except sp.TimeoutExpired:return False
paths=sorted((root/'pilot-1000').glob('*.wav'))
assert len(paths)==1000
print('first',decode(paths[0]),flush=True)
with cf.ThreadPoolExecutor(2) as pool:
 print('decodes',sum(pool.map(decode,paths)))