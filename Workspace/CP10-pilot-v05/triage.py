from review import *
import time,csv
def export():
 records=json.loads(read(dest/'acoustic.json'))
 for l in read(pilot/'manifest.jsonl').splitlines():
  row=json.loads(l);k=row['pcm_sha256'];obj=records[k]
  ref=norm(row['transcript'])
  if not 2<=len(ref)/obj['seconds']<=24:obj['flags'].append('rate')
  obj['bucket']=row['bucket']
  for system,dirname in [('whisper','blind-asr-v05'),('vosk','blind-vosk-v05')]:
   p=root/dirname/(k+'.txt')
   if not p.exists():continue
   try:hyp=norm(read(p))
   except UnicodeError:
    obj[system]='invalid'
    obj['flags'].append(system+'_invalid')
    continue
   obj[system]=round(difflib.SequenceMatcher(None,ref,hyp,autojunk=False).ratio(),3)
   if not hyp:obj['flags'].append(system+'_empty')
  if all(isinstance(obj.get(s),float) and obj[s]<.35 for s in ['whisper','vosk']):obj['flags'].append('both_low')
 stats=dict(audited=len(records),attempts={s:sum(s in x for x in records.values()) for s in ['whisper','vosk']},flags=collections.Counter(t for x in records.values() for t in x['flags']),human_approved=0)
 order=sorted(records,key=lambda k:(-len(records[k]['flags']),k))
 for name,data in [('triage',records),('progress',stats)]:
  f=dest/(name+'.json')
  f.with_suffix('.tmp').write_text(json.dumps(data,indent=1))
  f.with_suffix('.tmp').replace(f)
 if min(stats['attempts'].values())==1000:
  with (dest/'listening-order.csv').open('w',newline='') as f:
   w=csv.writer(f);w.writerow(['wav']);w.writerows([[k+'.wav'] for k in order])
  return True
 return False
if __name__=='__main__':
 for _ in range(360):
  if export() or '--once' in sys.argv:break
  time.sleep(45)