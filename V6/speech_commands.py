from speech_real import *
import ctypes as C,espeakng_loader as e,random,lzma
lib=C.CDLL(str(e.get_library_path()));rate=lib.espeak_Initialize(2,0,str(e.get_data_path()).encode(),0)
assert rate>0 and lib.espeak_SetVoiceByName(b'hi')==0
frames=[]
@C.CFUNCTYPE(C.c_int,C.POINTER(C.c_short),C.c_int,C.c_void_p)
def cb(ptr,n,ev):
 if ptr and n:frames.append(C.string_at(ptr,2*n))
 return 0
lib.espeak_SetSynthCallback(cb)
def synth(t,speed):
 frames.clear();b=t.encode()
 lib.espeak_SetParameter(1,speed,0)
 assert lib.espeak_Synth(b,len(b)+1,0,1,0,1,None,None)==0
 lib.espeak_Synchronize()
 x=np.frombuffer(b''.join(frames),'<i2').astype(float)
 return np.interp(np.arange(0,len(x),rate/16000),np.arange(len(x)),x).astype('<i2').tobytes()
if __name__=='__main__':
 from model import norm
 d=json.loads(lzma.decompress(P('../V5/data.xz').read_bytes()))[0]
 train={norm(x[0]) for x in d}
 banned=set(map(norm,'माँ को फोन लगाओ|फोन की बत्ती जलाओ|आवाज थोड़ी कम करो|मेरा गाना बजाओ|सुबह छह बजे जगा देना|बेटे को फोन मत करना|बच्चे सो रहे हैं|मेरी तस्वीर मत लेना|समय बताइए|बिल्लू नाचो|कॉल बंद कर दो|आवाज तेज कर दो'.split('|')))
 rng=random.Random(675)
 keys='VOLUME_DOWN VOLUME_UP FLASHLIGHT_ON FLASHLIGHT_OFF PLAY_MUSIC SET_ALARM CALL_CONTACT CURRENT_TIME DANCE NO_ACTION STOP_CANCEL'.split()
 with open('commands.jsonl','w',encoding='utf8') as f:
  for j in range(28):
   for k in keys:
    rows=[r for r in d if r[1]==k and not r[2] and 2<=len(r[0].split())<=8 and all(ord(c)>127 or c==' ' for c in r[0]) and norm(r[0]) not in banned]
    if not rows:continue
    t=rng.choice(rows)[0];banned.add(norm(t));speed=rng.choice([135,155,175,190])
    pcm=synth(t,speed)
    print(json.dumps([k,t,speed,round(len(pcm)/32000,3),decode(pcm)],ensure_ascii=False),file=f,flush=True)
   print(j,flush=True)
