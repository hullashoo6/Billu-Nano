import csv,json,collections
cases=list(map(json.loads,open('gold.jsonl',encoding='utf8')))
scores=list(csv.DictReader(open('overlap.csv',encoding='utf-8-sig')))
assert len(cases)==len(scores)==50000
assert sum(int(x['exact']) for x in scores)==0
sus={x['family'] for x,s in zip(cases,scores) if float(s['nearest_cosine'])>=.85}
print('near',sum(float(s['nearest_cosine'])>=.85 for s in scores),'families',len(sus),'retained',sum(x['family'] not in sus for x in cases))
with open('quarantine.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['id','family','similarity'])
 for x,s in zip(cases,scores):
  if x['family'] in sus:w.writerow([x['id'],x['family'],s['nearest_cosine']])
a={x['family']:x['section'] for x in cases}
groups=collections.defaultdict(collections.Counter)
for x in csv.DictReader(open('diagnostic.csv')):
 if x['family'] in sus:continue
 d=groups[x['model'],a[x['family']]]
 for k in ['n','action_mode_flags','comparable_intents','correct_intents']:d[k]+=int(x[k])
with open('filtered.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['model','set','N','flagged_modes','comparable','intent_hits'])
 for k,d in groups.items():w.writerow([*k,*d.values()])
