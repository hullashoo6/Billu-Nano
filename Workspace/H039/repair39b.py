from pathlib import Path as P
import sys
base=P(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'H038-readiness'))
from audit38 import *
dest=root/'h039-private'
dest.mkdir(exist_ok=True)
assert digest(dialog)=='bb2f2293b93599dcb7b438b1acdcac17d30cf7ad96212c85560d0ecebb0d08b5'
assert digest(gold/'gold.jsonl')==read(gold/'GOLD.sha256').split()[0]
blocked={shape(x['text']) for x in stream(gold/'gold.jsonl')}|{shape(x['request']) for x in table(gold/'prior/device.csv')}
parent={};first={};flags={};old={};seen=set()
def find(x):
 while parent[x]!=x:
  parent[x]=parent[parent[x]];x=parent[x]
 return x
for x,r in zip(stream(dialog),stream(out/'review-groups.jsonl'),strict=True):
 i=x['id'];assert i==r['id'] and i not in seen and not x['execute'] and not x['persist']
 seen.add(i);g=x['split_group'];parent.setdefault(g,g);a=shape(x['inputs']['text'])
 if r['reasons']:flags[i]=r['reasons']
 else:old[i]=r['review_fold']
 if a in blocked:assert i in flags
 else:
  p,q=sorted([find(first.setdefault(a,g)),find(g)])
  parent[q]=p
assert len(flags)==16056 and len(seen)==250000
folds=C.Counter();actions=C.Counter();moved=0;counts=C.Counter()
allow=set('age_seconds old pending old_person question last_target saved_name riddle previous_question alarm'.split())
with (dest/'review39.jsonl').open('w',encoding='utf8') as f,(dest/'resolution39.jsonl').open('w',encoding='utf8') as d:
 for x in stream(dialog):
  i=x['id'];why=flags.get(i,[]);g=x['split_group'];u=x['inputs'].copy();s=x['script'];ops=[];reject=[]
  if set(why)-{'cross_group','context_rebuild','previous_finding'}:reject.append('protected_or_unresolved')
  if 'cross_group' in why:ops.append('linked')
  if 'context_rebuild' in why:
   c=x['legacy_metadata']['context'];age=c.get('age_seconds',0)
   clock=c.get('old')
   validclock=isinstance(clock,dict) and set(clock)=={'hour12','minute'} and all(type(v)==int for v in clock.values()) and 1<=clock['hour12']<=12 and 0<=clock['minute']<=59
   if set(c)-allow or type(age) not in (int,float) or age<0 or any(type(v) not in (str,int,float,bool) for k,v in c.items() if not (k=='old' and validclock)):reject.append('complex_state')
   else:u['prior_state']=c;ops.append('state_restored')
  if 'previous_finding' in why:
   t=u['text'];dev=bool(re.search('[\u0900-\u097f]',t));lat=bool(re.search('[a-zA-Z]',t))
   s='mixed' if dev and lat else 'devanagari' if dev else 'latin' if lat else None
   if not s:reject.append('unknown_script')
   else:ops.append('script_recomputed')
  fold=None if reject else bucket(find(g))
  if i in flags:
   assert reject or ops
   emit(d,dict(id=i,previous=why,actions=ops,excluded=reject,fold=fold,approved=False))
   actions.update(reject or ops);counts['excluded' if reject else 'repaired']+=1
  elif old[i]!=fold:moved+=1
  if fold:
   folds[fold]+=1
   emit(f,dict(id=i,inputs=u,script=s,split_group=g,review_fold=fold,approved=False,execute=False,persist=False))
byshape={};bygroup={};ids=set()
for x in stream(dest/'review39.jsonl'):
 a=shape(x['inputs']['text']);g=x['split_group'];v=x['review_fold']
 assert a and a not in blocked and byshape.setdefault(a,v)==bygroup.setdefault(g,v)==v
 assert not x['approved'] and x['id'] not in ids
 ids.add(x['id'])
ledger=list(stream(dest/'resolution39.jsonl'))
assert len(ledger)==len(flags) and {x['id'] for x in ledger}==set(flags) and seen-ids=={x['id'] for x in ledger if x['excluded']}
report=dict(flagged=len(flags),outcomes=counts,actions=actions,folds=folds,other_reassigned=moved,leakage_hits=0,approved=0,ledger=digest(dest/'resolution39.jsonl'),pool=digest(dest/'review39.jsonl'))
write(base/'text39.json',report);print(report)
