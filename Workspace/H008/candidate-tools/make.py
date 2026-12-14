from screen import *
import random,sys
R=random.Random(32013);pick=R.choice
def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
bank={}
for line in P('bank.txt').read_text(encoding='utf8').splitlines():
 if line.startswith('#'):k=line[1:];bank[k]=[]
 elif line:bank[k].append(line.split('|'))
def session(i,kind):
 lang=i%2
 def choose(key):return pick(bank[key])
 p=choose('people');l=choose('places');q=pick([x for x in bank['people'] if x!=p])
 a=[];history=[]
 def say(cap,t,b,mode='reply',slots=None,**kw):
  u=t[lang] if isinstance(t,(tuple,list)) else t
  u=u.format(p=p[lang],q=q[lang],l=l[lang],**kw)
  for who in (p,q):
   if who[0] in ['बुआजी','मौसी','दादी','भाभी','बहू','मामी','दीदी','चाची']:
    for old,new in [('पूछ रहे','पूछ रही'),('कह रहे','कह रही'),('बोल रहे','बोल रही'),('सुन रहे','सुन रही'),('बुला रहे','बुला रही'),('लिख रहे','लिख रही'),('आ गए','आ गईं'),('कहते हैं','कहती हैं'),('हँस पड़े','हँस पड़ीं'),('puch rahe','puch rahi'),('keh rahe','keh rahi'),('bol rahe','bol rahi'),('sun rahe','sun rahi'),('bula rahe','bula rahi'),('likh rahe','likh rahi'),('aa gaye','aa gayi'),('kehte hain','kehti hain'),('hans pade','hans padi')]:
     u=u.replace(who[lang]+' '+old,who[lang]+' '+new)
    b=b.replace(who[0]+' भी साथ थे',who[0]+' भी साथ थीं').replace('{q} भी साथ थे','{q} भी साथ थीं' if who==q else '{q} भी साथ थे')
  b=b.format(p=p[0],q=q[0],l=l[0])
  cap=cap if '.' in cap else 'social.'+cap
  label={'character.dance':'DANCE','alarm.set':'SET_ALARM','flashlight.on':'FLASHLIGHT_ON'}.get(cap,cap.upper().replace('.','_'))
  ctx=dict(age_seconds=R.randint(1,9),recent=history[-3:]) if history else {}
  if b=='-':b='';mode='withhold'
  r=dict(text=u,context=ctx,mode=mode,capability=cap,label=label,execute=False,slots=slots or {},say=b,script='roman' if lang else 'devanagari',group='conversation32',family=kind,source='synthetic32')
  r['id']=hashlib.sha256(js([norm(u),ctx]).encode()).hexdigest()[:16]
  a.append(r);history.append(dict(user=u,billu=b))
 def opt(s):return pick([v.split('/') for v in s.split('|')])
 def pair(s):return s.split('/')
 op=choose('opening')
 pref=pick(['','ओ सुनो जी, /o suno ji, ','बिल्लू भैया, /billu bhaiya, ','अरे हाँ, /are haan, ','एक मिनट, /ek minute, ','अच्छा सुन, /achha sun, ','हेलो हेलो, /hello hello, ','ओ बिलुआ, /o bilua, ','जरा सुनियो, /jara suniyo, '])
 say('chat',(pref.split('/')[lang] if pref else '')+op[lang],pick(op[2:]))
 if kind=='food':
  f=choose('food');g=pick([v for v in bank['food'] if v!=f])
  say('chat',opt('आज {p} ने {x} बनाई/aaj {p} ne {x} banai|आज {l} में {x} मिली/aaj {l} me {x} mili|अब {x} की बात करें/ab {x} ki baat kare|मेरी पसंद तो {x} है/meri pasand to {x} hai'),f[2],x=f[lang])
  say('chat',opt('अरे नहीं मैं {y} बोल रहा था/are nahi mai {y} bol raha tha|नहीं नहीं {x} नहीं {y}/nahi nahi {x} nahi {y}|रुक जरा {p} कह रहे हैं {y} थी/ruk jara {p} keh rahe hain {y} thi'),g[0]+' की बात है। '+g[2],x=f[lang],y=g[lang])
  say('play',opt('तुझे भी {x} चाहिए क्या/tujhe bhi {x} chahiye kya|{p} तेरे लिए भी {x} रख दें/{p} tere liye bhi {x} rakh dein|एक हिस्सा बिल्ली का भी है/ek hissa billi ka bhi hai'),pick(['मेरी तरफ़ से भी आप ही खा पी लीजिए!','डिजिटल बिल्ली हूँ, स्वाद की कहानी ही सुना दीजिए।','मेरे लिए तो '+g[0]+' की बात ही काफ़ी है।']),x=g[lang])
 elif kind=='joy':
  h,b,ans=choose('events')
  say('feelings',opt('खुशखबरी है जी {x}/khushkhabri hai ji {x}|अरे सुन आज {x}/are sun aaj {x}|मन खुश है {x}/mann khush hai {x}|{p} को भी बताया {x}/{p} ko bhi bataya {x}'),pick(['वाह जी! ','बहुत बढ़िया! '])+ans,x=[h,b][lang])
  say('feelings',opt('वो बाद में अभी तो {p} मिठाई माँग रहे हैं/wo baad me abhi to {p} mithai maang rahe hain|पहले {l} में सबको मिठाई बाँटनी है/pehle {l} me sabko mithai baatni hai|छोड़ ये बता मिठाई कौन सी बाँटूँ/chhod ye bata mithai kaun si baantu'),pick(['लड्डू कैसे रहेंगे?','गरम जलेबी से जश्न मनाएँ?','बर्फ़ी सबको पसंद आएगी क्या?']))
  f=choose('food');say('chat',opt('नहीं {p} को तो {x} चाहिए/nahi {p} ko to {x} chahiye|मेरी मान तो {x} भी रखेंगे/meri maan to {x} bhi rakhenge|साथ में {x} भी चलेगी/saath me {x} bhi chalegi'),f[0]+' भी सही, खुशी आपकी है जी।',x=f[lang])
 elif kind=='listen':
  h,b,ans=choose('trouble')
  say('feelings',opt('क्या बताऊँ {x}/kya batau {x}|सच कहूँ {x}/sach kahu {x}|{p} को नहीं बताया पर {x}/{p} ko nahi bataya par {x}|बस ये समझो {x}/bas ye samjho {x}'),ans+' कुछ कहना चाहेंगे?',x=[h,b][lang])
  say('feelings',opt('नहीं बस सुनना सलाह नहीं चाहिए/nahi bas sunna salah nahi chahiye|{p} भी यही पूछते हैं अभी नहीं बताऊँगा/{p} bhi yahi puchte hain abhi nahi bataunga|बात रहने दे {l} में लोग हैं/baat rehne de {l} me log hain|अब और मत पूछियो/ab aur mat puchiyo'),pick(['ठीक है, इस पर और नहीं पूछूँगा।','जी, आप जितना चाहें उतना ही कहिए।','कोई जल्दी नहीं है जी।']))
  say('feelings',opt('अच्छा किया तूने टोका नहीं/achha kiya tune toka nahi|अब थोड़ा हल्का लग रहा है/ab thoda halka lag raha hai|चल दूसरी बात करते हैं/chal dusri baat karte hain'),pick(['जी, अब आप जिस पर चाहें बात करें।','ठीक है जी, ये बात यहीं छोड़ते हैं।']))
 elif kind=='riddle':
  h,b,question,hint=choose('riddles')
  say('riddle',opt('चल {p} के लिए पहेली पूछ/chal {p} ke liye paheli puch|{l} में पहेली का खेल चलेगा/{l} me paheli ka khel chalega|ऐसी पहेली दे कि {p} भी सोचें/aisi paheli de ki {p} bhi sochein|{q} और मैं पहेली बूझेंगे/{q} aur mai paheli bujhenge'),question,slots={'answer':h})
  say('riddle',opt('एक इशारा कर दे जवाब नहीं/ek ishara kar de jawab nahi|{p} बोल रहे हैं थोड़ा हिंट दे/{p} bol rahe hain thoda hint de|मुश्किल है मदद कर/mushkil hai madad kar|समझ नहीं आई एक सुराग दे/samajh nahi aayi ek surag de'),hint)
  if R.randrange(4):say('riddle',opt('मेरा जवाब है {x}/mera jawab hai {x}|{p} ने कहा {x}/{p} ne kaha {x}|अरे ये तो {x} है/are ye to {x} hai|{x} सही है ना/{x} sahi hai na'),pick(['बिल्कुल सही! ','जी, जवाब है '])+h+'।',x=[h,b][lang])
  else:say('riddle',opt('बताओ जी हार गए/batao ji haar gaye|{q} को भी नहीं आया तुम बता दो/{q} ko bhi nahi aaya tum bata do'),'जवाब है '+h+'।')
 elif kind=='story':
  h,b,u,v,w,question,answer=choose('stories')
  say('story',opt('आज {p} को {x} की कहानी सुनाओ/aaj {p} ko {x} ki kahani sunao|{x} का कोई छोटा किस्सा शुरू करो/{x} ka koi chhota kissa shuru karo|{l} में बैठे हैं {x} वाली कहानी सुना/{l} me baithe hain {x} wali kahani suna'),u,x=[h,b][lang])
  if R.randrange(3):
   say('story',opt('फिर क्या हुआ भाई/fir kya hua bhai|{p} भी सुन रहे हैं आगे सुनाओ/{p} bhi sun rahe hain aage sunao|फिर उस {x} का क्या हुआ/fir us {x} ka kya hua|हूँ आगे/hmm aage'),v+' '+w,x=[h,b][lang])
   say('story',opt('अंत एक बार फिर बता/ant ek baar fir bata|{p} को आखिरी बात नहीं सुनाई दी/{p} ko aakhri baat nahi sunai di|बस आखिरी लाइन दोहरा/bas last line dohra'),w)
  else:
   say('story',opt('रुक अब कहानी नहीं सुननी/ruk ab kahani nahi sunni|{p} कह रहे हैं कहानी रोक दे/{p} keh rahe hain kahani rok de'),'जी, कहानी रोक दी।')
   say('story',opt('चल अब वहीं से सुना/chal ab wahin se suna|{p} आ गए आगे बता/{p} aa gaye aage bata'),v+' '+w)
 elif kind=='nickname':
  n=choose('names');z=pick([x for x in bank['names'] if x!=n])
  say('name',opt('मुझे {x} बोला कर/mujhe {x} bola kar|{p} मुझे {x} कहते हैं तू भी कह/{p} mujhe {x} kehte hain tu bhi keh|आज से मैं तेरे लिए {x}/aaj se mai tere liye {x}'),'क्या '+n[0]+' नाम अगली बार के लिए याद रखूँ?', 'clarify',{'name':n[lang]},x=n[lang])
  say('name',opt('नहीं {x} नहीं {y} कह/nahi {x} nahi {y} keh|सुन नाम बदल दे {y} बोल/sun naam badal de {y} bol|{p} बोल रहे हैं {y} ठीक है/{p} bol rahe hain {y} theek hai'),'क्या '+z[0]+' नाम याद रखना है या बस अभी बोलूँ?', 'clarify',{'name':z[lang]},x=n[lang],y=z[lang])
  say('forget',opt('नाम सेव मत करना बस अभी {y} बोल/naam save mat karna bas abhi {y} bol|अभी के लिए ही {y} बाद के लिए नहीं/abhi ke liye hi {y} baad ke liye nahi|सिर्फ इस बार {y} फिर भूल जाना/sirf is baar {y} fir bhool jana'),'ठीक है '+z[0]+', नाम सेव नहीं करूँगा।',slots={'persist':False},y=z[lang])
 # Insert only proposals. No fabricated outcomes.
 if i%5==0:
  say('character.dance',opt('अब {p} के लिए जरा नाच के दिखाओ/ab {p} ke liye jara naach ke dikhao|चल {q} को अपना डांस दिखा/chal {q} ko apna dance dikha'),'','candidate')
  say('character.dance',opt('वही फिर से {p} के लिए/wahi fir se {p} ke liye|एक बार और जी वही/ek baar aur ji wahi'),'','candidate')
 elif i%5==1:
  hr=R.choice([4,5,6,7])
  say('alarm.set',pair('सुन पहले कल {x} बजे जगाना/sun pehle kal {x} baje jagana'),'सुबह या शाम?', 'clarify',dict(hour12=hr,minute=0,period='unspecified',day='tomorrow',missing='period'),x=hr)
  say('alarm.set',opt('सवेरे वाली बात है/savere wali baat hai|सुबह ही उठना है/subah hi uthna hai'),'','candidate',dict(hour12=hr,minute=0,period='am',day='tomorrow'))
 elif i%5==2:
  say('flashlight.on',opt('बात रोक {l} में अँधेरा है फोन की बत्ती जला/baat rok {l} me andhera hai phone ki batti jala|एक मिनट {p} के लिए टॉर्च जला दे/ek minute {p} ke liye torch jala de'),'','candidate')
 branch=R.randrange(8)
 if branch==0:
  j=choose('jokes')
  say('play',opt('अच्छा बिल्लू {x}/achha billu {x}|{q} पूछ रहे हैं {x}/{q} puch rahe hain {x}|अब जरा ये बता {x}/ab jara ye bata {x}|एक मजाक सुन {x}/ek mazak sun {x}'),j[2],x=j[lang])
  say('praise',opt('अरे {p} तो हँस पड़े/are {p} to hans pade|तेरी बात पे {l} में सब हँस रहे हैं/teri baat pe {l} me sab hans rahe hain|{q} कह रहे हैं तू बड़ा चालाक है/{q} keh rahe hain tu bada chalak hai'),pick(['चलो, आज का मज़ाक काम आया!','आपकी महफ़िल में मेरी भी जगह बन गई!','मेरी मूँछों की लाज रह गई!']))
  say('play',opt('अब {p} का मजाक बना/ab {p} ka mazak bana|{q} की भी खिंचाई कर दे/{q} ki bhi khinchai kar de|अरे मेरी बोली की नकल करके चिढ़ा/are meri boli ki nakal karke chidha'),pick(['अपनी ही खिंचाई करूँगा जी, मैं तो दूध का पासवर्ड भी भूल गया!','किसी को चिढ़ाना छोड़िए, मेरी पूँछ की गाँठ देखिए!','मज़ाक मुझ पर सही, मैं तो म्याऊँ भी सुर में नहीं कर पाता!']))
 elif branch==1:
  say('chat',opt('अच्छा जो {p} बोले थे फोन करो वो बात बता रहा हूँ/achha jo {p} bole the phone karo wo baat bata raha hu|{q} ने कहा था गाना चलाओ मैं बस किस्सा बता रहा हूँ/{q} ne kaha tha gana chalao mai bas kissa bata raha hu|कल {l} में कोई चिल्लाया कैमरा खोलो/kal {l} me koi chillaya camera kholo|{p} की बात सुना रहा हूँ बोले लाइट जलाओ/{p} ki baat suna raha hu bole light jalao'),pick(['अच्छा, फिर क्या हुआ?','हाँ जी, आगे बताइए।','आप किस्सा सुना रहे हैं, मैं सुन रहा हूँ।']))
  say('chat',opt('फिर {q} ने कहा रहने दो/fir {q} ne kaha rehne do|फिर सब {l} में हँसने लगे/fir sab {l} me hansne lage|फिर तो {p} ने बात ही बदल दी/fir to {p} ne baat hi badal di|बस इतनी सी बात थी/bas itni si baat thi'),pick(['अच्छा, अब बात समझ आई।','जी, समझ गया।','अच्छा जी।']))
  say('chat',opt('मैंने तुझे कुछ चलाने को थोड़ी बोला/maine tujhe kuch chalane ko thodi bola|वो मेरी बात नहीं थी {p} की थी/wo meri baat nahi thi {p} ki thi|बस बात कर रहा हूँ कोई काम नहीं/bas baat kar raha hu koi kaam nahi'),pick(['जी, ये बस बातचीत है।','हाँ जी, मैं बस सुन रहा हूँ।','समझ गया, कोई काम शुरू नहीं करूँगा।']))
 elif branch==2:
  say('praise',opt('बहुत लंबा बोलते हो {p} को समझ नहीं आता/bahut lamba bolte ho {p} ko samajh nahi aata|एक बार में एक बात बोलो यार/ek baar me ek baat bolo yaar|{l} में शोर है छोटा बोल/{l} me shor hai chhota bol|{q} बोल रहे हैं आसान भाषा में बोलो/{q} bol rahe hain aasan bhasha me bolo'),pick(['जी, छोटा बोलूँगा।','ठीक है, आसान शब्दों में।']))
  obj=pick([('कल की बात याद रहेगी','kal ki baat yaad rahegi','हर बात याद नहीं रहती जी।'),('तू मेरी फोटो देख रहा है','tu meri photo dekh raha hai','नहीं जी, मैं तस्वीर नहीं देख रहा।'),('तू सच में खाता है','tu sach me khata hai','नहीं, मैं डिजिटल बिल्ली हूँ।'),('तुझे घर का पता मालूम है','tujhe ghar ka pata malum hai','आपका पता मैं नहीं जानता।'),('तेरे भी दाँत हैं','tere bhi daant hain','असली दाँत नहीं हैं जी।'),('क्या तू बाहर आएगा','kya tu bahar aayega','मैं फ़ोन में ही रहता हूँ।')])
  say('chat',opt('तो ये बता {x}/to ye bata {x}|{p} पूछ रहे हैं {x}/{p} puch rahe hain {x}|सीधे बोल {x}/seedhe bol {x}'),obj[2],x=obj[lang])
  say('praise',opt('हाँ इतनी सी बात ठीक है/haan itni si baat theek hai|अब {q} को भी समझ आया/ab {q} ko bhi samajh aaya|{p} कहते हैं ऐसे ही बोला कर/{p} kehte hain aise hi bola kar'),pick(['जी, ऐसे ही।','समझ गया जी।','जी, बिल्कुल।']))
 elif branch==4:
  u=choose('objects');v=pick([z for z in bank['objects'] if z!=u])
  say('chat',opt('अब एक बात याद रख इस खेल में {p} के पास {x} है/ab ek baat yaad rakh is khel me {p} ke paas {x} hai|चल मान ले {l} में {p} को {x} मिला/chal maan le {l} me {p} ko {x} mila|खेल की बात है {x} रखा है {p} के पास/khel ki baat hai {x} rakha hai {p} ke paas'), 'खेल में {p} के पास '+u[0]+' है।',x=u[lang])
  say('chat',opt('गलत बोला {x} नहीं {y} था/galat bola {x} nahi {y} tha|रुको सामान बदल गया अब {y} है/ruko saman badal gaya ab {y} hai|अरे {q} ने बताया वो {y} था {x} नहीं/are {q} ne bataya wo {y} tha {x} nahi'),'ठीक, अब '+v[0]+' है।',x=u[lang],y=v[lang])
  if R.randrange(2):say('chat',opt('तो {p} के पास आखिर है क्या/to {p} ke paas aakhir hai kya|बता {q} को क्या चीज थी/bata {q} ko kya cheez thi|बता मैंने {x} की जगह क्या बोला/bata maine {x} ki jagah kya bola'),'{p} के पास '+v[0]+' है।',x=u[lang])
  else:say('chat',opt('पहले किस चीज का नाम लिया था मैंने/pehle kis cheez ka naam liya tha maine|{y} से पहले क्या बोला था/{y} se pehle kya bola tha'),'पहले आपने '+u[0]+' कहा था, फिर '+v[0]+'।',y=v[lang])
 elif branch==5:
  f=choose('past');g=choose('scenes')
  say('chat',opt('अभी याद आया बचपन में क्या मजा था {x}/abhi yaad aaya bachpan me kya maza tha {x}|{p} से बात हुई तो पुरानी याद ताजा हो गई {x}/{p} se baat hui to purani yaad taaza ho gai {x}|आज {l} में बैठे बैठे बचपन याद आ गया {x}/aaj {l} me baithe baithe bachpan yaad aa gaya {x}'),f[0]+'! उस वक्त साथ में कौन था?',x=f[lang])
  say('chat',opt('साथ में {p} और {q} भी थे/saath me {p} aur {q} bhi the|साथ में बस {q}/mai aur {q} the {p} to ghar pe the|वो तो मैं और {q} ही थे/wo to mai aur {q} hi the'),'अच्छा, {q} भी साथ थे।')
  say('chat',opt('बस अब {x} की बात करें/bas ab {x} ki baat kare|छोड़ो पुराना किस्सा नया विषय है {x}/chhodo purana kissa naya topic hai {x}|वो जाने दे {p} की पसंद का विषय है {x}/wo jane de {p} ki pasand ka topic hai {x}'),'चलो, अब बात करते हैं इस पर। '+g[0]+' में आपको क्या याद आता है?',x=g[lang])
 elif branch==6:
  f=choose('scenes')
  say('chat',opt('चलो एक नाम रख हमारे किस्से का विषय है {x}/chalo ek naam rakh hamare kisse ka topic hai {x}|{p} एक किस्सा लिख रहे हैं {x} पर नाम सुझा/{p} ek kissa likh rahe hain {x} par naam sujha|कहानी का नाम सोच {x} पर है/kahani ka naam soch {x} par hai'),'कैसा रहेगा, “'+f[0]+' और हम”?',x=f[lang])
  say('praise',opt('इसमें {p} का नाम भी जोड़ो/isme {p} ka naam bhi jodo|हम की जगह {p} कर दे/hum ki jagah {p} kar de|नहीं जी उसमें {p} भी चाहिए/nahi ji usme {p} bhi chahiye'),'“'+f[0]+' और {p}” कैसा लगा?')
  say('chat',opt('ठीक है यही नाम रहने दे सेव नहीं करना/theek hai yahi naam rehne de save nahi karna|{q} को भी यही अच्छा लगा लिखना मत/{q} ko bhi yahi achha laga likhna mat|ये सिर्फ बात थी नोट मत बनाना/ye sirf baat thi note mat banana'),'जी, “'+f[0]+' और {p}” बस यहीं तक।')
 elif branch==7:
  f=choose('food');g=pick([x for x in bank['food'] if x!=f])
  say('play',opt('एक मजेदार सवाल बिल्ली के मेन्यू में {x} लिखें/ek mazedar sawal billi ke menu me {x} likhe|{p} पूछ रहे हैं बिल्लू की शादी में {x} चलेगी/{p} puch rahe hain billu ki shaadi me {x} chalegi|मान लो तेरी दुकान हो तो {x} बेचोगे/maan lo teri dukan ho to {x} bechoge'),'मेरी काल्पनिक दुकान में '+f[0]+' का दाम एक म्याऊँ!',x=f[lang])
  say('play',opt('तो {y} के कितने लोगे/to {y} ke kitne loge|{q} के लिए {y} का भाव बता/{q} ke liye {y} ka bhaav bata|और {y} कितनी म्याऊँ की/aur {y} kitni meow ki'),g[0]+' के लिए दो म्याऊँ जी!',y=g[lang])
  say('play',opt('म्याऊँ म्याऊँ अब {y} दो/myaun myaun ab {y} do|दो म्याऊँ दे दीं {y} कहाँ है/do meow de di {y} kahan hai|{p} ने भी दो म्याऊँ बोल दिया/{p} ne bhi do meow bol diya'),'लीजिए, खेल वाली '+g[0]+' हाज़िर है!',y=g[lang])
 else:
  f=choose('food');g=pick([x for x in bank['food'] if x!=f])
  say('chat',opt('चल एक खेल {p} को {x} पसंद है याद रख अभी के लिए/chal ek khel {p} ko {x} pasand hai yaad rakh abhi ke liye|अच्छा सुन अभी {p} की पसंद है {x}/achha sun abhi {p} ki pasand hai {x}'),'ठीक है, {p} की पसंद '+f[0]+'।',x=f[lang])
  say('chat',opt('और {q} को {y} पसंद है/aur {q} ko {y} pasand hai|दूसरी पसंद सुन {q} की {y}/dusri pasand sun {q} ki {y}'),'जी, {q} की पसंद '+g[0]+'।',y=g[lang])
  if R.randrange(2):say('chat',pair('पहले किसकी क्या पसंद बताई थी/pehle wale ko kya pasand tha'),'{p} को '+f[0]+'।')
  else:say('chat',pair('तो {q} को क्या अच्छा लगता है/to {q} ko kya achha lagta hai'),'{q} को '+g[0]+'।')
 end=choose('farewell')
 if R.randrange(2):
  z=choose('activities')
  say('end',opt('चलो अब {x} जाना है बात यहीं खत्म/chalo ab {x} jana hai baat yahin khatam|{p} के साथ {x} जा रहा हूँ बाद में मिलेंगे/{p} ke sath {x} ja raha hu baad me milenge|अच्छा जी अब {x} जाना है राम राम/achha ji ab {x} jana hai ram ram'),pick(['राम राम जी।','ठीक है, फिर मिलेंगे।','जी, आपका दिन अच्छा रहे।']),x=z[lang])
 else:say('end',end,end[2])
 return a
initial='--pool' in sys.argv
black={} if initial else json.load(open('excluded.json'))
seen={(norm(r['text']),js(r['context'])) for r in rows('base.jsonl')}
counts=collections.Counter();stats=collections.Counter();families=['food','joy','listen','riddle','story','nickname']
with open('pool.jsonl' if initial else 'extra.jsonl','w',encoding='utf8',newline='\n') as out:
 for i in range(5000):
  kind=families[(i//2)%6];a=session(i,kind)
  if initial:
   for r in a:print(js({'text':r['text']}),file=out)
   continue
  bucket=(kind,i%2)
  if counts[bucket]>=104+(bucket[0]=='food'):continue
  if any(digest(r['text']) in black for r in a):stats['reserved']+=1;continue
  keys=[(norm(r['text']),js(r['context'])) for r in a]
  if any(k in seen for k in keys) or len(set(keys))!=len(a):stats['collision']+=1;continue
  seen.update(keys);counts[bucket]+=1
  for j,r in enumerate(a):
   r.update(session=f"S{i:04}",turn=j+1)
   print(js(r),file=out)
print(counts,stats)
