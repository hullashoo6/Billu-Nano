import requests,hashlib,wave,io,json,concurrent.futures as cf,collections,time,sys
from pathlib import Path
root=Path(sys.argv[1])/'speech';root.mkdir(exist_ok=True,parents=True)
def get(url,params=None):
 for i in range(3):
  try:
   r=requests.get(url,params=params,timeout=30);r.raise_for_status();return r
  except Exception as e:time.sleep(1+i)
 raise ValueError('fetch failed')
def save(pair):
 lang,x=pair
 try:
  a=x['row'];payload=get(a['audio'][0]['src']).content
  with wave.open(io.BytesIO(payload)) as f:
   assert (f.getnchannels(),f.getframerate(),f.getsampwidth())==(1,16000,2)
   pcm=f.readframes(f.getnframes());assert len(pcm)==2*f.getnframes()
  key=hashlib.sha256(pcm).hexdigest()
  if not a['transcript'].strip() or len(pcm)<16000 or len(pcm)>960000:return None
  (root/(key+'.wav')).write_bytes(payload)
  return dict(pcm_sha256=key,subset=lang,row=x['row_idx'],state=a['state'],languages=a['languages'],transcript=a['transcript'],seconds=len(pcm)/32000)
 except Exception as e:print('skip',lang,type(e).__name__,str(e)[:45],flush=True)
seen={json.loads(l)['pcm_sha256'] for l in open(root/'inventory.jsonl',encoding='utf8')}
wanted=['khari boli','bundeli','marwari','rajasthani','awadhi','haryanvi','braj','magahi','mewari','bagheli','kumaoni','angika','bajjika','hadoti','bhojpuri','malvi','bhojpuri','harauti','garhwali','pahari']
n=collections.Counter()
with cf.ThreadPoolExecutor(6) as pool,open(root/'regional.jsonl','w',encoding='utf8') as out:
 for offset in range(0,1500,100):
  try:
   rr=get('https://datasets-server.huggingface.co/rows',dict(dataset='psk/vaani-asr',config='other',split='train',offset=offset,length=100)).json()
   batch=[]
   for x in rr['rows']:
    lang=json.loads(x['row']['languages'])[0].lower()
    if lang in wanted and n[lang]<35:
     batch.append(('other',x));n[lang]+=1
   for a in pool.map(save,batch):
    if a and a['pcm_sha256'] not in seen:
     seen.add(a['pcm_sha256']);print(json.dumps(a,ensure_ascii=False),file=out,flush=True)
   print(offset,len(seen),flush=True)
   if offset+100>=rr['num_rows_total']:break
  except Exception as e:print(offset,type(e).__name__,flush=True)
print(n)
