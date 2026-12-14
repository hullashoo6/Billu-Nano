"""Offline WAV diagnostic, no microphone access, no device actions."""
import json,sys,wave
from pathlib import Path as P
from voice import assess,Billu
def replay(file,recognizer):
 with wave.open(file,'rb') as wav:
  if (wav.getframerate(),wav.getnchannels(),wav.getsampwidth())!=(16000,1,2):raise ValueError('Expected a 16 kHz mono PCM16 WAV')
  parts=[]
  while pcm:=wav.readframes(4000):
   if recognizer.AcceptWaveform(pcm):parts.append(json.loads(recognizer.Result())['text'])
  parts.append(json.loads(recognizer.FinalResult())['text'])
  return ' '.join(parts).strip()
if __name__=='__main__':
 import vosk
 vosk.SetLogLevel(-1)
 root=P(__file__).resolve().parent
 m=vosk.Model(str(root/'vosk-model-small-hi-0.22'))
 b=Billu(next(root.glob('m[234]0.bin')))
 guard=json.loads(next(root.glob('guard[234]0.json')).read_text())
 assert b.spec['params']==guard['base']
 for path in sys.argv[1:]:
  text=replay(path,vosk.KaldiRecognizer(m,16000))
  result=assess(b,guard,text,{})
  print(json.dumps(dict(transcript=text,**result),ensure_ascii=False))
