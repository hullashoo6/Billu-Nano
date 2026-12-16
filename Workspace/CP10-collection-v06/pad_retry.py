from pathlib import Path as P
import subprocess as sp,concurrent.futures as cf,hashlib
w=P(__file__).resolve().parent.parent/'CP12-13-Whisper'
exe=next(w.rglob('whisper-cli.exe'))
model=w/'ggml-tiny-q5_1.bin'
root=P.home()/'Billu-CP10-private-v04'
out=root/'review-v06/whisper_padded'
out.mkdir(exist_ok=True)
def decode(p):
 dest=out/p.stem
 if dest.with_suffix('.txt').exists():return True
 try:
  r=sp.run([exe,'-m',model,'-l','hi','-t','1','-nt','-np','-bs','1','-bo','1','-nf','-otxt','-of',dest,'-f',p],capture_output=True,timeout=65)
  if r.returncode:raise RuntimeError(str(r.stderr[-160:]))
  return dest.with_suffix('.txt').exists()
 except sp.TimeoutExpired:return False


from screen import normal
import json
for i in json.loads((root/'review-v06/independent-transcription.json').read_text()):
 if i['inter_model'] is None:
  import wave
  p=root/'pilot-1000'/(i['pcm']+'.wav')
  with wave.open(str(p),'rb') as w:raw=w.readframes(w.getnframes())
  temp=out/p.name
  with wave.open(str(temp),'wb') as w:
   w.setparams((1,2,16000,0,'NONE','NONE'))
   w.writeframes(bytes(16000)+raw+bytes(16000))
  print(decode(temp),flush=True)
