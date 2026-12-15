import requests,concurrent.futures as cf,hashlib,json,duckdb
from pathlib import Path
root=Path.home()/'Billu-CP10-private-v04'
root.mkdir(exist_ok=True)
def fetch(item):
 name,s,rev,f=item
 path=root/(name+'.parquet')
 url='https://huggingface.co/datasets/'+s
 r=requests.get('https://huggingface.co/api/datasets/'+s+'/tree/'+rev+'/'+f.split('/')[0],timeout=25)
 r.raise_for_status()
 meta=next(i for i in r.json() if i['path']==f)
 digest=meta['lfs']['oid']
 print(name,meta['size'],flush=True)
 assert meta['size']<850000000
 if not path.exists():
  with requests.get(url+'/resolve/'+rev+'/'+f,stream=True,timeout=60) as resp:
   resp.raise_for_status()
   with path.with_suffix('.part').open('wb') as out:
    for chunk in resp.iter_content(1024*512):out.write(chunk)
  path.with_suffix('.part').rename(path)
 with path.open('rb') as fd:assert hashlib.file_digest(fd,'sha256').hexdigest()==digest
 path.with_suffix('.json').write_text(json.dumps(dict(source=url,revision=rev,file=f,sha256=digest)))
 print(name,"verified")
def safe(i):
 try:fetch(i)
 except Exception as e:raise RuntimeError(i[0]+' failed verification') from e
items=[('v'+str(i),'psk/vaani-asr','a9b7f3ede2223838ae3633da7b3794bc9249359a',f'hindi/train-{i:05}-of-00039.parquet') for i in [12,29]]+[('m0','dianavdavidson/MUCS-Hinglish','3c66ee127a7b0e0a746d4df1002858567135edc1','data/train-00000-of-00023.parquet')]
list(cf.ThreadPoolExecutor(3).map(safe,items))