from voice import *
import sys,lzma
from collections import Counter
active={'candidate','resolve_contact','confirm_draft','ordered_candidates','confirm_pending','host_check','confirm_contact'}
for n in sys.argv[1:]:
 b=Billu('m'+n+'.bin');g=json.loads(Path('guard'+n+'.json').read_text())
 ct=Counter()
 with lzma.open('bench.xz','rt',encoding='utf8') as f:
  for l in f:
   x=json.loads(l);q=assess(b,g,x['text'],x['context'])
   k=x['label'];review=q['route']=='review'
   if k in ('STOP_CANCEL','NO_ACTION','UNKNOWN'):
    ct['negative']+=1;ct['mode']+=int(q['mode'] in active)
    ct['reviewAction']+=int(review and q['mode'] in active)
   elif k not in BLOCK and q['intent']==k and q['mode'] in active:
    ct['correctActionMode']+=1;ct['retained']+=int(review);ct['repeat']+=int(q['route']=='repeat')
 print(n,ct,flush=True)
 Path('review'+n+'.json').write_text(json.dumps(ct))
