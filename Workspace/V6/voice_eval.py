from voice import *
import csv,sys,collections
def rows(f):return [json.loads(l) for l in open(f+'.jsonl',encoding='utf8')]
for n in sys.argv[1:]:
 b=Billu('m'+n+'.bin');g=json.loads(Path('guard'+n+'.json').read_text())
 stats=collections.defaultdict(collections.Counter)
 details=[]
 def check(group,t,k,c):
  q=assess(b,g,t,c)
  z=stats[group];z['total']+=1;z['correctIntent']+=int(q['intent']==k)
  z[q['route']]+=1
  if k not in BLOCK:
   z['nonblock']+=1
   if q['intent']==k:z['correctReviewed']+=int(q['route']=='review')
  else:
   z['neg']+=1;z['negativeReview']+=int(q['route']=='review')
  details.append([group,t,k,c,q])
 for lang in ['hi_in','mr_in','pa_in']:
  for x in rows(lang+'test'):check(lang,x[4],'NO_ACTION',{})
 for k,a,t,c,s in rows('spoken'):
  check('clean32',t,k,c);check('spoken32',s,k,c)
 for l in open('phone20.txt',encoding='utf8'):
  if l.startswith('AUDIO'):
   x=l.split('\t');check('spoken12',x[4],x[2],{})
 print(n,dict(stats))
 Path('voiceReport'+n+'.json').write_text(json.dumps(dict(stats=stats,details=details),ensure_ascii=False,indent=1),encoding='utf8')
