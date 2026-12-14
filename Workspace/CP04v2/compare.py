from pathlib import Path as P
import json,csv,re,unicodedata,hashlib,collections
def norm(t):return ' '.join(re.sub(r'[^a-z0-9\u0900-\u097f ]',' ',unicodedata.normalize('NFKC',t.lower()).replace('़','')).split())
def words(t):return norm(re.sub('<[^>]*>',' ',t)).split()
def distance(a,b):
 v=list(range(len(b)+1))
 for i,x in enumerate(a):
  w=[i+1]
  for j,y in enumerate(b):w.append(min(v[j+1]+1,w[j]+1,v[j]+(x!=y)))
  v=w
 return v[-1]
import wave,vosk,subprocess,tempfile,time,sys
k=P(__file__).resolve().parent
root=P(sys.argv[1])
private=len(sys.argv)>2
rows=list(map(json.loads,open(root/('consent.jsonl' if private else 'asr_pairs.jsonl'),encoding='utf8')))
vosk.SetLogLevel(-1)
m=vosk.Model(str(k.parents[1]/'V5/speech/vosk-model-small-hi-0.22'))
total=[0,0,0]
with tempfile.TemporaryDirectory() as tmp,open((root if private else k)/'paired.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['clip','words','vosk_edits','whisper_edits','vosk_ms','whisper_ms'])
 for x in rows:
  if private:
   assert x.get('consent') is True
   f=root/x['file'];assert f.resolve().parent==root.resolve()
  else:
   if x['subset']!='hindi':continue
   f=root/(x['pcm_sha256']+'.wav')
  with wave.open(str(f)) as a:
   assert (a.getframerate(),a.getsampwidth(),a.getnchannels())==(16000,2,1)
   pcm=a.readframes(a.getnframes())
  sha=hashlib.sha256(pcm).hexdigest()
  if not private:assert sha==x['pcm_sha256']
  t=time.monotonic()
  r=vosk.KaldiRecognizer(m,16000)
  v=' '.join([json.loads(r.Result())['text'] for j in range(0,len(pcm),8000) if r.AcceptWaveform(pcm[j:j+8000])]+[json.loads(r.FinalResult())['text']])
  t2=time.monotonic()
  base=P(tmp)/sha
  subprocess.run([k/'engine/Release/whisper-cli.exe','-m',k/'ggml-tiny-q5_1.bin','-l','hi','-nt','-otxt','-of',base,'-f',f],capture_output=True,check=True,timeout=180)
  b=base.with_suffix('.txt').read_text(encoding='utf8')
  ref=words(x['transcript']);assert ref
  a=[len(ref),distance(ref,words(v)),distance(ref,words(b))]
  w.writerow([sha,*a,round((t2-t)*1000),round((time.monotonic()-t2)*1000)]);out.flush()
  total=[i+j for i,j in zip(total,a)]
  print(total,flush=True)
