"""Offline E02 reference. Run python predict.py "बिल्लू नाचो" """
from pathlib import Path
import sys,json,unicodedata,math,hashlib
base=Path(__file__).parent
blob=(base/'billu.bin').read_bytes()
if hashlib.sha256(blob).hexdigest()!=(base/'sha256.txt').read_text().strip():raise ValueError('model checksum')
meta,raw=blob.split(b'\n',1)
m=json.loads(meta);v={g:i for i,g in enumerate(m['vocab'])};w=memoryview(raw).cast('b')
def score(t):
 if not isinstance(t,str) or not 0<len(t)<=160:return ('UNKNOWN',0,0)
 x=set()
 for s in unicodedata.normalize('NFKC',t.lower()).translate(str.maketrans('।,?!','    ')).split():
  a='^'+s+'$';x.add(s)
  for n in (2,3,4):x.update(a[i:i+n] for i in range(len(a)-n+1))
 ids=sorted(v[g] for g in x if g in v)
 if not ids:return ('UNKNOWN',0,0)
 h=[max(0,sum(w[i*32+j] for i in ids)) for j in range(32)]
 off=len(v)*32;c=len(m['labels'])
 z=[sum(h[j]*w[off+j*c+k] for j in range(32))*math.prod(m['scales'])/math.sqrt(len(ids)) for k in range(c)]
 a,b=sorted(z,reverse=True)[:2]
 return m['labels'][z.index(a)],round(a-b,4),round(len(ids)/len(x),4)
if __name__=='__main__':print(json.dumps(dict(zip(['candidate','margin','coverage'],score(' '.join(sys.argv[1:])))),ensure_ascii=False))