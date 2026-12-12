import json,hashlib
from pathlib import Path
m=json.loads(Path('E02/mlp32.json').read_text(encoding='utf8'))
W=m.pop('weights');m['scales']=[s for s,w in W]
b=json.dumps(m,ensure_ascii=False,separators=(',',':')).encode()+b'\n'+bytes(n%256 for s,w in W for row in w for n in row)
Path('billu.bin').write_bytes(b)
Path('sha256.txt').write_text(hashlib.sha256(b).hexdigest())
print(len(b))
from predict import score
r=[]
for t,k in json.loads(Path('E02/validation.json').read_text(encoding='utf8')):
 y,d,c=score(t);r.append((k==y,d,c))
 if y!=k:print(k,y,d,c)
for th in [0,.25,.5,1,2,3,4]:
 print(th, sum(ok and d>=th and c>=.3 for ok,d,c in r),sum(not ok and d>=th and c>=.3 for ok,d,c in r))