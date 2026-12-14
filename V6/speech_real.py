import json,tarfile,requests,numpy as np,vosk,os
from pathlib import Path as P
vosk.SetLogLevel(-1)
m=vosk.Model(os.environ.get('VOSK_HI','../V5/speech/vosk-model-small-hi-0.22'))
def decode(pcm):
 r=vosk.KaldiRecognizer(m,16000)
 return ' '.join([json.loads(r.Result())['text'] for j in range(0,len(pcm),8000) if r.AcceptWaveform(pcm[j:j+8000])]+[json.loads(r.FinalResult())['text']]).strip()
if __name__=='__main__':
 for split,count in [('test',14),('train',36)]:
  for lang in ('hi_in','mr_in','pa_in'):
   dest=P(lang+split+'.jsonl')
   if dest.exists() and len(dest.read_bytes().splitlines())==count:continue
   try:
    url=f'https://huggingface.co/datasets/google/fleurs/resolve/main/data/{lang}/audio/{split}.tar.gz'
    with requests.get(url,stream=True,timeout=75,headers={'Range':'bytes=0-55000000'}) as resp:
     print(split,lang,resp.status_code,flush=True);resp.raise_for_status()
     with tarfile.open(fileobj=resp.raw,mode='r|gz') as ta,dest.open('w',encoding='utf8') as out:
      i=0
      for item in ta:
       if not item.name.endswith('.wav'):continue
       raw=ta.extractfile(item).read()
       assert raw[20:28]==bytes([3,0,1,0,128,62,0,0])
       j=raw.index(b'data')+8
       pcm=np.clip(np.frombuffer(raw[j:j+16000*4*10],'<f4')*32767,-32768,32767).astype('<i2').tobytes()
       print(json.dumps([lang,split,item.name,round(len(pcm)/32000,3),decode(pcm)],ensure_ascii=False),file=out,flush=True)
       i+=1
       if i>=count:break
      print('done',i,flush=True)
   except Exception as e:print(type(e).__name__,str(e)[:80],flush=True)
