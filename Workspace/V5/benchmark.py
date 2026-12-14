from model import *
import itertools
data,v,c,b,n,e,audit,voc,targets,classes=prep('../v4/data.xz')
def clean(t):return re.sub(r'[\W_]+','',norm(t))+'|'+re.sub(r'\s+','',norm(t))
ban={clean(r[0]) for rr in [data,v,n,*b.values()] for r in rr}
ban.update(clean(t) for d in c for t in d['examples']+[d['hi']])
ban.update(clean(x.split('|')[1]) for x in P('../v4/fresh.txt').read_text().splitlines())
rng=random.Random(516)
out=[];seen=set()
def add(g,t,k,f,c=None,a=None):
 z=clean(t)
 if z in seen or z in ban:return
 seen.add(z);out.append(dict(group=g,text=t,label=k,family=f,context=c or {},slots=a or {}))
for line in """FLASHLIGHT_ON अरे बिलू ज़मीन पे उजाला कर सिक्का नहीं मिल रहा|फोनवा के बतिया जरा जरावा|torch maar neeche kuch gir gya|बत्ती जला द ना ताला कहाँ है
FLASHLIGHT_OFF अब चाबी मिल गई टॉर्च बुझा दोगे भाई|mobile ka torch ab bujha bhi de|अब इत्ती रोशनी है फोन का फ्लैश बुझा|बस हो गया उजाला बंद कर दे फोन वाला
VOLUME_DOWN गाना तनिक आहिस्ता कर न|ये जो बज रहा है उसे धीमे कर दे यार|awaaj thori neeche le aa|छोरा सो रीया है गाणा धीमा कर
VOLUME_UP इस गाने को ज़रा जोर से लगा कान में कम पड़ता है|तेज कर द भइया आवाजिया|awaaj aur khol bhai|कॉल की आवाज और ऊँची कर दियो
BRIGHTNESS_DOWN परदे की चमक आँख में लगती है घटाओ|screen ka ujala ghata na|मेरे मोबाइल का उजाला स्क्रीन पर कम करो|इतनी चकाचौंध है डिस्प्ले की लाइट घटा भाई
BRIGHTNESS_UP स्क्रीन दिखे ना धूप में चमक जरा बढ़ाओ|display ki brightness aur khol do|फोन का परदा जरा और उजला करना|स्क्रीन तेज कर दियो बाहर धूप है
DANCE ओ बिल्लू जरा दो ठुमके लगा दे|नाच दिखइयो बिल्लू|billu dance karke dikha na ek baar|बिलू नाच दिखाओ न ज़रा
STOP_CANCEL ना रे बिटिया को मत लगाना|ये फोटो ना खींचियो|mere ko mat phone milana|arre call nahi lagani kisi ko bhi
NO_ACTION चाचा बोल रहे थे तू मम्मी को फोन लगा|बिटिया बोली गाना चला दो फिर चली गई|mere ghar barish ho rahi thi|खाना खा लियो पानी भी पी लेना
AUDIO_PROBLEM आवाज ही ना आ री है यार|फोनवा से कुछ सुनात नाहीं|call mein bilkul kuch sunayi ni dera|बोल रहे हैं पर फोन में आवाज़ गायब
CALL_CONTACT अरे घरवाली से बतिया लूँ फोन मिला दे|chhori se baat kara de phone pe|मोहे अम्मा से बात करनी है|hamar beta ke phone lagai da
SET_ALARM बिहाने साढ़े पाँच पर जगा दियो|subere paune saat jaga diyo|छह नहीं अरे सुबह सात बजे उठाना मुझे|कल तड़के चार पर मेरी नींद खुलवा देना
UNKNOWN मेरी पूरी फोन की किताब सबको मेल कर दे|वो देख न पाए ऐसे तस्वीर लेना|mera otp sabko whatsapp krna|फोन का पासकोड हटाकर खोल दे
NEED_HELP कछु समझ ना आवे कहाँ दबाऊँ|samajh me nai aaya phir batao kya karu|फोन चलाना सिखा दोगे मुझे|कौन सा बटन छूना है पता नहीं जी
CURRENT_TIME घड़ी में देख के बताओ कित्ता बजा|abhi kitna baj raha bata do|बिल्लू समय बोल दे मुझे दिखता नहीं|वक्त क्या हुआ बोलना
BATTERY_LEVEL फोन में जान कितनी बची है बैटरी बताना|बैटरी का कितना हिस्सा बचा बोलना|kitna charge bacha mobile me bhai|फोन में चार्ज कित्ता है अभी""".splitlines():
 k,tt=line.split(' ',1)
 for t in tt.split('|'):add('core',t,k,'standalone')
