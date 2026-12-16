from pathlib import Path
import wave,hashlib,re,json,collections,unicodedata,difflib,sys
import numpy as np
root=Path.home()/'Billu-CP10-private-v04'
pilot=root/'pilot-1000'
dest=root/'review-v05'
dest.mkdir(exist_ok=True)
def norm(t):
 t=re.sub(r'<[^>]+>',' ',t)
 return ''.join(x for x in unicodedata.normalize('NFC',t.casefold()) if unicodedata.category(x)[0] in 'LMN')
def read(f):return f.read_text(encoding='utf-8-sig')
def audit():
 results={}
 for p in sorted(pilot.glob('*.wav')):
  with wave.open(str(p),'rb') as w:
   assert (w.getframerate(),w.getsampwidth(),w.getnchannels())==(16000,2,1)
   raw=w.readframes(w.getnframes())
  assert hashlib.sha256(raw).hexdigest()==p.stem
  a=np.frombuffer(raw,dtype='<i2').astype(float)/32768
  frames=a[:(len(a)//320)*320].reshape(-1,320)
  power=np.sqrt((frames**2).mean(1))
  quiet=(power<0.003)
  flags=[]
  if quiet.mean()>.35:flags.append('quiet_over_35pct')
  if (abs(a)>.999).mean()>.001:flags.append('peak_over_0.1pct')
  if np.max(power)<.03:flags.append('low_peak_frame')
  if len(a)<32000:flags.append('under_2s')
  results[p.stem]=dict(seconds=len(a)/16000,flags=flags)
 assert len(results)==1000
 (dest/'acoustic.json').write_text(json.dumps(results))
def compare():
 results=json.loads(read(dest/'acoustic.json'))
 texts=set()
 for l in read(pilot/'manifest.jsonl').splitlines():
  row=json.loads(l);key=row['pcm_sha256'];item=results[key]
  ref=norm(row['transcript'])
  assert abs(row['seconds']-item['seconds'])<.001
  if ref in texts:item['flags'].append('repeat_text')
  texts.add(ref)
  if not 2<=len(ref)/item['seconds']<=24:item['flags'].append('check_text_rate')
  item['bucket']=row['bucket']
  f=root/'blind-asr-v05'/(key+'.txt')
  if f.exists():
   try:hyp=norm(read(f))
   except UnicodeDecodeError:
    item['flags'].append('invalid_asr_utf8')
    continue
   item['similarity']=round(difflib.SequenceMatcher(None,ref,hyp,autojunk=False).ratio(),3)
   if not hyp:item['flags'].append('empty_asr')
   elif item['similarity']<.35:item['flags'].append('low_asr_agreement')
 stats=dict(attempts=sum('similarity' in v or 'invalid_asr_utf8' in v['flags'] for v in results.values()),audited=len(results),asr=sum('similarity' in v for v in results.values()),flag_counts=collections.Counter(z for i in results.values() for z in i['flags']),flagged=sum(bool(i['flags']) for i in results.values()),human_approved=0)
 (dest/'review.json').write_text(json.dumps(results))
 (Path(__file__).parent/'review-summary.json').write_text(json.dumps(stats,indent=2))
 print(stats)
if __name__=='__main__':
 if 'compare' not in sys.argv:audit()
 compare()