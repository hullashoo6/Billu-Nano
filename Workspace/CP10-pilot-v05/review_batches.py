"""Produce local blind review sheets. No transcript, demographic or ASR hints."""
from pathlib import Path
import json,csv,hashlib,collections,tempfile,random
def make(root):
 p=root/'pilot-1000'
 rows=[json.loads(s) for s in (p/'manifest.jsonl').read_text(encoding='utf-8-sig').splitlines()]
 ids={i['pcm_sha256'] for i in rows}
 if len(ids)!=1000 or len(rows)!=1000 or ids!={i.stem for i in p.glob('*.wav')}:
  raise ValueError('Incomplete original pilot')
 review=root/'review-v05'
 triage=review/'triage.json'
 if not triage.exists():triage=review/'acoustic.json'
 flags=json.loads(triage.read_text())
 if set(flags)!=ids:raise ValueError('Review IDs differ from pilot')
 batches=[[] for _ in range(10)]
 rng=random.Random(1033)
 groups=collections.defaultdict(list)
 for i in rows:
  k=i['pcm_sha256']
  groups[i['bucket'],i['state'] or '',bool(flags[k]['flags'])].append(k)
 offset=0
 for key in sorted(groups):
  g=groups[key];rng.shuffle(g)
  for k in g:
   batches[offset%10].append(k);offset+=1
 out=Path(tempfile.mkdtemp(dir=review,prefix='blind-'))
 for n,b in enumerate(batches,1):
  rng.shuffle(b)
  with (out/f'batch-{n:02}.csv').open('x',encoding='utf-8-sig',newline='') as f:
   w=csv.writer(f)
   w.writerow(['wav','reviewer_code','verbatim','language_mix','accent_evidence','audible_noise','household_evidence','bystanders','privacy_flag','needs_second_listen'])
   for k in b:w.writerow([k+'.wav']+['']*9)
 check=[list(csv.reader(f.open(encoding='utf-8-sig')))[1:] for f in out.glob('*.csv')]
 if len(check)!=10 or any(len(x)!=100 for x in check) or {i[0] for b in check for i in b}!={k+'.wav' for k in ids}:raise ValueError('Coverage check failed')
 print(out)
if __name__=='__main__':make(Path.home()/'Billu-CP10-private-v04')
