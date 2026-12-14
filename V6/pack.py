from pathlib import Path as P
import time,base64,hashlib,json
for n in [20,30,40]:
 d=P('m'+str(n))/'out'
 for i in range(720):
  try:
   b=(d/'brain.bin').read_bytes()
   met=(d/'metrics.json').read_text()
   if hashlib.sha256(b).hexdigest()==json.loads(met)['sha256']:break
  except (OSError,ValueError):pass
  time.sleep(5)
 else:raise TimeoutError()
 with open('m%d.txt'%n,'wb') as f:
  for i in range(0,len(b),750000):f.write(base64.b64encode(b[i:i+750000])+b'\n')
 P('p%d.json'%n).write_text(met)
 print(n,len(b),flush=True)
