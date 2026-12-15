import ast,csv,json,re,hashlib,urllib.request as u
from pathlib import Path as P
d=P('CP06-v03')
src=P('tmp13/gooftagoo/data.csv')
meta=json.loads((d/'gooftagoo.json').read_text())
assert hashlib.file_digest(src.open('rb'),'sha256').hexdigest()==meta['files'][0]['lfs']['sha256']
out=[];seen=set()
for i,x in enumerate(csv.DictReader(src.open(encoding='utf8'))):
 s=x['conversation']
 if len(s)>6500 or not re.search('[ऀ-ॿ]',s):continue
 try:turns=ast.literal_eval(s)
 except Exception:continue
 if len(turns)<2 or not all(type(t)==dict and set(t)=={'user','assistant'} for t in turns):continue
 if re.search(r'@|https?:|[0-9०-९]{4}|phone number|पासवर्ड|ईमेल|password|<[^>]+>',s,re.I):continue
 if s in seen:continue
 seen.add(s)
 out.append(dict(row0=i,turns=turns,execute=False))
print('eligible',len(out))
with (d/'dialogue-review.jsonl').open('w',encoding='utf8') as f:
 for row in out[:100]:f.write(json.dumps(row,ensure_ascii=False)+'\n')
(d/'Apache-2.0.txt').write_bytes(u.urlopen('https://www.apache.org/licenses/LICENSE-2.0.txt').read())
