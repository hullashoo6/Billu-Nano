from paired import *
import vosk,numpy as np,unicodedata
vosk.SetLogLevel(-1)
model=vosk.Model(str(home/'Billu-Nano/V5/speech/vosk-model-small-hi-0.22'))
commands='फोन लगाओ कॉल करो संदेश भेजो कैमरा खोलो अलार्म लगाओ समय बताओ रुक जाओ बंद मत नहीं रुको वापस'.split()
def phon(s):
 return unicodedata.normalize('NFD',s).replace('़','').translate(str.maketrans('शषवईऊीू','ससबइउिु'))
def bias(s):
 return sum(phon(t) in vocab for t in s.split())
vocab=set(map(phon,commands))
def endpoint(data):
 a=np.frombuffer(data,'<i2').astype(float)/32768
 frames=a[:len(a)//320*320].reshape(-1,320)
 rms=np.sqrt((frames**2).mean(1))
 active=np.flatnonzero(rms>max(.005,min(.03,2*np.percentile(rms,10))))
 return {ms:bool(len(active)>1 and np.max(np.diff(active)-1)*20>=ms) for ms in (300,600,900)}
report=collections.Counter()
for name in ['vosk','nbest','phonetic','grammar']:(work/name).mkdir(exist_ok=True)
for j,x in enumerate(sample):
 with wave.open(str(wav(x)),'rb') as f:data=f.readframes(f.getnframes())
 for ms,cut in endpoint(data).items():report[str(ms)+'ms_internal_gap']+=int(cut)
 for name in ['vosk','nbest','grammar']:
  t=time.perf_counter()
  rec=vosk.KaldiRecognizer(model,16000,*([json.dumps(list(dict.fromkeys(commands))+['[unk]'],ensure_ascii=False)] if name=='grammar' else []))
  if name=='nbest':rec.SetMaxAlternatives(3)
  seg=[];reranked=[]
  def add(s):
   obj=json.loads(s)
   alts=[z['text'] for z in obj.get('alternatives',[]) if z.get('text')] or [obj.get('text','')]
   seg.append(alts[0]);reranked.append(max(alts,key=bias))
   if len(alts)>1:report['multi_segments']+=1
  for offset in range(0,len(data),8000):
   if rec.AcceptWaveform(data[offset:offset+8000]):add(rec.Result())
  add(rec.FinalResult())
  hyp=' '.join(seg).strip().replace('[unk]','').strip()
  save(work/name,x,hyp,t)
  if name=='nbest':
   alt=' '.join(reranked).strip()
   report['reranked_clips']+=int(hyp!=alt)
   save(work/'phonetic',x,alt,t)
  if name=='grammar':report['grammar_output_nonempty']+=int(bool(hyp))
 if j%5==0:print(j,flush=True)
(here/'bias.json').write_text(json.dumps(report,indent=2));print(report)