"""Run from Desktop/Billu using Billu-Nano/.venv/Scripts/python.exe after prior extractions stop."""
from pathlib import Path
import sys, json, runpy
if not __debug__: raise SystemExit('Enable Python assertions')
d=Path('17 CP10-20 implementation/CP10-pilot-v05').resolve()
sys.path.insert(0,str(d))
from prepare import root,digest,prepare
from spontaneous import extract
if __name__=='__main__':
 assert not (root/'pilot-5000').exists(), 'Existing output protected'
 assert digest(root/'pilot-1000/manifest.jsonl')=='edbb71cf66b74a8c1cc810cf396ab129545a933657c78ff9e46a9a45669b5c0c'
 for key in ['m0','v12','v29','v5','v22','v35','i46','i21','i3']:
  meta=json.loads((root/(key+'.json')).read_text())
  assert '/train-' in meta['file']
  expected={'i':'ed131c55109e467bfa079343732577a7ba7e3e71','v':'a9b7f3ede2223838ae3633da7b3794bc9249359a','m':'3c66ee127a7b0e0a746d4df1002858567135edc1'}
  assert meta['revision']==expected[key[0]]
  assert digest(root/(key+'.parquet'))==meta['sha256']
  if key!='m0' and not ((root/key/'index.jsonl').exists() and (root/key/'stats.json').exists()):
   if key.startswith('i'):extract(key)
   else:prepare(key)
 runpy.run_path(str(Path(__file__).with_name('build.py')),run_name='__main__')

