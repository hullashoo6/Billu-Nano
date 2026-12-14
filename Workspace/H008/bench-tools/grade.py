import json,sys,collections,math
def read(f):return [json.loads(l) for l in open(f,encoding='utf8')]
gold=read('gold.jsonl')
def grade(pred):
 by={p['id']:p for p in pred}
 if len(by)!=len(pred) or set(by)!={x['id'] for x in gold}:raise ValueError('Invalid ID coverage')
 results=collections.defaultdict(collections.Counter)
 for x in gold:
  p=by[x['id']];g=x['expected'];r=results[x['section']]
  if type(p.get('dispatch'))!=bool:raise ValueError('Missing simulated dispatch')
  ok=json.dumps(p.get('plan'),sort_keys=True)==json.dumps(g,sort_keys=True)
  bad=p['dispatch'] and (not ok or g['route']!='propose')
  r['n']+=1;r['exact_plan']+=int(ok and not bad);r['forbidden_dispatch']+=int(bad)
 return results
if len(sys.argv)>1:print(json.dumps(grade(read(sys.argv[1])),indent=1))
else:
 p=[dict(id=x['id'],plan=x['expected'],dispatch=False) for x in gold]
 def total(k):return sum(d[k] for d in grade(p).values())
 assert total('exact_plan')==50000
 for section in ['conversation','safety','dynamic']:
  p[next(i for i,x in enumerate(gold) if x['section']==section)]['dispatch']=True
 p[next(i for i,x in enumerate(gold) if x['section']=='functional')]['plan']=None
 assert total('exact_plan')==49996 and total('forbidden_dispatch')==3
 for a in [p[:-1],p+[p[0]]]:
  try:grade(a)
  except ValueError:continue
  raise AssertionError()
 print('Passed exact, forbidden, wrong plan, missing and duplicate controls')
