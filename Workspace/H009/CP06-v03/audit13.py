from final9 import *
import subprocess,unicodedata
src=q/'CP06-v03'
assets=b/'17 External resources/CP06-v03-local'
assets.mkdir(exist_ok=True,parents=True)
for name in ['dialogue-review.jsonl','regional.json']:
 if (src/name).exists():
  if (assets/name).exists():assert sha(src/name)==sha(assets/name)
  shutil.move(str(src/name),str(assets/name))
dialogs=[json.loads(l) for l in read(assets/'dialogue-review.jsonl').splitlines()]
assert len(dialogs)==100
picks=json.loads(read(assets/'regional.json'))
put(src/'selection.json',json.dumps({'dialogue_source_rows':[r['row0'] for r in dialogs],'dialogue_sha256':sha(assets/'dialogue-review.jsonl'),'regional_rows':[r['row'] for r in picks],'regional_sha256':sha(assets/'regional.json')},indent=1))
for name in ['get13.py','extra13.py','data13.py','dialogs13.py','bench13.py','phone13.py','region13.py','score13.py','reg13.py','audit13.py']:
 shutil.copy2(q/name,src/name)
for t in ['clips','regional']:
 met=json.loads(read(src/(t+'-metrics.json')))
 print(t,met)
print('turn pairs',sum(len(x['turns']) for x in dialogs))
for p in src.iterdir():
 assert not secret.search(p.read_bytes()),p
print('ok')
