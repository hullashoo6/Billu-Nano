from pathlib import Path as P
import csv,json,sys,hashlib,collections
def check(x):
 if not x:raise ValueError('review integrity check failed')
def run(folder,form):
 path=folder/'candidates.jsonl'
 check(hashlib.sha256(path.read_bytes()).hexdigest()=='4a6087a237aea8221bdfa4a532a91b9d201742f533dba940cccad554eecada1f')
 data={r['id']:r for r in map(json.loads,path.open(encoding='utf8'))}
 count=collections.Counter();seen=set()
 with form.open(encoding='utf-8-sig',newline='') as f:
  for row in csv.DictReader(f):
   i=row['id'];check(i in data and i not in seen);seen.add(i)
   r=data[i];x=r['inputs'];y=r['labels']
   check(row['text']==x['text'] and row['previous_user']==' '.join(x['prior_user']))
   if not all(row[k].strip() for k in ('route','mode','reviewer_code','natural_yes_no')):count['pending']+=1
   elif row['route'].strip()==y['route'] and row['mode'].strip()==y['mode'] and row['natural_yes_no'].strip().lower()=='yes':count['agrees']+=1
   else:count['adjudicate']+=1
 check(len(seen)==len(data)==25000)
 print(dict(count))
if __name__=='__main__':run(P(sys.argv[1]),P(sys.argv[2]))