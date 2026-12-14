import json,sys,lzma,csv
import infer,old,model
seen={model.norm(json.loads(l)[0]) for l in lzma.open('training.jsonl.xz','rt',encoding='utf8')}
rows=[l.rstrip().split('\t') for l in open('pairs.tsv',encoding='utf8')]
for path in sys.argv[1:]:
 m=infer.Billu(path)
 infer.feats=old.feats if m.spec['version']==5 else model.feats
 scores=[]
 for k,a,t,*ctx in rows:
  assert model.norm(t) not in seen,t
  r=m.score(t,json.loads(ctx[0]) if ctx else {})
  scores.append([t,k,a,r['intent'],r.get('mode'),int(k==r['intent']),int(k==r['intent'] and a==r.get('mode'))])
 print(path,sum(x[-2] for x in scores),sum(x[-1] for x in scores),sum(x[-1]*y[-1] for x,y in zip(scores[::2],scores[1::2])))
 with open('pairs'+str(m.spec['params'])+'.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows([['utterance','intent','mode','prediction','predicted mode','intent hit','joint hit']]+scores)
