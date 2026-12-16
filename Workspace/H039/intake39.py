from pathlib import Path as P
import sys
base=P(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'H038-readiness'))
from audit38 import *
dest=root/'h039-private'
dest.mkdir(exist_ok=True)
from preflight38 import reasons,today,validcode
import sqlite3
incoming=dest/'incoming';incoming.mkdir(exist_ok=True)
if not (incoming/'manifest.json').exists():write(incoming/'manifest.json',[])
reg=j(out/'evidence/register.json')
rows=j(incoming/'manifest.json')
blocked={'diagnostic_exposure','low_similarity','shared_second','pcm_failure','source_hash'}
flags={x['id']:sorted(blocked.intersection(x['reasons'])) for x in stream(out/'audio-decisions.jsonl')}
assert len(flags)==10000
order=sorted(flags,key=lambda k:(not flags[k],-len(flags[k]),k))
topics=['Ask about battery and charging','Ask to raise phone volume','Correct a date in a follow-up','Ask about today and tomorrow','Greet and ask what Billu is doing','Describe a bad day and ask for a joke','Cancel an earlier request','Ask for light in a dark room','Ask to play a song without naming an app','Correct a family relationship using fictional details','Ask Billu to run or dance','Ask a question using local Hindi mixed with English']
with (dest/'slots.jsonl').open('w',encoding='utf8') as f:
 for i,k in enumerate(order):emit(f,dict(slot=i+1,original=k,priority=flags[k],scenario=topics[i%len(topics)],approved=False))
ratings=C.defaultdict(list)
if (dest/'reviews.sqlite').exists():
 with sqlite3.connect((dest/'reviews.sqlite').as_uri()+'?mode=ro',uri=True) as db:
  for h,r,s,t in db.execute("select item,reviewer,disposition,note from verdict where kind='audio'"):ratings[h].append((r,s,t))
counts=C.Counter(x['id'] for x in rows);slots=C.Counter(x['slot'] for x in rows)
homes=C.defaultdict(set)
for x in rows:homes[x['evidence'].get('speaker_code')].add(x['evidence'].get('household_code'))
queue=[];status=C.Counter()
with (dest/'replacements.jsonl').open('w',encoding='utf8') as f:
 for x in rows:
  h=x['id'];e=x['evidence'];slot=x['slot']
  assert re.fullmatch('[a-f0-9]{64}',h) and type(slot)==int and 1<=slot<=10000
  bad=set(reasons(e,x,ratings[h],reg['excluded_speakers'],reg['excluded_households'],reg['revoked_consent_ids'],reg['reviewers'],today))
  if reg['verified'] is not True or not all(validcode(v) for v in reg['reviewers']):bad.add('registry')
  if not norm(x['transcript']) or not x['revision'] or len(homes[e.get('speaker_code')])!=1:bad.add('metadata')
  if counts[h]!=1 or slots[slot]!=1 or h in flags:bad.add('reuse')
  try:
   with wave.open(str(incoming/(h+'.wav')),'rb') as w:
    n=w.getnframes();pcm=w.readframes(n)
    if (w.getnchannels(),w.getsampwidth(),w.getframerate())!=(1,2,16000) or len(pcm)!=2*n or not 4000<=n<=480000 or hashlib.sha256(pcm).hexdigest()!=h:bad.add('pcm')
  except (OSError,wave.Error,EOFError):bad.add('pcm')
  if not bad-{'blind_review_or_adjudication','independent_transcript_reviewed'}:queue.append(h)
  status['blocked' if bad else 'await_final_audit']+=1
  emit(f,dict(id=h,slot=slot,replaces=order[slot-1],reasons=sorted(bad),approved=False))
write(dest/'listen.json',queue)
report=dict(priority=sum(bool(v) for v in flags.values()),both=sum(len(v)>1 for v in flags.values()),slots=len(order),incoming=len(rows),listen=len(queue),status=status,approved=0)
write(base/'audio39.json',report);print(report)
if '--review' in sys.argv and queue:
 import desk38 as desk
 desk.out=dest;desk.audio=incoming
 win=desk.tk.Tk();desk.Desk(win,desk.connect(dest/'reviews.sqlite'));win.mainloop()
