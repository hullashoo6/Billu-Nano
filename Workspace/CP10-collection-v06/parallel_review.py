import vosk,wave,json,hashlib
from pathlib import Path
root=Path.home()/'Billu-CP10-private-v04'
out=root/'blind-vosk-v05'
out.mkdir(exist_ok=True)
vosk.SetLogLevel(-1)
model=vosk.Model(str(Path.home()/'Billu-Nano/V5/speech/vosk-model-small-hi-0.22'))
files=sorted((root/'pilot-1000').glob('*.wav'),reverse=True)
assert len(files)==1000
import sys
for p in files[::-1][int(sys.argv[1])::2]:
 f=out/(p.stem+'.txt')
 if f.exists():continue
 with wave.open(str(p),'rb') as w:data=w.readframes(w.getnframes())
 assert hashlib.sha256(data).hexdigest()==p.stem
 rec=vosk.KaldiRecognizer(model,16000)
 words=[]
 for i in range(0,len(data),8000):
  if rec.AcceptWaveform(data[i:i+8000]):words.append(json.loads(rec.Result())['text'])
 words.append(json.loads(rec.FinalResult())['text'])
 f.with_suffix('.worker.tmp').write_text(' '.join(words),encoding='utf8')
 f.with_suffix('.worker.tmp').replace(f)
print('Vosk',len(list(out.glob('*.txt'))))