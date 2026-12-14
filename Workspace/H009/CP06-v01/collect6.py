from pathlib import Path
import json,urllib.request as u,hashlib,concurrent.futures,re
root=Path(__file__).resolve().parent/'CP06-v01'
root.mkdir(exist_ok=True)
def fetch(key):
 kind,name=key.split('/',1)
 try:
  def get(url):
   with u.urlopen(url,timeout=18) as r:return r.read(2000000)
  info=json.loads(get('https://huggingface.co/api/'+key))
  rev=info['sha']
  assert re.fullmatch('[0-9a-f]{40}',rev)
  url='https://huggingface.co/'+('datasets/' if kind=='datasets' else '')+name+'/raw/'+rev+'/README.md'
  card=get(url)
  assert len(card)<2000000 and b'<html' not in card[:100].lower()
  return [name,rev,url,hashlib.sha256(card).hexdigest(),str((info.get('cardData') or {}).get('license')),str(info.get('gated'))]
 except Exception as e:return [name,str(e)]
ids=['datasets/'+s for s in 'AmazonScience/massive google/fleurs ai4bharat/IndicQA ai4bharat/Aksharantar ai4bharat/IndicVoices ai4bharat/indic-instruct-data-v0.1 google/hinglish_top findnitai/english-to-hinglish ai4bharat/naamapadam'.split()]+['models/google/muril-base-cased','models/Qwen/Qwen2.5-1.5B-Instruct']
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(5) as pool:results=list(pool.map(fetch,ids))
 for x in results:print(x[:2] if len(x)==2 else [x[0],x[4][:50],x[5]])
 with (root/'sources.json').open('x') as f:json.dump(results,f,indent=2)
