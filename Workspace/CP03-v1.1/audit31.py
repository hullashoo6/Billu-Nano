from pathlib import Path
import sys,json,collections,hashlib,wave
p=Path(sys.argv[1])/'speech'
def read(name):return list(map(json.loads,open(p/name,encoding='utf8')))
a=read('inventory.jsonl')+read('regional.jsonl');b=read('asr_pairs.jsonl')
assert len(a)==len(set(r['pcm_sha256'] for r in a))
for x in a:
 with wave.open(str(p/(x['pcm_sha256']+'.wav'))) as w:
  assert hashlib.sha256(w.readframes(w.getnframes())).hexdigest()==x['pcm_sha256']
report=dict(n=len(a),seconds=sum(r['seconds'] for r in a),subsets=collections.Counter(r['subset'] for r in a),primary=collections.Counter(json.loads(r["languages"])[0] for r in a),states=collections.Counter(r['state'] for r in a),decoded=len(b),blank=sum(not r['hypothesis'] for r in b))
print(json.dumps(report));(p/'audit.json').write_text(json.dumps(report,indent=2))

