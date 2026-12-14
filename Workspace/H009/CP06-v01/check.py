from pathlib import Path
import csv,json,re,hashlib,unicodedata
root=Path(__file__).resolve().parent
rows=json.loads((root/'sources.json').read_text())
assert len(rows)==len({r[0] for r in rows})==11
assert sum(len(x)==6 for x in rows)==9
for r in rows:
 if len(r)==2:assert '401' in r[1];continue
 assert re.fullmatch('[0-9a-f]{40}',r[1]) and '/'+r[1]+'/' in r[2] and re.fullmatch('[0-9a-f]{64}',r[3])
with (root/'register.csv').open(encoding='utf-8-sig') as f:reg=list(csv.DictReader(f))
assert [r['source'] for r in reg]==[r[0] for r in rows] and all(r['decision']=='HOLD' for r in reg)
with (root/'pairs.csv').open(encoding='utf-8-sig') as f:pairs=list(csv.DictReader(f))
assert len(pairs)==16
assert len({unicodedata.normalize('NFC',' '.join(r['utterance'].split())) for r in pairs})==16
assert len(set(r['group'] for r in pairs))==8
for a,b in zip(pairs[::2],pairs[1::2]):
 assert a['group']==b['group'] and a['expected']!=b['expected'] and a['expected'] and b['expected']
print('9/11 pinned, 11 holds, 16/16 fixture structure, 8 contrast pairs. No runtime inference.')
