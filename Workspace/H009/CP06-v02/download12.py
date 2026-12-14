from pathlib import Path
import urllib.request as u,hashlib,json,shutil
p=Path('cache12');p.mkdir(exist_ok=True)
def load(url,name,digest):
 f=p/name
 if not f.exists():
  with u.urlopen(url,timeout=100) as r,f.with_suffix('.part').open('wb') as out:shutil.copyfileobj(r,out)
  f.with_suffix('.part').rename(f)
 assert hashlib.file_digest(f.open('rb'),'sha256').hexdigest()==digest
 print(name,f.stat().st_size,flush=True)
url='https://huggingface.co/datasets/AmazonScience/massive/resolve/c5a3e1060891642996c20cd710b8e707f3fbff32/hi-IN/train/0000.parquet'
load(url,'hi.parquet','b12732fe7be6a30a08700df8fa5996086d24685f2b41175d022ca2d512478fb9')
repo='sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'
rev='e8f8c211226b894fcb81acc59f3b34ba3efd5f42'
meta=json.load(u.urlopen('https://huggingface.co/api/models/'+repo+'/revision/'+rev+'?blobs=true'))
for file in ['tokenizer.json','onnx/model_quint8_avx2.onnx']:
 item=next(x for x in meta['siblings'] if x['rfilename']==file)
 print(item,flush=True)
 load('https://huggingface.co/'+repo+'/resolve/'+rev+'/'+file,Path(file).name,item['lfs']['sha256'])
