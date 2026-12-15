import csv,collections,sys
groups=collections.defaultdict(collections.Counter)
seen=set()
for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')):
 if r['eligible']!='1':continue
 key=(r['speaker_code'],r['version'])
 pair=(*key,r['pair'])
 assert all(pair) and pair not in seen
 seen.add(pair)
 outcome=r['outcome']
 assert outcome in ['correct','fallback','wrong','missed','wrong_action']
 groups[key][outcome]+=1
if not groups:print('No scored turns')
for key,c in groups.items():
 n=sum(c.values())
 print(key,n-c['correct'],n,round(100*(1-c['correct']/n),2),dict(c))
