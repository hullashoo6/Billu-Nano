from asr38 import *
from score import words,metrics
import time
def main():
 src=(prev/'sra_eval.py').read_text(encoding='utf-8-sig')
 runner=src[:src.index('for j,x in enumerate(sample):')]
 ns={};exec(runner,ns)
 import soundfile as sf
 folder=p.work/'sra';stats=collections.defaultdict(collections.Counter);times=[];wins=collections.Counter()
 for n,x in enumerate(selection):
  file=folder/(x['pcm_sha256']+'.json')
  if not file.exists():
   a,sr=sf.read(p.wav(x),dtype='float32');assert sr==16000
   t=time.perf_counter();hyp=ns['decode'](a);p.save(folder,x,hyp,t)
  h=json.loads(file.read_text(encoding='utf8'));times.append(h['elapsed'])
  m=metrics(words(x['transcript']),words(h['text']))
  for tag in [x['bucket'],'all']:stats[tag].update(m)
  baseline=json.loads((p.work/'indic'/file.name).read_text(encoding='utf8'))
  delta=m['word_edits']-metrics(words(x['transcript']),words(baseline['text']))['word_edits']
  wins['tie' if delta==0 else 'sra_fewer' if delta<0 else 'indic_fewer']+=1
  if n%15==0:print(n,flush=True)
 for m in stats.values():
  m['wer']=round(100*m['word_edits']/m['ref_words'],2);m['cer']=round(100*m['char_edits']/m['ref_chars'],2)
 d=dict(groups=stats,median_ms=round(1000*statistics.median(times)),p95_ms=round(1000*sorted(times)[170]),comparison=wins,selection_sha=p.sha(out/'reserved.json'))
 write(here/'sra180.json',d);print(stats['all'],wins)
if __name__=='__main__':main()
