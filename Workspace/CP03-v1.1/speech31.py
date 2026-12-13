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
seen=set()
with cf.ThreadPoolExecutor(6) as pool,open(root/'inventory.jsonl','w',encoding='utf8') as out:
 for lang in 'hindi bhojpuri maithili chhattisgarhi garhwali khortha hindi hindi'.split():
  try:
   offset=globals().get('h',0) if lang=='hindi' else 0
   if lang=='hindi':h=offset+12000
   rr=get('https://datasets-server.huggingface.co/rows',dict(dataset='psk/vaani-asr',config=lang,split='train',offset=offset,length=100)).json()
   for a in pool.map(save,[(lang,x) for x in rr['rows']]):
    if a and a['pcm_sha256'] not in seen:
     seen.add(a['pcm_sha256']);print(json.dumps(a,ensure_ascii=False),file=out,flush=True)
   print(lang,len(seen),flush=True)
  except Exception as e:print(lang,type(e).__name__,flush=True)

