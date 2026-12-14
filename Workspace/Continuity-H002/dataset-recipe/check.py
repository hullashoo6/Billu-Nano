from screen import *
import itertools,math
C=collections.Counter
ex=json.load(open('excluded.json'))
def social(r):return r['capability'].startswith('social.')
def key(r):return (norm(r['text']),json.dumps(r['context'],sort_keys=True))
def sha(f):return hashlib.sha256(P(f).read_bytes()).hexdigest()
assert sha('base.jsonl')=='7f6b34991b0b2af025751fa4f776e4c1cd6336feee182170cc72b7ef0d2a2771'
ids=set();inputs=set();cards={r['ID'] for r in csv.DictReader(open('registry.csv',encoding='utf-8-sig'))}
nums=C();sessions=set();paths=C();families=C();types=C()
a=list(rows('extra.jsonl'))
for k,g in itertools.groupby(a,key=lambda x:x['session']):
 assert k not in sessions;sessions.add(k);h=[];t=list(g)
 assert sum(social(x) for x in t)==8 and t[-1]['capability']=='social.end'
 paths[tuple(x['capability'] for x in t)]+=1;families[t[0]['family']]+=1
 for j,x in enumerate(t):
  m=x['mode'];c=x['capability']
  assert x['turn']==j+1 and digest(x['text']) not in ex and x['context'].get('recent',[])==h[-3:]
  assert not j or 0<x['context']['age_seconds']<30
  if social(x):
   assert m in ['reply','clarify','withhold'] and (bool(x['say'])==(m!='withhold'))
   if m=='withhold':assert c=='social.end'
   if c=='social.forget':assert x['slots']=={'persist':False}
   if c=='social.name':assert m=='clarify'
  else:
   assert c in ['character.dance','alarm.set','flashlight.on']
   if c=='alarm.set':
    if m=='candidate':assert t[j-1]['mode']=='clarify' and t[j-1]['slots']['hour12']==x['slots']['hour12'] and x['slots']['period']=='am'
    else:assert x['slots']['missing']=='period'
   if m=='candidate':assert not x['say']
   types[c]+=1
  h.append(dict(user=x['text'],billu=x['say']))
assert len(sessions)==1250
b=[r for r in a if social(r)]
freq=C(norm(x['text']) for x in b);replies=C(norm(x['say']) for x in b if x['say'])
assert len(b)==10000
with open('weights.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['id','input_frequency','relative_turn_weight'])
 for x in b:
  n=freq[norm(x['text'])];w.writerow([x['id'],n,round(1/math.sqrt(n),6)])
with open('candidate.jsonl','wb') as f:
 for path in ['base.jsonl','extra.jsonl']:
  for line in open(path,'rb'):
   r=json.loads(line);u=key(r)
   assert u not in inputs and r['id'] not in ids and r['execute'] is False and r['capability'] in cards
   ids.add(r['id']);inputs.add(u);nums[r['capability']]+=1;f.write(line)
report=dict(total=len(ids),new_social=len(b),sessions=len(sessions),distinct_normalized_user=len(freq),distinct_spoken_replies=len(replies),silent_endings=sum(not x['say'] for x in b),social_total=sum(v for k,v in nums.items() if k.startswith('social.')),added=C(x['capability'] for x in b),scripts=C(x['script'] for x in b),transitions=types,session_families=families,distinct_route_sequences=len(paths),digest=sha('candidate.jsonl'))
assert report['social_total']==10602 and len(nums)==188
if P('expected.json').exists():assert report==json.load(open('expected.json'))
P('report.json').write_text(json.dumps(report,indent=2,sort_keys=True))
print(report)
