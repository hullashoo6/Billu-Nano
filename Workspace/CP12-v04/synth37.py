from paired import *
import sherpa_onnx as so, numpy as np
base=home/'AndroidStudioProjects/HindiPhoneAssistant/app/src/main/assets/tts-hi'
out=work/'generated37'
out.mkdir(exist_ok=True)
voice=so.OfflineTtsVitsModelConfig(model=str(base/'model.onnx'),tokens=str(base/'tokens.txt'),data_dir=str(base/'espeak-ng-data'))
tts=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(vits=voice,num_threads=2)))
items=['फोन की आवाज तेज कर दो','आवाज कम कर दो','आवाज मत बढ़ाना','घंटी सुनाई नहीं दे रही','बत्ती जला दो','बत्ती बंद करो','लाइट मत जलाना','बैटरी कितनी है','अभी कितने बजे हैं','सात और पाँच कितने होते हैं','नाचो','दौड़ो','नाचना मत','मेरा मन उदास है','चुटकुला सुनाओ','क्या कर रहे हो','मुझे चाय पसंद है','मुझे क्या पसंद है','का हाल बा','रहने दो']
def pcm(s):
 w=tts.generate(s,sid=0,speed=1.0)
 return (np.clip(np.interp(np.arange(0,len(w.samples),w.sample_rate/16000),np.arange(len(w.samples)),w.samples),-1,1)*32767).astype('<i2').tobytes()
data=[]
def add(t,b,g):
 b=bytes(3200)+b+bytes(16000)
 h=hashlib.sha256(b).hexdigest()
 with wave.open(str(out/(h+'.wav')),'wb') as w:
  w.setparams((1,2,16000,0,'NONE','none'));w.writeframes(b)
 data.append(dict(transcript=t,bucket=g,pcm_sha256=h,seconds=len(b)/32000))
for t in items:add(t,pcm(t),'single')
for x,y in [('हेलो','क्या कर रहे हो'),('बिल्लू','कैसे हो')]:
 a,b=pcm(x),pcm(y)
 for ms in [0,300,600,900,1200]:add(x+' '+y,a+bytes(ms*32)+b,'pause'+str(ms))
(out/'manifest.json').write_text(json.dumps(data))
print(len(data),sha(base/'model.onnx'))
