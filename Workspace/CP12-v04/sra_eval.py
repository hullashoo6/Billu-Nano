from paired import *
import zipfile,numpy as np,soundfile as sf,onnxruntime as ort,sentencepiece as spm
folder=work/'sra'
for _ in range(600):
 if (folder/'encoder.onnx').exists() and 'encoder.onnx' in (here/'sra.json').read_text():break
 time.sleep(2)
for label in ['sra','front']:
 for name,h in json.loads((here/(label+'.json')).read_text())['files'].items():assert sha(work/label/name)==h
with zipfile.ZipFile(work/'front/preproc.pt') as z:
 window=np.pad(np.frombuffer(z.read('preproc/data/0'),dtype='<f4'),(56,56))
 fb=np.frombuffer(z.read('preproc/data/1'),dtype='<f4').reshape(128,257)
def feats(a):
 a=np.concatenate([a[:1],a[1:]-0.97*a[:-1]])
 frames=np.lib.stride_tricks.sliding_window_view(np.pad(a,256),512)[::160]
 power=abs(np.fft.rfft(frames*window))**2
 n=len(a)//160
 x=np.log(fb@power.T+2**-24)
 x=(x-x[:,:n].mean(1,keepdims=True))/(x[:,:n].std(1,ddof=1,keepdims=True)+1e-5)
 x[:,n:]=0
 return x[None].astype('float32'),n
opt=ort.SessionOptions();opt.intra_op_num_threads=1;opt.inter_op_num_threads=1
def session(name):
 s=ort.InferenceSession(str(folder/name),sess_options=opt,providers=['CPUExecutionProvider'])
 print([(i.name,i.shape,i.type) for i in s.get_inputs()],[(i.name,i.shape) for i in s.get_outputs()],flush=True)
 return s
enc=session('encoder.onnx');dec=session('decoder_joint.onnx')
tok=spm.SentencePieceProcessor(model_file=str(folder/'tokenizer.model'))
def run(sess,args):
 return sess.run(None,{i.name:np.asarray(x,dtype={'tensor(float)':'float32','tensor(int64)':'int64','tensor(int32)':'int32'}[i.type]) for i,x in zip(sess.get_inputs(),args,strict=True)})
def decode(a):
 x,n=feats(a);e,length=run(enc,[x,[n]])[:2]
 h=np.zeros((1,1,640),'f');c=h.copy();prev=5000;ts=0;stuck=0;tokens=[]
 while ts<int(length[0]):
  y,_,nh,nc=run(dec,[e[:,:,ts:ts+1],[[prev]],[1],h,c])
  flat=y.reshape(-1);assert flat.size==5006
  sym=int(flat[:5001].argmax());jump=int(flat[5001:].argmax())
  if sym!=5000:
   tokens.append(sym);prev=sym;h,c=nh,nc
  else:jump=max(1,jump)
  stuck+=1
  if jump or stuck>=10:ts+=max(jump,1);stuck=0
 return tok.decode(tokens)
for j,x in enumerate(sample):
 p=wav(x);a,sr=sf.read(p,dtype='float32')
 t=time.perf_counter();hyp=decode(a)
 save(folder,x,hyp,t)
 if j%5==0:print(j,len(hyp),round(time.perf_counter()-t,2),flush=True)