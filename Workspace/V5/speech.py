import ctypes as C,espeakng_loader as e,json
import numpy as np
from scipy.signal import resample_poly
from pathlib import Path as P
lib=C.CDLL(str(e.get_library_path()));rate=lib.espeak_Initialize(2,0,str(e.get_data_path()).encode(),0)
assert rate>0 and lib.espeak_SetVoiceByName(b'hi')==0
frames=[]
@C.CFUNCTYPE(C.c_int,C.POINTER(C.c_short),C.c_int,C.c_void_p)
def cb(ptr,n,ev):
 if ptr and n:frames.append(C.string_at(ptr,2*n))
 return 0
lib.espeak_SetSynthCallback(cb)
with open('speech.bin','wb') as out:
 for i,(t,k) in enumerate([('माँ को फोन लगाओ','CALL_CONTACT'),('फोन की बत्ती जलाओ','FLASHLIGHT_ON'),('आवाज थोड़ी कम करो','VOLUME_DOWN'),('मेरा गाना बजाओ','PLAY_MUSIC'),('सुबह छह बजे जगा देना','SET_ALARM'),('बेटे को फोन मत करना','STOP_CANCEL'),('बच्चे सो रहे हैं','NO_ACTION'),('मेरी तस्वीर मत लेना','STOP_CANCEL'),('समय बताइए','CURRENT_TIME'),('बिल्लू नाचो','DANCE'),('कॉल बंद कर दो','END_CALL'),('आवाज तेज कर दो','VOLUME_UP')]):
  frames.clear();b=t.encode()
  assert lib.espeak_Synth(b,len(b)+1,0,1,0,1,None,None)==0
  lib.espeak_Synchronize();x=np.frombuffer(b''.join(frames),'<i2').astype(float)
  y=resample_poly(x,16000,rate).clip(-32768,32767).astype('<i2').tobytes()
  assert len(y)>10000
  out.write((t+'\t'+k+'\t'+str(len(y))+'\n').encode()+y)
print(rate,P('speech.bin').stat().st_size)
