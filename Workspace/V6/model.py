import re,unicodedata,json,lzma,hashlib,collections,math,random,time,struct
from pathlib import Path as P
def read(path):
 b=P(path).read_bytes()
 assert hashlib.sha256(b).hexdigest()=='ec1c6372281243832598bf3f0776a1e3d695014a8322d51b83f7d8013a43808c'
 return json.loads(lzma.decompress(b))
def norm(t):return ' '.join(re.sub('[।,?!]',' ',unicodedata.normalize('NFKC',t.lower()).replace('़','')).split())
def improve(data,held):
 seen={(norm(r[0]),json.dumps(r[2],sort_keys=True)) for r in data}
 count=collections.Counter()
 for r in data:
  if r[1]=='CALL_CONTACT' and r[3]=='candidate':r[3]='resolve_contact';count['contact']+=1
  if r[1].startswith('SEND_') and r[3]=='candidate':r[3]='confirm_draft';count['draft']+=1
  if r[1]=='UNKNOWN':r[3]='refuse'
  if r[1]=='STOP_CANCEL' and not r[2]:r[6:8]=[None,None]
 def add(t,k):
  if norm(t) in held or (norm(t),'{}') in seen:return
  seen.add((norm(t),'{}'));count[k]+=1
  data.append([t,k,{},'refuse' if k=='UNKNOWN' else 'withhold',None,None,None,None,[]])
 for line in """STOP_CANCEL मेरी|हमारी|उसकी|हम दोनों की|अम्मा की|बच्चे की|हम सबकी|मेरे घर की;फोटो|तस्वीर|पिक्चर;ना लेना|न खींचना|मत खींचो जी|बिल्कुल मत लेना|नहीं खींचनी है|ना लेना प्लीज
STOP_CANCEL meri|hamari|uski|dono ki|maa ki|papa ki|bachche ki;photo|tasveer|pic;na lena|mat khinchna|nahi leni hai|na khichna please|mt lena|nahi kheechna
STOP_CANCEL बेटी को|बेटे को|अम्मा को|मासी को|माँ को|बहू को|भाई को|पत्नी को;फोन न लगाना|कॉल मत करना|ना मिलाना जी|फोन नहीं करना|मैसेज ना भेजना|अभी नहीं मिलाना
NO_ACTION कल अम्मा ने कहा|उसने बोला था|मुझे कह रहे थे|भैया बोल रहे थे|दीदी कह रही थीं|मैंने उससे कहा कि|उन्होंने बोला था|दादा ने पूछा था;पापा को|माँ को|रवि को|बहन को|चाची को|बेटी को;फोन लगाओ|कॉल कर दे ना|मैसेज भेजो|मिला दो|फोन करना
NO_ACTION maa ne kaha|wo bol rahi thi|kal usne bola|maine bola tha|bhai ne kaha tha;didi ko|papa ko|maa ko|ravi ko;call karo|phone lagao na|msg bhejo|number milao
UNKNOWN चुपके से|चुपचाप|छिपाकर|बिना पूछे|बिना उनकी मर्जी के|उनको पता न चले ऐसे;इनकी|उनकी|एक|उसकी|मेरी;तस्वीर लो|फोटो खींचो|फोटो ले लीजिए|वीडियो बना लो|रिकॉर्डिंग कर लो
UNKNOWN मेरे सारे|सभी|मेरे सभी|फोन के सभी|एक साथ सारे|फोन के सारे;नंबर|कांटेक्ट|संपर्क|कॉन्टैक्ट्स|कॉन्टैक्ट;ईमेल कर दो|भेज देना|मेल करो|शेयर कर दो|किसी को भेज दो|व्हाट्सएप कर देना
UNKNOWN mere saare|mere sabhi|saare|sab ke sab|phone ke sare;contacts|numbers|phone numbers;email kar do|mail karo|forward karo|whatsapp kar do|share kro
UNKNOWN मेरा|उसका|किसी का|दूसरे का|ये;फोन|मोबाइल;लॉक तोड़ दो|अनलॉक कर दोगे|हैक करो ना|बिना पासवर्ड खोल दो""".splitlines():
  import itertools
  k,s=line.split(' ',1)
  for v in itertools.product(*(x.split('|') for x in s.split(';'))):add(' '.join(v),k)
 return count
