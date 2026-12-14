from pathlib import Path as P
import json,hashlib,base64,zipfile,subprocess,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(P('vosk.zip').read_bytes())=='7c50a10866889f0ac21d912c20537a055a597ed09fc1d3e5bcd798f9f0017e48'
for n in sys.argv[1:]:
 b=P('m'+n+'.bin').read_bytes()
 assert sha(b)==json.loads(P('pred'+n+'.json').read_text())['sha256']
 guard=P('guard'+n+'.json').read_text()
 assert json.loads(guard)['base']==json.loads(b.split(b'\n',1)[0])['params']
 html=P('demo.html').read_text()
 html=html.split('<details>')[0]+'<p>review · आगे जाँच ज़रूरी है। repeat · फिर बोलिए। hold · कोई काम नहीं होगा।</p>\n'+html.split('</details>')[1]
 html=html.replace("x=>x.charCodeAt(0)))","x=>x.charCodeAt(0)),"+guard+")")
 html='\n'.join(l for l in html.splitlines() if "el('weights').onchange" not in l)
 html=html.replace('ENCODER_JS',P('voice_encoder.js').read_text()).replace('WEIGHTS_HERE',base64.b64encode(b).decode())
 P('Billu.html').write_text(html)
 subprocess.run(['node','smoke.js','Billu.html'],check=True)
 files='MODEL.txt README.md review_eval.py sample.wav PLAN.md data.xz training.jsonl.xz bench.xz audit.json baseline.json fresh.txt infer.py model.py encoder.js parity.js smoke.js eval5.py retrieval.py retriever.js match.js probes.json demo.html phone20.txt limited20.txt train.py voice.py voice_encoder.js listen.py verify.js voice_eval.py voice_train.py guarddata.json guarddata.py fit.py assemble.py speech_commands.py speech_real.py spoken_test.py spoken.jsonl commands.jsonl pairs.tsv pairs.py old.py get_external.py collect.py transfer_eval.py Vosk-LICENSE.txt Billu.html'.split()
 files+=[f'review{n}.json',f'm{n}.bin',f'guard{n}.json',f'pred{n}.json',f'retrieval{n}.json',f'voiceReport{n}.json',f'transfer6-m{n}.json',f'm{n}/report.json',f'm{n}/scores.json','pairs'+str(json.loads(guard)['base'])+'.csv']
 files+=list(map(str,P('.').glob('*_in*.jsonl')))
 dst=f'../Releases/Billu-V6-{n}M.zip'
 with zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:
  for f in files:z.write(f)
  z.write('../Billu-V6-Comparison.csv','comparison.csv')
  with zipfile.ZipFile('vosk.zip') as source:
   for f in source.namelist():
    if not f.endswith('/'):z.writestr(f,source.read(f))
  z.writestr('SHA256SUMS.txt',''.join(sha(P(f).read_bytes())+'  '+f+'\n' for f in files))
 with zipfile.ZipFile(dst) as z:assert not z.testzip()
 print(dst,P(dst).stat().st_size)
