from pathlib import Path as P
import json,hashlib,struct,zipfile,base64,ast,sys
d=P(sys.argv[1] if len(sys.argv)>1 else 'out')
def sha(b):return hashlib.sha256(b).hexdigest()
for n,h in json.loads((d/'checksums.json').read_text()).items():assert sha((d/n).read_bytes())==h
spec=json.loads((d/'spec.json').read_text(encoding='utf8'))
z=zipfile.ZipFile(d/'nano4.npz')
def raw(k):
 b=z.read(k+'.npy')
 assert b[:8]==b'\x93NUMPY\x01\x00'
 j=10+int.from_bytes(b[8:10],'little')
 a=ast.literal_eval(b[10:j].decode())
 assert not a['fortran_order'] and a['descr'] in ('|i1','<f4')
 return b[j:]
b=json.dumps(spec,ensure_ascii=False,separators=(',',':')).encode()+b'\n'+b''.join(raw(k) for k in ['embedding','scale','head','head_scale','bias'])
(d/'nano4.bin').write_bytes(b)
print(len(b),sha(b),spec['parameters'],spec['epoch'])
if P('demo.html').exists():
 (d/'Billu-V4.html').write_text(P('demo.html').read_text(encoding='utf8').replace('ENCODER_JS',P('encoder.js').read_text(encoding='utf8')).replace('MODEL_BASE64',base64.b64encode(b).decode()),encoding='utf8')
