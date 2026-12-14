import json,vosk,wave
from voice import Billu,assess
from listen import replay
from pathlib import Path as P
with open('../V5/speech.bin','rb') as f:
 t,k,n=f.readline().decode().split('\t')
 with wave.open('sample.wav','wb') as w:w.setparams((1,2,16000,0,'NONE',''));w.writeframes(f.read(int(n)))
vosk.SetLogLevel(-1)
m=vosk.Model('../V5/speech/vosk-model-small-hi-0.22')
s=replay('sample.wav',vosk.KaldiRecognizer(m,16000))
for n in (20,30,40):
 b=Billu(f'm{n}/out/brain.bin');g=json.loads(P(f'voiceout/guard{n}.json').read_text())
 print(n,ascii(s),assess(b,g,s,{}))