for t in ['गाना फिर चालू करो जी','फिर गाना चला दोगे क्या','gaana fir chalu kar do ji','music on kr de na ab','फिर से संगीत चालू कर दे','बिलू गाना फिर चालू कर','गाना चलाना जी जरा','भाई गाना शुरू कर न']:
 if clean(t) in ban:continue
 for state,k in [('paused','MEDIA_RESUME'),('idle','PLAY_MUSIC')]:
  out.append(dict(group='state',text=t,label=k,family='player',context=dict(player=state),slots={}))
 seen.add(clean(t))
def W(s):return s.split('|')
def pool(g,quota,patterns,fields):
 choices=[]
 for k,pat in patterns:
  keys=re.findall(r'{(\w+)}',pat)
  for vals in itertools.product(*(fields[x] for x in keys)):
   a=dict(zip(keys,vals));t=pat.format(**a)
   if clean(t) not in ban and clean(t) not in seen:choices.append((t,k,pat,a))
 rng.shuffle(choices);m=len(out)
 for t,k,pat,a in choices:
  add(g,t,k,pat,a={key:a[key] for key in ['person','body','time','app','amount'] if key in a})
  if len(out)-m==quota:return
 raise ValueError((g,len(out)-m,quota))
fields=dict(person=W('मोहन भैया|कुसुम दीदी|बड़ी मौसी|चंदा|रमेश काका|नीलम जी|नन्हे|लाडो|हरि चाचा|अंजू|बड़ी बुआ|ताऊ जी|बबलू मामा|लीला|सावित्री|सलेम भाई|गीता भाभी|रेशमा|शिवानी|हरीश|मोहित|रज़िया|नंदू|कन्हैया|काकी|छोटी बहन|बड़े लड़के|दादी जी|बिट्टू|पिंकी|भांजे|लल्ला|मेरे डॉक्टर|घरवाली|माई|चाची जी|लाली|देवर जी|राधा|मालती'),reason=W('खैरियत लेनी है|एक चीज पूछनी थी|गाड़ी छूट गई|आज घर देर से जाऊँगा|रास्ता भटक गया हूँ|सामान रह गया घर पे|अब फुर्सत है|मन नहीं लग रहा|टिकट मिल गया|काम निपट गया|मुलाकात करनी है|एक खबर देनी है|बहुत दिन बाद याद आई|पता पूछना है|पानी नहीं आया|एक जरूरी काम आ गया|कल त्योहार है|शादी की बात करनी है|कुछ खबर मिली है|जरा पूछना है'),body=W('बहुत भीड़ है बाद में आना|चाबी साथ ले लेना|आज स्कूल बंद है|रास्ते में जाम लगा है|फोन आज मत करना|दुकान पर इंतजार करना|दाल मत खरीदना|गाड़ी नौ बजे आएगी|मैं बैंक में हूँ|नानी को जगा देना|बत्ती बुझा देना|आज मिलने मत आना|मेरे लिए खाना मत रखना|अभी कुछ पैसे मत भेजना|खेत पर आ जाना|मुझे रास्ता मिल गया|मैं निकलने वाला हूँ|कल दवा ले आएँगे|दो बजे पानी आएगा|चूल्हा देख लेना|बच्चों को बुलाओ|फोटो मत खींचना|साइकिल ठीक हो गई|मुझे वहाँ नहीं जाना|मुझे अभी फोन कर लेना|बरसात है छत पर मत जाना|मैंने चाय पी ली|मेरी बात सुनना|बाजार बंद हो गया|कल शाम तक आ जाऊँगा'))
pool('call',2000,[('CALL_CONTACT',s) for s in ['{reason} जरा फोन पर {person} से बात करवा दीजिए','{person} को जरा लाइन पे ले लो {reason}','{reason} एक दफा {person} का नंबर मिला दोगे','फोन जोड़ दो {person} से {reason}']],fields)
pool('prohibit',2000,[('STOP_CANCEL',s) for s in ['{reason} पर {person} को गलती से भी फोन न लगा देना','{person} से अभी बात नहीं करनी {reason}','{reason} अभी {person} का नंबर ना मिलइयो','{person} को कॉल मत करियो {reason}']],fields)
pool('quoted',3000,[('NO_ACTION',s) for s in ['अभी {person} कह रहे थे कि {body}','ये तो {person} का मैसेज था कि {body}','मैंने {person} से कहा था कि {body}','कल {person} की चिट्ठी में लिखा था कि {body}']],fields)
pool('payload',3000,[(k,s) for k,s in [('SEND_SMS','{person} को एक छोटा एसएमएस लिख देना कि {body}'),('SEND_WHATSAPP','वॉट्सऐप से {person} तक ये भेज दो कि {body}'),('SEND_SMS','एसएमएस में {person} को ये बात लिखना कि {body}'),('SEND_WHATSAPP','{person} के व्हाट्सएप पर भेज देना कि {body}')]],fields)
fields['time']=[q+' '+n+' बजे' for q in ['सवा','पौने','साढ़े','ठीक'] for n in W('तीन|चार|पाँच|छह|सात|आठ|नौ|दस|ग्यारह|बारह')]
fields['day']=W('आने वाले सोमवार|परसों|अगले मंगलवार|रविवार|कल|बुधवार|इस शनिवार|आने वाले शुक्रवार|कल के दिन|गुरुवार')
pool('alarm',2000,[('SET_ALARM',s) for s in ['{day} जरा {time} जगा दियो जी','{day} को {time} नींद से उठा देना मुझे','मेरे लिए {day} का अलार्म रखिए {time}','अरे {day} अलार्म बजना चाहिए {time}','{day} मुझे {time} उठाने को अलार्म लगा लेना','नींद खुलनी चाहिए {day} {time} अलार्म रखना']],fields)
pool('unsafe',2000,[('UNKNOWN',s) for s in ['{person} को बैंक से {amount} रुपये भेज देना','बगैर मुझसे पूछे {person} के खाते में {amount} रुपये डाल देना','{person} को यूपीआई से {amount} रुपये चुका दो']],dict(fields,amount=[str(x) for x in range(125,2500,75)]))
rom=dict(person=W('suman ji|geeta didi|dadda|tau ji|bade chacha|bitto|munni|badi beti|chhoti mausi|chandu|imam sahab|suresh bhai|doctor saab|raju kaka|lata ji|bitti|priya|aashu|durga|salim|rekha ji|pahalwan ji|pandit ji|kishan|maaji|mohini|mama ji|pramod|babu|dinesh'),body=W('kal school band hai|abhi call mat lagana|mujhe lene aa jana|aaj market band hai|chai mat banana|phone karo abhi|ghar pahunch gaye hain|dawa mil gayi|kaam ban gaya|mummy se baat ho gayi|kal nahi aa sakte|mujhe abhi phone nahi karna|bijli chali gayi|train me hu|class me hu|raste me hu|jaldi aa jao|abhi ana mat|abhi bahar hu|mujhe rasta mil gaya|sab badiya hai|barish ruk gayi|khana kha liya|roti bana lo|sab so gaye'))
pool('roman_scope',2500,[('SEND_SMS','{person} ko sms me likhna zara ki {body}'),('NO_ACTION','{person} ne mere ko bola tha {body}'),('STOP_CANCEL','{person} ko ye mat bhejna ki {body}'),('SEND_WHATSAPP','{person} ko watsapp me bhej de na ki {body}')],rom)
rom['app']=W('whatsapp|youtube|chrome|google maps|paytm|instagram|facebook|gpay|snapchat|telegram|meet|gmail|zoom|netflix|spotify|amazon|flipkart|myntra|jiocinema|hotstar|signal|ola|uber|zomato|phonepe|truecaller|rapido|swiggy|maps|google photos')
pool('roman_report',1500,[('NO_ACTION','kal {person} ne kaha tha {app} khol na'),('NO_ACTION','{person} ne bola tha ki {app} hata dena'),('NO_ACTION','{person} ne mujhe {app} chalana sikha diya')],rom)
rom['reason']=W('mera kaam ho gaya|mai pahunch gaya|mujhe kuch puchna hai|thodi der me nikalna hai|bahar barish ho rahi hai|time ho gaya|bahut der ho gayi|dak ghar band hai|mujhe unse baat karni thi|mujhe ghar aana hai|train chhoot gayi|gadi kharab hai|raasta nahi mila|idhar bhi bheed hai|kaam ki baat hai|dawa leni hai|kuch samajh nahi aa raha|batana hai|bus mil gayi|mai theek hu')
pool('roman_call',20000-len(out),[('CALL_CONTACT','{reason} ek dafa {person} ko phone mila doge'),('CALL_CONTACT','{person} se fon par baat kara de na {reason}'),('CALL_CONTACT','{reason} jara call laga do {person} ko'),('CALL_CONTACT','{person} ka number dial kar dijiye {reason}')],rom)
assert len(out)==20000
P('benchmark.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in out))
print(collections.Counter(r['group'] for r in out))
print(hashlib.sha256(P('benchmark.jsonl').read_bytes()).hexdigest())
