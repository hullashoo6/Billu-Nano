from screen import *
import sys
root=P(sys.argv[1])/'speech'
def words(t):return norm(re.sub('<[^>]*>',' ',t)).split()
def distance(a,b):
 v=list(range(len(b)+1))
 for i,x in enumerate(a):
  w=[i+1]
  for j,y in enumerate(b):w.append(min(v[j+1]+1,w[j]+1,v[j]+(x!=y)))
  v=w
 return v[-1]
cc=collections.defaultdict(collections.Counter)
for r in rows(root/'asr_pairs.jsonl'):
 a=words(r['transcript']);b=words(r['hypothesis']);c=cc[r['subset']]
 if a:c.update(clips=1,words=len(a),errors=distance(a,b),empty=int(not b))
with open(root/'scores.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['subset','clips','words','edits','empty','WER_percent'])
 for k,c in cc.items():w.writerow([k,c['clips'],c['words'],c['errors'],c['empty'],round(100*c['errors']/c['words'],2)])
