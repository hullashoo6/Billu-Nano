from screen import *
import time
out=root/'collection-10000'
for _ in range(600):
 if out.exists():break
 time.sleep(3)
prior=list(rows(pilot/'manifest.jsonl'))
data=list(rows(out/'manifest.jsonl'))
sigs={i['pcm_sha256'] for i in data}
before={i['pcm_sha256'] for i in prior}
assert len(sigs)==len(data)==10000
assert len(sigs&before)==4273
assert sigs=={p.stem for p in out.glob('*.wav')}
assert len({normal(i['transcript']) for i in data})==10000
assert all(i['training_cleared'] is False for i in data)
with (out/'blind-review.csv').open(encoding='utf-8-sig') as f:
 sheet=list(csv.DictReader(f))
assert len(sheet)==10000 and {x['wav'] for x in sheet}=={s+'.wav' for s in sigs}
with (review/'dispositions.csv').open(encoding='utf-8-sig') as f:ledger=list(csv.DictReader(f))
with (root/'review-v05/priority.csv').open(encoding='utf-8-sig') as f:orig={i['wav'][:-4] for i in csv.DictReader(f) if i['reasons']}
assert len(ledger)==727 and {x['old_pcm'] for x in ledger}==before-sigs
assert orig=={x['old_pcm'] for x in ledger if x['in_190']=='True'} and len(orig)==190
assert len({x['replacement_pcm'] for x in ledger})==727 and all(x['replacement_pcm'] in sigs-before for x in ledger)
gold={normal(i['text']) for i in rows(Path('02 Benchmarks/CP02-v0.4/gold.jsonl'))}
assert not gold&{normal(i['transcript']) for i in data}
assert not sigs&{i['pcm_sha256'] for i in rows(Path('15 Diagnostics/CP10-v01/combined-private-inventory.jsonl'))}
report=json.loads((out/'report.json').read_text())
assert digest(out/'manifest.jsonl')==report['manifest_sha256']
cache={key:json.loads((review/(key+'.json')).read_text()) for key in report['sources']}
assert all(not cache[i['source_key']][i['pcm_sha256']] for i in data)
stats=dict(old_flags_held=190,additional_held=537,unique_replacements=727,unique_pcm=len(sigs),unique_normalized_transcripts=10000,exact_cp02_text_matches=0,diagnostic_pcm_matches=0,training_approved=0,blind_sheet_rows=10000)
(here/'verified.json').write_text(json.dumps(stats,indent=2))
print(stats,flush=True)
