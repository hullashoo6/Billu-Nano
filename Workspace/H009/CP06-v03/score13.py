from get13 import *
import os,subprocess as sp,csv,re,unicodedata
adb=str(P(os.environ['LOCALAPPDATA'])/'Android/Sdk/platform-tools/adb.exe')
def norm(s):return re.sub('[।,.?!]','',unicodedata.normalize('NFC',s)).strip().split()
def dist(x,y):
 t=list(range(len(y)+1))
 for i,w in enumerate(x):
  r=[i+1]
  for j,v in enumerate(y):r.append(min(t[j+1]+1,r[j]+1,t[j]+int(w!=v)))
  t=r
 return t[-1]
def score(tag):
 refs={x['file']:x['ref'] for x in json.loads((d/(tag+'.json')).read_text(encoding='utf8'))}
 lines=sp.check_output([adb,'exec-out','run-as','app.sahayak','cat','cache/names47.tsv']).decode().splitlines()
 assert len(lines)==8+len(refs)
 rows=[];hits=[0,0];err=[0,0];n=0
 for i,s in enumerate(lines):
  k,v,h=s.split('\t')
  if i<8:
   for j,t in enumerate([v,h]):hits[j]+=k in norm(t)
   rows.append([k,v,h]);continue
  ref=refs[k];n+=len(norm(ref))
  for j,t in enumerate([v,h]):err[j]+=dist(norm(ref),norm(t))
  rows.append([ref,v,h])
 print(tag,'name hits /8',hits,'WER errors',err,'words',n)
 if tag=='clips':
  with (d/'names13.tsv').open('w',encoding='utf8',newline='') as f:csv.writer(f,delimiter='\t').writerows(rows[:8])
  print('name in human speech',[[int('लक्खा सिंह' in ' '.join(norm(y))) for y in r[1:]] for r in rows[8:] if 'लक्खा सिंह' in r[0]])
 (tmp/(tag+'-private.json')).write_text(json.dumps(rows,ensure_ascii=False),encoding='utf8')
 (d/(tag+'-metrics.json')).write_text(json.dumps(dict(order=['Vosk','Vaani'],synthetic_hits=hits,errors=err,words=n,clips=len(refs))))
if __name__=='__main__':score('clips')
