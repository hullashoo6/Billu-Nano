from paired import *
import soundfile as sf,numpy as np,sherpa_onnx as so
for name in sys.argv[1:]:
 folder=work/name
 meta=json.loads((here/(name+'.json')).read_text())
 for f,h in meta['files'].items():assert sha(folder/f)==h
 opts=dict(model=str(next(folder.glob('*.onnx'))),tokens=str(folder/'tokens.txt'),num_threads=1,feature_dim=80)
 if name=='stream':rec=so.OnlineRecognizer.from_nemo_ctc(**opts)
 else:rec=so.OfflineRecognizer.from_nemo_ctc(**opts)
 for j,x in enumerate(sample):
  p=wav(x)
  if (folder/(p.stem+'.json')).exists():continue
  audio,sr=sf.read(p,dtype='float32')
  t=time.perf_counter();s=rec.create_stream()
  if name=='stream':
   for i in range(0,len(audio),1600):
    s.accept_waveform(sr,audio[i:i+1600])
    while rec.is_ready(s):rec.decode_stream(s)
   s.accept_waveform(sr,np.zeros(24000,dtype='float32'));s.input_finished()
   while rec.is_ready(s):rec.decode_stream(s)
   result=rec.get_result(s)
  else:
   s.accept_waveform(sr,audio);rec.decode_stream(s);result=s.result.text
  save(folder,x,result,t)
  if j%5==0:print(name,j,len(result),round(time.perf_counter()-t,2),flush=True)