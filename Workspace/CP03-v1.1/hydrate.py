"""Restore PCM-verified audio from the included Vaani manifests, keeping metadata local."""
from pathlib import Path
import io,wave,hashlib,json,requests,collections,concurrent.futures as cf,time
root=Path('speech')
def fetch(url,params=None):
 for i in range(4):
  try:
   r=requests.get(url,params=params,timeout=45);r.raise_for_status();return r
  except requests.RequestException:
   if i==3:raise
   time.sleep(3+i*3)
def check(b):
 with wave.open(io.BytesIO(b)) as w:
  assert w.getsampwidth()==2 and w.getframerate()==16000 and w.getnchannels()==1
  return hashlib.sha256(w.readframes(w.getnframes())).hexdigest()
def restore(pair):
 row,uri=pair
 k=row['pcm_sha256'];p=root/(k+'.wav')
 if p.exists():
  assert check(p.read_bytes())==k
  return
 b=fetch(uri).content
 if check(b)!=k:raise ValueError('Source changed for '+k)
 p.write_bytes(b)
groups=collections.defaultdict(dict)
for f in ['inventory.jsonl','regional.jsonl']:
 for x in map(json.loads,open(root/f,encoding='utf8')):groups[x['subset'],100*(x['row']//100)][x['row']]=x
with cf.ThreadPoolExecutor(5) as pool:
 for (subset,offset),rows in groups.items():
  if all((root/(x['pcm_sha256']+'.wav')).exists() for x in rows.values()):
   for x in rows.values():restore((x,None))
   continue
  data=fetch('https://datasets-server.huggingface.co/rows',dict(dataset='psk/vaani-asr',config=subset,split='train',offset=offset,length=100)).json()
  lookup={r['row_idx']:r['row']['audio'][0]['src'] for r in data['rows']}
  list(pool.map(restore,[(x,lookup[k]) for k,x in rows.items()]))
  print(subset,offset,len(rows))
