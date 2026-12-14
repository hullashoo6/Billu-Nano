import json,tarfile,requests,numpy as np,vosk,os
from pathlib import Path as P
vosk.SetLogLevel(-1)
m=vosk.Model(os.environ.get('VOSK_HI','../V5/speech/vosk-model-small-hi-0.22'))
def decode(pcm):
 r=vosk.KaldiRecognizer(m,16000)
 return ' '.join([json.loads(r.Result())['text'] for j in range(0,len(pcm),8000) if r.AcceptWaveform(pcm[j:j+8000])]+[json.loads(r.FinalResult())['text']]).strip()
with requests.get('https://huggingface.co/datasets/google/fleurs/resolve/main/data/hi_in/audio/test.tar.gz',stream=True,timeout=90,headers={'Range':'bytes=0-105000000'}) as r:
 r.raise_for_status()
 with tarfile.open(fileobj=r.raw,mode='r|gz') as ta,open('CP024-real.jsonl','w',encoding='utf8') as f:
  skip={json.loads(l)[2] for l in open('../V6/hi_intest.jsonl',encoding='utf8')}
  n=0
  for x in ta:
   if not x.name.endswith('.wav') or x.name in skip:continue
   raw=ta.extractfile(x).read()
   assert raw[20:28]==bytes([3,0,1,0,128,62,0,0])
   i=raw.index(b'data')+8
   pcm=np.clip(np.frombuffer(raw[i:i+16000*4*7],'<f4')*32767,-32768,32767).astype('<i2').tobytes()
   print(json.dumps([x.name,len(pcm)/32000,decode(pcm)]),file=f,flush=True)
   n+=1
   if n==60:break
  print(n)