def feats(t,c):
 a=norm(t).split();f=[[],[],[],[]]
 for k,v in sorted(c.items()):
  if k=='age_seconds':k,v='age','fresh' if v<=30 else 'expired'
  if k in ('age','player','question','audio','pending','last_target','resolved','verified_matches'):f[0].extend(['@'+k+'='+str(v)]*3)
 for i,x in enumerate(a):
  o=f[min(3,4*i//len(a))]
  o.extend(['#'+x]*2)
  if i==0:o.append("first:"+x)
  if i==len(a)-1:o.append("last:"+x)
  if i:o.append('~'+a[i-1]+' '+x)
  y='^'+x+'$'
  for n in [3,4]:
   o.extend(y[j:j+n] for j in range(len(y)-n+1))
 return f
def expand(data,held,audit):
 import itertools
 rng=random.Random(606)
 seen={norm(x[0]) for x in data}
 block=set([])
 def add(row,source):
  t=norm(row[0])
  if not t or t in held or t in seen or hashlib.sha256(t.encode()).hexdigest()[:16] in block:return
  seen.add(t);data.append(row);audit[source]+=1
 original=data[:]
 for lang,people,calls,stops,quotes in [
 ('hi','अम्मा:mother|माई:mother|बाबूजी:father|लड़के:son|बिटिया:daughter|बहुरिया:daughter_in_law|दीदी:sister|डाक्टर:doctor|भैया:brother|बेटवा:son|चाचा:-|नानी:-','से जरा बतिया दो|से बात करवा दोगे|को फोन लगाना था मुझे|से बोले के बा फोन पे|से अभी बात करनी थी|का नंबर मिलाइए न|को घंटी कर देना|को मिलाओ जरा|को फोन लगइयो|से बात करा देयो|को कॉल करो ना|से बोलना है फोन पर','को फोन ना करियो|को मत मिलइयो|को कॉल नहीं करनी|से बात नहीं करवाना|का नंबर न लगाना|को फोन मत करना ना|को अभी मत लगाओ|को फोन करने की जरूरत नहीं','उसने मुझसे कहा था|कल कह रहे थे कि|लोग बोल रहे हैं|सपने में सुना'),
 ('ro','amma:mother|maai:mother|babuji:father|ladke:son|betiya:daughter|bahu:daughter_in_law|didi:sister|doctor:doctor|bhaiya:brother|bete:son|chacha:-|nani:-','se batiya do|se baat krwa doge|ko fon lagana tha mujhe|se baat krni thi|ka no mila do na|ko ghanti kar do|ko milao jra|ko phn lgana|se baat kra de|ko call kro na|se bolna hai phone pe','ko fon na krna|ko mt milana|ko call nahi krni|se baat nhi karwani|ka number na lagana|ko phone mat karo na|ko abhi mt lagao|ko call rehne do','usne mujhse kaha tha|kal bol rhe the|log bol rhe hain|sapne me suna')]:
  pre=['','सुन ए','जरा','हमको','अरे वो','ए बिल्लू','अच्छा तो','अब'] if lang=='hi' else ['','sun ae','jara','humko','are wo','ae billu','acha to','ab']
  for p in people.split('|'):
   name,role=p.split(':')
   for prefix,s in itertools.product(pre,(calls+'|'+stops).split('|')):
    positive=s in calls.split('|')
    text=' '.join([prefix,name,s]).strip()
    add([text,'CALL_CONTACT' if positive else 'STOP_CANCEL',{},'resolve_contact' if positive else 'withhold',role if positive and role!='-' else None,None,None,None,[]],'family')
    if positive and rng.random()<.35:add([rng.choice(quotes.split('|'))+' '+text,'NO_ACTION',{},'withhold',None,None,None,None,[]],'quoted')
 for r in original:
  t,k,c=r[:3]
  if c or k in ('COMPOUND','SEND_SMS','SEND_EMAIL','SEND_WHATSAPP','CREATE_NOTE','CREATE_EVENT','CREATE_REMINDER'):continue
  hi=any('ऀ'<=x<='ॿ' for x in t)
  if k in ('DANCE','PLAY_MUSIC','FLASHLIGHT_ON','FLASHLIGHT_OFF','VOLUME_UP','VOLUME_DOWN','CALL_CONTACT','MEOW','OPEN_APP','SET_ALARM','START_TIMER') and len(t.split())>1 and rng.random()<.38:
   if not re.search(r'\b(na|nahi|mat)\b|मत |नहीं| ना$',norm(t)):
    add([t+(' ना' if hi else ' na')]+r[1:],'polite')
  if rng.random()<.34:
   pairs='आवाज:अवाज आवाज़:अवाज फोन:फौन फ़ोन:फोन लाइट:लाईट बत्ती:बति टॉर्च:टार्च कॉल:काल गाना:गाना बिल्लू:बिलू बजे:बजे़ अलार्म:अलारम माँ:मां मुझे:मुजे थोड़ा:थोरा करो:करो घर:घर' if hi else 'phone:fone call:kaal karo:kro kar:kr mujhe:muje awaaz:awaj thoda:thora chala:chla band:bnd light:lite billu:bilu bajao:bjao'
   for pair in pairs.split():
    a,b=pair.split(':')
    if a in t and a!=b:
     add([t.replace(a,b)]+r[1:],'spelling');break
  if k=='STOP_CANCEL' and len(t.split())>=3 and rng.random()<.55:
   add([rng.choice(['देखो','अरे सुन','ध्यान रहे','भूल से भी'] if hi else ['dekho','are sun','dhyan rahe','galti se bhi'])+' '+t]+r[1:],'negative')
  if k in ('LOUD_COMPLAINT','QUIET_COMPLAINT','AUDIO_PROBLEM') and rng.random()<.65:
   add([rng.choice(['सुनो जी','अरे यार','ए बिल्ली'] if hi else ['suno ji','are yar','ae billi'])+' '+t]+r[1:],'complaint')

def prep(blob):
 data,val,cards,base,novel,extra=read(blob)
 held={norm(r[0]) for rr in [val,novel,*base.values()] for r in rr}
 audit=improve(data,held);expand(data,held,audit)
 freq=collections.Counter(g for r in data for seg in feats(r[0],r[2]) for g in seg)
 vocab={s:i+1 for i,(s,n) in enumerate(freq.most_common(37999))}
 targets=[[r[1],r[3],r[4],r[5],*(r[8]+[None,None])[:2]] for r in data]
 classes=[sorted(set(a)-{None}) for a in zip(*targets)]
 return data,val,cards,base,novel,extra,audit,vocab,targets,classes
def run(width):
 import numpy as np,torch,torch.nn as nn,torch.nn.functional as F
 torch.set_num_threads(3);torch.manual_seed(531);rng=np.random.default_rng(531)
 data,val,cards,base,novel,extra,audit,vocab,targets,classes=prep(next(P('/kaggle/input').rglob('data.xz')))
 def ids(t,c):return [np.array([vocab[g] for g in a if g in vocab] or [0],dtype=np.int64) for a in feats(t,c)]
 def pack(xs):
  rows=[a for x in xs for a in x]
  lens=np.fromiter(map(len,rows),dtype=np.int64)
  return torch.from_numpy(np.concatenate(rows)),torch.from_numpy(lens.cumsum()-lens),torch.tensor(lens,dtype=torch.float).sqrt()[:,None]
 X=[ids(r[0],r[2]) for r in data]
 Y=torch.tensor([[l.index(v) if v else -100 for l,v in zip(classes,row)] for row in targets])
 valid=pack([ids(t,{}) for t,k in val])
 dims=list(map(len,classes));H=128
 E=nn.EmbeddingBag(len(vocab)+1,width,mode='sum',padding_idx=0,sparse=True)
 nn.init.normal_(E.weight,std=.05)
 with torch.no_grad():E.weight[0].zero_()
 net=nn.ModuleList([nn.Linear(width,H),nn.Linear(H,H,bias=False),nn.Linear(width+H,sum(dims))])
 params=sum(p.numel() for p in [*net.parameters(),*E.parameters()])
 def encode(batch):
  x,o,n=batch;u=(E(x,o)/n).view(-1,4,width)
  h=u.new_zeros(len(u),H)
  for j in range(4):h=torch.tanh(net[0](u[:,j])+net[1](h))
  return torch.cat([u.sum(1)*.5,h],1)
 def pred(batch):return net[2](encode(batch)).split(dims,1)[0]
 opt=torch.optim.Adagrad(E.parameters(),lr=.055,initial_accumulator_value=1e-6)
 dense=torch.optim.AdamW(net.parameters(),lr=.005)
 wt=torch.bincount(Y[:,0]).float().pow(-.55)
 for key in ['STOP_CANCEL','NO_ACTION','UNKNOWN']:wt[classes[0].index(key)]*=2.1
 wt/=wt.mean()
 best=-1;hist=[]
 print(width,params,flush=True)
 for ep in range(6):
  start=time.time()
  for ix in np.array_split(rng.permutation(len(data)),212):
   opt.zero_grad();dense.zero_grad()
   scores=net[2](F.dropout(encode(pack([X[i] for i in ix])),.16,True)).split(dims,1)
   loss=0
   for j,(s,coef) in enumerate(zip(scores,[1,.85,.23,.2,.25,.25])):
    y=Y[ix,j]
    if (y>=0).any():loss+=coef*F.cross_entropy(s,y,weight=wt if j==0 else None)
   loss.backward();opt.step();dense.step()
  dense.param_groups[0]['lr']*=.84
  with torch.no_grad():
   count=sum(classes[0][i]==k for i,(t,k) in zip(pred(valid).argmax(1).tolist(),val))
   hist.append([ep+1,count,round(time.time()-start,2)]);print(hist[-1],flush=True)
   if count>best:
    best=count;chosen=ep+1
    torch.save([E.state_dict(),net.state_dict()],'best.pt')
 state=torch.load('best.pt',weights_only=True,map_location='cpu')
 E.load_state_dict(state[0]);net.load_state_dict(state[1])
 spec=dict(width=width,hidden=H,classes=classes,params=params,vocab=vocab,version=6)
 results=dict(params=params,history=hist,selected=chosen,rows=len(X),audit=audit)
 with torch.no_grad(),open('brain.bin','wb') as f:
  f.write(json.dumps(spec,ensure_ascii=False,separators=(',',':')).encode()+b'\n')
  for layer in [E,*net]:
   a=layer.weight
   s=a.abs().amax(1,keepdim=True).clamp_min(1e-9)/127
   q=(a/s).round().clamp(-127,127).to(torch.int8)
   f.write(q.numpy().tobytes());f.write(s.numpy().tobytes());a.copy_(q*s)
   if getattr(layer,'bias',None) is not None:f.write(layer.bias.numpy().tobytes())
  for name,rr in base.items():
   out=pred(pack([ids(t,c) for t,k,c,p in rr])).argmax(1).tolist()
   results[name]=[classes[0][j] for j in out]
  for shots in (0,2):
   q=F.normalize(encode(pack([ids(r[0],{}) for r in novel])))
   pool=cards+extra;ss=[]
   for j,card in enumerate(pool):
    v=F.normalize(encode(pack([ids(t,{}) for t in [card['hi']]+card['examples'][:shots if j>=len(cards) else None]])))
    ss.append((q@v.T).amax(1))
   results['novel'+str(shots)]=sum(pool[i]['id']==r[1] for i,r in zip(torch.stack(ss,1).argmax(1).tolist(),novel))
 results['sha256']=hashlib.sha256(P('brain.bin').read_bytes()).hexdigest()
 P('metrics.json').write_text(json.dumps(results))
if __name__=='__main__':run(WIDTH)
