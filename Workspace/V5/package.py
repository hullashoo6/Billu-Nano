import hashlib,json,base64,zipfile
from pathlib import Path as P
import sys
for n in map(int,sys.argv[1:]):
 b=P(f'm{n}.bin').read_bytes()
 assert hashlib.sha256(b).hexdigest()==json.loads(P(f'pred{n}.json').read_text())['sha256']
 html=P('demo.html').read_text().replace('ENCODER_JS',P('encoder.js').read_text()).replace('WEIGHTS_HERE',base64.b64encode(b).decode())
 dst=f'../Releases/Billu-V5-{n}M.zip'
 with zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:
  z.writestr('Billu.html',html)
  z.write('MODEL.txt')
  z.write('../Billu-V6-Comparison.csv','comparison.csv')
  for f in ('README.md data.xz bench.xz model.py eval5.py fresh.txt encoder.js infer.py retrieval.py retriever.js match.js parity.js smoke.js baseline.json demo.html text.csv phones.csv audit.json speech.py Lab.java Session.java grammar.json '+f'm{n}.bin pred{n}.json report{n}.json retrieval{n}.json').split():z.write(f)
 with zipfile.ZipFile(dst) as z:assert not z.testzip()
 print(dst,P(dst).stat().st_size)
