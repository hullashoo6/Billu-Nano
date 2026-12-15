"""Score independently returned copies. Never operate on original blank files."""
from pathlib import Path as P
import csv,sys,collections,json
D=P(__file__).parent
def audit(folder):
 base=P('14 Training data/CP08-review-v03')
 if folder.resolve()==(base/'blank').resolve():raise ValueError('Supply returned copies in a separate directory')
 allowed=set((base/'v02-retained.ids').read_text().split())
 data={x['id']:x for x in map(json.loads,(base.parent/'CP08-review-v02/candidates.jsonl').open(encoding='utf8')) if x['id'] in allowed}
 seen=set();counts=collections.Counter()
 for p in sorted(folder.glob('*.csv')):
  for r in csv.DictReader(p.open(encoding='utf-8-sig',newline='')):
   i=r['id']
   if i not in data or i in seen:raise ValueError('duplicate or excluded ID')
   seen.add(i);x=data[i]['inputs'];y=data[i]['labels']
   if x['text']!=r['text'] or ' '.join(x['prior_user'])!=r['previous_user']:raise ValueError('changed input')
   if not all(r[k].strip() for k in ('route','mode','natural_yes_no','reviewer_code')):continue
   agree=(r['route'].strip()==y['route'] and r['mode'].strip()==y['mode'] and r['natural_yes_no'].strip().lower()=='yes' and not r['comment'].strip())
   counts['agreed' if agree else 'adjudicate']+=1
 counts['pending']=len(allowed)-sum(counts.values())
 print(dict(counts))
if __name__=='__main__':audit(P(sys.argv[1]))