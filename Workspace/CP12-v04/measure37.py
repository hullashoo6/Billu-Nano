from paired import *
from score import words,metrics
import statistics,math
generated=json.loads((work/'generated37/manifest.json').read_text())
def evaluate(rows,folder):
 v=collections.Counter();ms=[];ram=[];cut=[];lost=0;neg=0;fails=0
 for j,x in enumerate(rows):
  f=work/folder/(x['pcm_sha256']+'.json')
  if not f.exists():return None
  y=json.loads(f.read_text(encoding='utf8'))
  ref=words(x['transcript']);hyp=words(y['text'])
  v.update(metrics(ref,hyp))
  ms.append(y['ms'] if 'ms' in y else 1000*y['elapsed'])
  if 'pssKB' in y:ram.append(y['pssKB'])
  fails+=int('error' in y)
  if x['bucket'].startswith('pause'):cut.append(int(hyp[-2:]==ref[-2:]))
  if 'मत' in ref:
   neg+=1;lost+=int('मत' not in hyp)
 return dict(n=len(ms),wer=round(100*v['word_edits']/v['ref_words'],2),cer=round(100*v['char_edits']/v['ref_chars'],2),exact=v['exact'],empty=v['empty'],errors=fails,words=v['ref_words'],edits=v['word_edits'],ms_median=round(statistics.median(ms)),ms_p95=round(sorted(ms)[math.ceil(.95*len(ms))-1]),max_sampled_pss_kib=max(ram,default=None),suffix=cut,negations=neg,missing_mat=lost)
def report():
 data={}
 for label,rows,prefix in [('archive',sample,'run37_'),('generated',generated,'cmd37_')]:
  assert len(rows)==len(set(x['pcm_sha256'] for x in rows))==30
  data[label]={}
  for name in [prefix+e for e in ['vosk','vaani','platform','pipe']]+['sra','stream','indic','vaani']:
   r=evaluate(rows,name)
   if r:
    data[label][name]=r
    print(label,name,r['wer'],r['exact'],r['ms_median'],sum(r['suffix']),r['missing_mat'],r['empty'])
  if label=='generated':
   for name,r in data[label].items():
    r['singles']=evaluate(rows[:20],name)
    r['pauses']=evaluate(rows[20:],name)
 data['generated_manifest_sha256']=sha(work/'generated37/manifest.json')
 (here/'outcomes.json').write_text(json.dumps(data,indent=2))
if __name__=='__main__':report()
