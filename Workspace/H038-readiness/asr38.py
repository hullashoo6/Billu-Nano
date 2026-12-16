import json,sys,runpy,collections,statistics,math,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
prev=here.parent/'CP12-v04'
sys.path.insert(0,str(prev))
import paired as p
from score import words,metrics
source=p.home/'Billu-CP10-private-v04/collection-10000'
assert p.sha(source/'manifest.jsonl')=='89fad9010732aa9259a9ee82b36110e516de1d45459df25b7d80dbc7b305de43'
prior={x['pcm_sha256'] for x in p.sample}
seen={x['pcm_sha256'] for x in p.allrows}
rows=[json.loads(l) for l in (source/'manifest.jsonl').read_text(encoding='utf8').splitlines()]
selection=[]
for g in sorted({x['bucket'] for x in rows}):
 pool=[x for x in rows if x['bucket']==g and x['pcm_sha256'] not in prior]
 selection+=sorted(pool,key=lambda x:hashlib.sha256(('H038-fixed-'+x['pcm_sha256']).encode()).digest())[:30]
assert len({x['pcm_sha256'] for x in selection})==180
p.pilot=source;p.sample=selection
out=source.parent/'h038-private';out.mkdir(exist_ok=True)
def write(f,x):f.write_text(json.dumps(x,indent=2),encoding='utf8')
write(out/'reserved.json',[x['pcm_sha256'] for x in selection])
for x in selection:p.wav(x)
def run():
 sys.argv=['sherpa.py','indic','stream']
 runpy.run_path(str(prev/'sherpa.py'),run_name='__main__')
 d=dict(n=180,prior1000=sum(x['pcm_sha256'] in seen for x in selection),selection_sha=p.sha(out/'reserved.json'),models={})
 edits={}
 for name in sys.argv[1:]:
  by=collections.defaultdict(collections.Counter);times=[];edits[name]=[]
  for x in selection:
   h=json.loads((p.work/name/(x['pcm_sha256']+'.json')).read_text(encoding='utf8'))
   m=metrics(words(x['transcript']),words(h['text']))
   for g in ['all',x['bucket']]:by[g].update(m)
   times.append(h['elapsed']);edits[name].append(m['word_edits'])
  for m in by.values():
   m['wer']=round(100*m['word_edits']/m['ref_words'],2);m['cer']=round(100*m['char_edits']/m['ref_chars'],2)
  d['models'][name]=dict(groups=by,median_ms=round(1000*statistics.median(times)),p95_ms=round(1000*sorted(times)[170]))
  print(name,by['all'])
 d['indic_fewer']=sum(a<b for a,b in zip(edits['indic'],edits['stream']))
 d['stream_fewer']=sum(a>b for a,b in zip(edits['indic'],edits['stream']))
 write(here/'paired180.json',d)
if __name__=='__main__':run()
