from paired import *
from score import words,metrics
import statistics,random
def report():
 results={};errors={}
 for name in ['vosk','vaani','sra','indic','stream','nbest','phonetic','grammar']:
  folder=work/name;by=collections.defaultdict(collections.Counter);timing=[];errors[name]=[]
  for x in sample:
   f=folder/(x['pcm_sha256']+'.json')
   if not f.exists():break
   obj=json.loads(f.read_text())
   hyp=obj['text']
   m=metrics(words(x['transcript']),words(hyp))
   m['invalid_utf8']=int(chr(65533) in hyp)
   for b in ['all',x['bucket']]:by[b].update(m)
   timing.append(obj['elapsed']);errors[name].append((m['word_edits'],m['ref_words']))
  print(name,len(timing),flush=True)
  if len(timing)!=30:continue
  for m in by.values():
   m['wer']=round(100*m['word_edits']/m['ref_words'],2);m['cer']=round(100*m['char_edits']/m['ref_chars'],2)
  results[name]=dict(scores=by,median_seconds=round(statistics.median(timing),3))
  print([m['wer'] for m in by.values()],by['all']['cer'],by['all']['empty'],by['all']['invalid_utf8'],results[name]['median_seconds'])
 if len(results)!=8: return
 for name in results:
  rng=random.Random(123);delta=[]
  for _ in range(3000):
   idx=[rng.randrange(10)*3+b for b in range(3) for _ in range(10)]
   delta.append(100*sum(errors[name][i][0]-errors['vosk'][i][0] for i in idx)/sum(errors[name][i][1] for i in idx))
  delta.sort()
  results[name]['paired_delta_95']=[round(delta[j],2) for j in [75,2924]]
  results[name]['wins_vs_vosk']=sum(p[0]<q[0] for p,q in zip(errors[name],errors['vosk']))
 assert len({m['scores']['all']['ref_words'] for m in results.values()})==1
 assert len(set(x['pcm_sha256'] for x in sample))==30
 (here/'paired-results.json').write_text(json.dumps(dict(sample_seconds=sum(x['seconds'] for x in sample),models=results),indent=2))
if __name__=='__main__':report()