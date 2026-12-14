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
import requests
k=P(__file__).resolve().parent
root=P(sys.argv[1]);name=sys.argv[2]
if name=='vosk':
 vosk.SetLogLevel(-1)
 m=vosk.Model(str(k/'vosk-model-hi-0.22'))
else:
 repo=sys.argv[3]
 a=next(i for i in requests.get('https://huggingface.co/api/models/'+repo+'/tree/main').json() if i['path']==sys.argv[4])
 model=k/'hiBase.bin'
 if not model.exists():
  r=requests.get('https://huggingface.co/'+repo+'/resolve/main/'+a['path']+'?download=true',stream=True,timeout=90)
  r.raise_for_status()
  with open(model,'wb') as f:
   for chunk in r.iter_content(1048576):f.write(chunk)
 print(a['lfs']['oid'],flush=True)
 assert hashlib.file_digest(open(model,'rb'),'sha256').hexdigest()==a['lfs']['oid']
prev={}
if (k/(name+'.csv')).exists():
 for row in list(csv.reader(open(k/(name+'.csv'))))[1:]:prev[row[0]]=row
total=[0,0]
with tempfile.TemporaryDirectory() as tmp,open(k/(name+'.csv'),'w',newline='') as out:
 w=csv.writer(out);w.writerow(['clip','words','edits','ms','roman'])
 for x in map(json.loads,open(root/'asr_pairs.jsonl',encoding='utf8')):
  if x['subset']!='hindi':continue
  sha=x['pcm_sha256'];f=root/(sha+'.wav')
  with wave.open(str(f)) as a:pcm=a.readframes(a.getnframes())
  assert hashlib.sha256(pcm).hexdigest()==sha
  if sha in prev:
   row=prev[sha];w.writerow(row);out.flush();total=[i+int(j) for i,j in zip(total,row[1:3])];continue
  t=time.monotonic()
  if name=='vosk':
   r=vosk.KaldiRecognizer(m,16000)
   b=' '.join([json.loads(r.Result())['text'] for j in range(0,len(pcm),8000) if r.AcceptWaveform(pcm[j:j+8000])]+[json.loads(r.FinalResult())['text']])
  else:
   base=P(tmp)/sha
   res=subprocess.run([k.parent/'CP04v2/engine/Release/whisper-cli.exe','-m',model,'-l','hi','-nt','-nf','-bs','1','-bo','1','-otxt','-of',base,'-f',f],capture_output=True,timeout=240)
   if res.returncode:raise RuntimeError(res.stderr[-400:])
   b=base.with_suffix('.txt').read_text(encoding='utf8',errors='replace')
  ref=words(x['transcript']);a=[len(ref),distance(ref,words(b))]
  w.writerow([sha,*a,round((time.monotonic()-t)*1000),bool(re.search('[a-zA-Z]',b))]);out.flush()
  total=[i+j for i,j in zip(total,a)]
  print(total,flush=True)
