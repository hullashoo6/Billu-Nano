from pathlib import Path as P
import subprocess as sp,concurrent.futures as cf,hashlib
w=P(__file__).resolve().parent.parent/'CP12-13-Whisper'
exe=next(w.rglob('whisper-cli.exe'))
model=w/'ggml-tiny-q5_1.bin'
root=P.home()/'Billu-CP10-private-v04'
out=root/'review-v06/whisper_retry'
out.mkdir(exist_ok=True)
def decode(p):
 dest=out/p.stem
 if dest.with_suffix('.txt').exists():return True
 try:
  r=sp.run([exe,'-m',model,'-l','hi','-t','1','-nt','-np','-bs','2','-bo','2','-nf','-otxt','-of',dest,'-f',p],capture_output=True,timeout=65)
  if r.returncode:raise RuntimeError(str(r.stderr[-160:]))
  return dest.with_suffix('.txt').exists()
 except sp.TimeoutExpired:return False

inputs=root/'blind-asr-v05'
bad=[]
for p in inputs.glob('*.txt'):
 try:p.read_text(encoding='utf8')
 except UnicodeError:bad.append(root/'pilot-1000'/(p.stem+'.wav'))
print(len(bad),flush=True)
with cf.ThreadPoolExecutor(2) as pool:print(sum(pool.map(decode,bad)))
