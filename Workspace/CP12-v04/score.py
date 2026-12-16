from pathlib import Path
import collections as C,hashlib,json,re,unicodedata
here=Path(__file__).resolve().parent
root=Path.home()/'Billu-CP10-private-v04'
def words(s):
 s=unicodedata.normalize('NFKC',s).casefold()
 s=re.sub(r'<[^>]*>|\[[^\]]*\]',' ',s)
 return ''.join(c if unicodedata.category(c)[0] in 'LMN' else ' ' for c in s).split()
def dist(a,b):
 if len(a)<len(b):a,b=b,a
 p=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  q=[i]
  for j,y in enumerate(b,1):q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
  p=q
 return p[-1]
def get(path):
 try:return words(path.read_text(encoding='utf-8-sig'))
 except (UnicodeError,FileNotFoundError):return []
def metrics(ref,hyp):
 a,b=''.join(ref),''.join(hyp)
 return dict(ref_words=len(ref),ref_chars=len(a),word_edits=dist(ref,hyp),char_edits=dist(a,b),exact=int(ref==hyp),empty=int(not hyp),clips=1)
def repeated(seq):
 return any(seq[j:j+3]==seq[j+3:j+6]==seq[j+6:j+9] for j in range(len(seq)-8))
def run():
 source=root/'pilot-1000/manifest.jsonl'
 assert hashlib.sha256(source.read_bytes()).hexdigest()=='edbb71cf66b74a8c1cc810cf396ab129545a933657c78ff9e46a9a45669b5c0c'
 diag=C.Counter();seen=set();totals=C.defaultdict(C.Counter);wins=C.Counter();layers=C.Counter();curly=0;trace=hashlib.sha256()
 for line in source.read_text(encoding='utf8').splitlines():
  x=json.loads(line);k=x['pcm_sha256'];assert k not in seen;seen.add(k)
  ref=words(x['transcript']);assert ref
  curly+=int(bool(re.search(r'\{[^}]*[a-zA-Z]',x['transcript'])))
  f=k+'.txt'
  vosk=get(root/'blind-vosk-v05'/f)
  first=get(root/'blind-asr-v05'/f)
  wh=first;stage='original'
  for stage2 in ['whisper_retry','whisper_final','whisper_padded']:
   if not wh:wh=get(root/'review-v06'/stage2/f);stage=stage2
  layers[stage]+=1
  assert vosk and wh
  trace.update(json.dumps([k,ref,vosk,first,wh]).encode())
  for label,w in [('ref',ref),('vosk',vosk),('whisper',wh)]:
   diag[label+'_tokens']+=len(w)
   diag[label+'_triple_trigram']+=int(repeated(w))
   diag[label+'_over_double_length']+=int(len(w)>2*len(ref))
  vm=metrics(ref,vosk);wm=metrics(ref,wh)
  wins['tie' if vm['word_edits']==wm['word_edits'] else 'vosk' if vm['word_edits']<wm['word_edits'] else 'whisper']+=1
  for name,m in [('vosk',vm),('whisper_recovered',wm),('whisper_initial',wm if first else metrics(ref,[]))]:
   for bucket in ['all',x['bucket']]:totals[bucket+'/'+name].update(m)
 assert len(seen)==1000
 for m in totals.values():
  m['WER_pct']=round(100*m['word_edits']/m['ref_words'],2)
  m['CER_pct']=round(100*m['char_edits']/m['ref_chars'],2)
 report=dict(diagnostics=diag,results=totals,lower_word_edits=wins,whisper_stage=layers,latin_brace_rows=curly,normalized_digest=trace.hexdigest())
 (here/'results.json').write_text(json.dumps(report,indent=2,sort_keys=True))
 print(diag,wins,layers,curly)
 for k,m in totals.items():print(k,m['clips'],m['WER_pct'],m['CER_pct'],m['exact'],m['empty'])
if __name__=='__main__':run()