import sys,subprocess,wave,struct,math,json,vosk,tempfile,hashlib,re
from pathlib import Path as P
k=P(__file__).parent.resolve();fn=sys.argv[3]
assert re.fullmatch('/(?:sdcard|storage/emulated/0)/(?:Download/|Documents/|Music/)?Billu-[0-9]{13}.wav',fn)
with tempfile.TemporaryDirectory() as tmp:
 f=P(tmp)/'sample.wav'
 subprocess.run([sys.argv[1],'-s',sys.argv[2],'pull',fn,f],check=True,capture_output=True)
 with wave.open(str(f)) as w:
  assert w.getparams()[:4]==(1,2,16000,96000)
  pcm=w.readframes(w.getnframes())
 vals=struct.unpack('<96000h',pcm)
 print('rms',round(math.sqrt(sum(i*i for i in vals)/len(vals)),1),'peak',max(map(abs,vals)),'silent frames',sum(max(map(abs,vals[i:i+1600]))<20 for i in range(0,len(vals),1600)))
 vosk.SetLogLevel(-1)
 for path in [k.parents[1]/'V5/speech/vosk-model-small-hi-0.22',k/'vosk-model-hi-0.22']:
  if not (path/'am/final.mdl').exists(): continue
  m=vosk.Model(str(path));r=vosk.KaldiRecognizer(m,16000)
  v=' '.join([json.loads(r.Result())['text'] for j in range(0,len(pcm),8000) if r.AcceptWaveform(pcm[j:j+8000])]+[json.loads(r.FinalResult())['text']])
  print(path.name,ascii(v),flush=True)
  del r,m
 for model in [k/'hiBase.bin',k/'vaani.bin']:
  if not model.exists() or model.stat().st_size not in (147951482,206820806):continue
  r=subprocess.run([k.parent/'CP04v2/engine/Release/whisper-cli.exe','-m',model,'-l','hi','-nt','-nf','-bs','1','-bo','1','-f',f],capture_output=True,timeout=120)
  print(model.stem,ascii(r.stdout.decode(errors='replace').strip()[:150]),flush=True)
