from pathlib import Path as P
import zipfile,base64,hashlib
d=P('out')
with zipfile.ZipFile('transfer.zip','w',8) as z:
 for name in ['nano4.bin','checksums.json','history.json','predictions.json','results.json']:
  z.write(d/name,name)
b=P('transfer.zip').read_bytes()
s=base64.b64encode(b).decode()
P('transfer.txt').write_text('\n'.join(s[i:i+700000] for i in range(0,len(s),700000)))
print(len(s),hashlib.sha256(b).hexdigest())
