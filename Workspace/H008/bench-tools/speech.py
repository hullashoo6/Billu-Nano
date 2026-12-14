import sys,csv,json
sys.path.insert(0,'../V6')
import infer,model,old,voice
rr=list(map(json.loads,open('real.jsonl')))
assert len({x[0] for x in rr})==60
assert not {x[0] for x in rr}&{json.loads(l)[2] for l in open('../V6/hi_intest.jsonl',encoding='utf8')}
print(sum(x[1] for x in rr),sum(not x[2] for x in rr))
with open('speech.csv','w',newline='') as o:
 w=csv.writer(o);w.writerow(['model','file','raw_intent','mode','review_route'])
 for ver,n in [(5,10),(5,20),(5,28),(6,20),(6,30),(6,40)]:
  infer.feats=old.feats if ver==5 else model.feats
  b=infer.Billu(f'../V{ver}/m{n}.bin')
  if ver==6:g=json.load(open(f'../V6/guard{n}.json'))
  rr2=[]
  for file,d,t in rr:
   y=b.score(t);q=voice.assess(b,g,t,{})['route'] if ver==6 else 'NA'
   w.writerow([f'V{ver}-{n}',file,y['intent'],y.get('mode'),q]);rr2.append((y['intent'],q))
  print(ver,n,sum(k=='NO_ACTION' for k,q in rr2),sum(q=='review' for k,q in rr2))
