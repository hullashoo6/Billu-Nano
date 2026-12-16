from paired import *
import requests,concurrent.futures as cf
models={'indic':('ngiftsun/indicconformer-hi-int8-sherpa',['model.int8-matmul.onnx','tokens.txt']),'stream':('mobilebytesensei/betterflow-salesken-hindi-streaming',['model.int8.onnx','tokens.txt']),'sra':('developer-ilanam/clipforge-sravaani-asr',[])}
def get(k):
 name,files=models[k]
 j=requests.get('https://huggingface.co/api/models/'+name+'?blobs=true',timeout=30).json()
 print(k,j.get('sha'),j.get('createdAt'),j.get('gated'),[x['rfilename'] for x in j.get('siblings',[])][:15],flush=True)
 if j.get('gated') is not False:return
 dest=work/k;dest.mkdir(exist_ok=True)
 meta={'name':name,'revision':j['sha'],'created':j['createdAt'],'files':{}}
 for fn in files:
  obj=next(x for x in j['siblings'] if x['rfilename']==fn)
  p=dest/fn
  if not p.exists():
   with requests.get('https://huggingface.co/'+name+'/resolve/'+j['sha']+'/'+fn,stream=True,timeout=90) as resp:
    resp.raise_for_status()
    with p.with_suffix('.part').open('wb') as fd:
     for chunk in resp.iter_content(524288):fd.write(chunk)
   p.with_suffix('.part').rename(p)
  assert p.stat().st_size==obj['size']
  if 'lfs' in obj:assert sha(p)==obj['lfs']['sha256']
  else:assert hashlib.sha1(b'blob '+str(p.stat().st_size).encode()+b'\0'+p.read_bytes()).hexdigest()==obj['blobId']
  meta['files'][fn]=sha(p)
 (here/(k+'.json')).write_text(json.dumps(meta,indent=2))
 print(k,'verified',flush=True)
models={'front':('killbanhar/sravaani-onnx',['preproc.pt'])}
get('front')
import zipfile
print([(f.filename,f.file_size) for f in zipfile.ZipFile(work/'front/preproc.pt').infolist()][:10])