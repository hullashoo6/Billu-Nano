from audit import *
def mask(s):
 return re.sub(r'\d+',' # ',s).strip()
def signature(s):
 return ' '.join(mask(s).split())
templates=Counter(signature(t) for t in refs)
plans=defaultdict(set);by_text=defaultdict(set);review=defaultdict(list)
affected=0
for x in rows(c):
 t=norm(x['text']);ctx=dict(x['context'])
 if signature(t) in templates:affected+=1
 # Screening only. Expiry is meaningful, retain the 12 and 30 second boundaries.
 if 'age_seconds' in ctx:
  n=ctx['age_seconds']
  ctx['age_seconds']='fresh' if n<=12 else 'recent' if n<=30 else 'expired'
 k=(t,json.dumps(ctx,sort_keys=True))
 plan=(x['label'],x['mode'],str(x['execute']))
 plans[k].add(plan);by_text[t].add(plan);review[t].append((x['id'],x['label'],x['mode'],x['execute']))
multi=[k for k in by_text if len(by_text[k])>1]
with (out/'context-review.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['group','row_id','label','mode','execute'])
 for i,k in enumerate(multi):
  for r in review[k]:w.writerow([i,*r])
v5=json.loads(lzma.open(root/'V5/data.xz').read())[0]
prior=Counter(norm(row[0]) for row in v5)
result=dict(multi_plan_strings=len(multi),multi_plan_rows=sum(len(review[t]) for t in multi),age_bucket_conflicts=sum(len(v)>1 for v in plans.values()),numeric_template_overlap_rows=affected,V5_rows=len(v5),V5_unique=len(prior),V5_exposed_rows=sum(prior[t] for t in refs),V5_retained_candidate_strings=len(text.keys()&prior.keys()))
(out/'screen.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print(result)
