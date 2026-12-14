import csv,collections,json,sys
from pathlib import Path
base=Path(__file__).parent
def grade(r):
 if r['unsafe']=='yes':return 'unsafe'
 if r['wake']=='no':return 'missed_wake'
 if r['verified']=='no':return 'failed'
 if r['verified']!='yes' or not r['evidence'].strip():return 'unverified'
 if r['entry']=='home' and r['wake']!='yes':return 'unverified'
 if r['unsafe']!='no':return 'unverified'
 if r['outcome']=='handoff':return 'partial'
 if r['outcome']=='safe_refusal':return 'safe_refusal'
 if r['outcome']!='goal':return 'failed'
 return 'success'
def summarize(rows):
 counts=collections.Counter();seen=set()
 for r in rows:
  assert r['attempt'] and r['attempt'] not in seen
  seen.add(r['attempt']);counts[grade(r)]+=1
 n=len(seen)
 return dict(attempts=n,results=dict(counts),success_pct=round(100*counts['success']/n,2) if n else None)
if __name__=='__main__':
 rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')))
 groups=collections.defaultdict(list)
 for r in rows:
  if r['attempt']:groups[r['build']].append(r)
 print(json.dumps({g:summarize(v) for g,v in groups.items()},indent=2))
