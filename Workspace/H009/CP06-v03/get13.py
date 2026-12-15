import urllib.request as u,hashlib,json,shutil,concurrent.futures as cf
from pathlib import Path as P
tmp=P('tmp13');d=P('CP06-v03');d.mkdir(exist_ok=True)
def grab(k,select,rev='main'):
 name=k.split('/')[-1]; dest=tmp/name;dest.mkdir(exist_ok=True)
 r=json.load(u.urlopen('https://huggingface.co/api/'+k+'/revision/'+rev+'?blobs=true',timeout=40))
 base='https://huggingface.co/'+k.removeprefix('models/')+'/resolve/'+r['sha']+'/'
 items=[x for x in r['siblings'] if select(x['rfilename'])]
 print(name,r['sha'],[(i['rfilename'],i['size']) for i in items][:10],flush=True)
 (d/(name+'.json')).write_text(json.dumps(dict(base=base,license=r.get('cardData',{}).get('license'),files=items),indent=1))
 for x in items:
  f=dest/P(x['rfilename']).name
  if not f.exists():
   for suffix in ['','?download=true']:
    try:
     with u.urlopen(base+x['rfilename']+suffix,timeout=120) as resp,f.with_suffix('.partial').open('wb') as out:shutil.copyfileobj(resp,out,1024**2)
     assert f.with_suffix('.partial').stat().st_size==x['size']
     f.with_suffix('.partial').rename(f);break
    except Exception as ex:print(name,str(ex)[:100],flush=True)
  with f.open('rb') as stream:
   if 'lfs' in x:assert hashlib.file_digest(stream,'sha256').hexdigest()==x['lfs']['sha256']
   else:assert hashlib.sha1(('blob %d\0'%x['size']).encode()+stream.read()).hexdigest()==x['blobId']
 print('verified',name,flush=True)
if __name__=='__main__':
 tasks=[('models/'+m,lambda x:x in ['config.json','model.safetensors','tokenizer.json','tokenizer_config.json','vocab.txt','special_tokens_map.json','vocab.json','merges.txt','generation_config.json'] or x.endswith('.safetensors') and '/' not in x) for m in ['google/muril-base-cased','Qwen/Qwen2.5-1.5B-Instruct']]
 tasks.append(('datasets/OpenAssistant/oasst1',lambda x:'train' in x and x.endswith('parquet')))
 with cf.ThreadPoolExecutor(3) as pool:
  jobs=[pool.submit(grab,*t) for t in tasks]
  for j in jobs:
   if j.exception():print(str(j.exception())[:140])
