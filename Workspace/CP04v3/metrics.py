import csv,sys,collections
from pathlib import Path
k=Path(__file__).resolve().parent
def get(p):
 r=list(csv.reader(open(p)))[1:]
 assert len(r)==len({x[0] for x in r})==12
 return {x[0]:tuple(map(int,x[1:3])) for x in r}
def scores(names):
 ref=get(k.parent/'CP04v2/paired.csv')
 out=[]
 for n in names:
  m=ref if n=='small' else get(k/(n+'.csv'))
  assert m.keys()==ref.keys() and all(m[i][0]==ref[i][0] for i in ref)
  w,e=map(sum,zip(*m.values()))
  out.append((n,w,e,round(e*100/w,2),sum(m[i][1]<ref[i][1] for i in ref),sum(m[i][1]>ref[i][1] for i in ref)))
 return out
if __name__=='__main__':print(scores(sys.argv[1:]))
