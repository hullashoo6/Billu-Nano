import json,vosk,wave,sys,hashlib,collections
from pathlib import Path
vosk.SetLogLevel(-1)
root=Path(sys.argv[1])/'speech'
m=vosk.Model('../V5/speech/vosk-model-small-hi-0.22')
counts=collections.Counter()
with open(root/'asr_pairs.jsonl','w',encoding='utf8') as out:
 for line in open(root/'inventory.jsonl',encoding='utf8'):
  x=json.loads(line);lang=x['subset']
  if counts[lang]>=12:continue
  with wave.open(str(root/(x['pcm_sha256']+'.wav'))) as f:pcm=f.readframes(f.getnframes())
  assert hashlib.sha256(pcm).hexdigest()==x['pcm_sha256']
  r=vosk.KaldiRecognizer(m,16000)
  x['hypothesis']=' '.join([json.loads(r.Result())['text'] for j in range(0,len(pcm),8000) if r.AcceptWaveform(pcm[j:j+8000])]+[json.loads(r.FinalResult())['text']]).strip()
  print(json.dumps(x,ensure_ascii=False),file=out,flush=True);counts[lang]+=1
print(counts)
