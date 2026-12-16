import io,json,hashlib,collections,re,wave,csv,unicodedata
from pathlib import Path
import duckdb,soundfile
root=Path.home()/'Billu-CP10-private-v04'
here=Path(__file__).resolve().parent
first=root/'pilot-1000'
out=root/'review-v05'
def load(p):return [json.loads(x) for x in p.read_text(encoding='utf-8-sig').splitlines()]
def sha(x):return hashlib.sha256(x).hexdigest()
def norm(s):
 return ''.join(c for c in unicodedata.normalize('NFC',re.sub(r'<[^>]+>',' ',s).casefold()) if unicodedata.category(c)[0] in 'LMN')
batch=load(first/'manifest.jsonl')
assert len(batch)==1000
db=duckdb.connect()
db.execute('set threads=1')
verified=set()
for k in ['m0','v12','v29']:
 subset={x['row']:x for x in batch if x['source_key']==k}
 src=root/(k+'.parquet')
 cur=db.execute('select file_row_number,audio.bytes,transcript from read_parquet(?,file_row_number=true)',[str(src)])
 for n,blob,ref in iter(cur.fetchone,None):
  if n not in subset:continue
  i=subset[n]
  x,hz=soundfile.read(io.BytesIO(blob),dtype='int16')
  assert hz==16000 and x.ndim==1 and sha(x.astype('<i2').tobytes())==i['pcm_sha256']
  assert i['transcript']==ref.strip()
  verified.add(i['pcm_sha256'])
 print(k,len(verified),flush=True)
assert len(verified)==1000
gold={norm(x['text']) for x in load(Path('02 Benchmarks/CP02-v0.4/gold.jsonl'))}
old={x['pcm_sha256'] for x in load(Path('15 Diagnostics/CP10-v01/combined-private-inventory.jsonl'))}
import time
pilot=root/'pilot-5000'
for _ in range(300):
 if pilot.exists():break
 time.sleep(3)
allrows=load(pilot/'manifest.jsonl')
ids={i['pcm_sha256'] for i in allrows}
assert len(allrows)==len(ids)==5000 and not ids&old and allrows[:1000]==batch
assert ids=={p.stem for p in pilot.glob('*.wav')}
assert all(i['training_cleared'] is False for i in allrows)
sheets=list(csv.reader((pilot/'blind-review.csv').open(encoding='utf-8-sig')))[1:]
assert len(sheets)==5000 and {i[0] for i in sheets}=={k+'.wav' for k in ids}
hits=[i['pcm_sha256'] for i in allrows if norm(i['transcript']) in gold]
text=collections.Counter(norm(i['transcript']) for i in allrows)
review=json.loads((out/'acoustic.json').read_text())
assert set(review)==verified
stats=dict(original_source_audio_text_matches=len(verified),original_acoustic_flags=sum(bool(x['flags']) for x in review.values()),unique_audio=len(ids),prior_pcm_matches=len(ids&old),cp02_exact_normalized=len(hits),repeat_text_groups=sum(v>1 for v in text.values()),review_sheet_rows=len(sheets),first_1000_unchanged=True,training_approved=0)
(out/'extra-checks.json').write_text(json.dumps(dict(matches=hits,repeats=[x['pcm_sha256'] for x in allrows if text[norm(x['transcript'])]>1])))
(here/'independent-audit.json').write_text(json.dumps(stats,indent=2))
print(stats)