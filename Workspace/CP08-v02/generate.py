from pathlib import Path as P
import sys,random,json,hashlib,csv,re,unicodedata,collections,datetime,itertools
D=P(__file__).resolve().parent
def check(x,msg='failed check'):
 if not x: raise ValueError(msg)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def lines(p):
 with p.open(encoding='utf-8-sig') as f:yield from map(json.loads,f)
def write(p,obj):p.write_text(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2),encoding='utf8')
def pairs(s):return [tuple(t.split('/')) for t in s.split('|')]
app=pairs('मैप्स/maps|यूट्यूब/youtube|जीमेल/gmail|फोटोज़/photos|कैलेंडर/calendar|कैलकुलेटर/calculator|घड़ी/clock|गूगल मीट/google meet|क्रोम/chrome|ड्राइव/drive|गूगल पे/google pay|फोनपे/phonepe|पेटीएम/paytm|भीम/bhim|स्विगी/swiggy|ज़ोमैटो/zomato|ओला/ola|उबर/uber|रैपिडो/rapido|फ्लिपकार्ट/flipkart|अमेज़न/amazon|मीशो/meesho|व्हाट्सऐप/whatsapp|टेलीग्राम/telegram|सिग्नल/signal|इंस्टाग्राम/instagram|फेसबुक/facebook|स्नैपचैट/snapchat|स्पॉटिफाई/spotify|जियोसावन/jiosaavn|नेटफ्लिक्स/netflix|यूट्यूब म्यूज़िक/youtube music|हॉटस्टार/hotstar|डिजिलॉकर/digilocker|उमंग/umang|आरोग्य सेतु/aarogya setu|एमपरिवहन/mparivahan|आईआरसीटीसी/irctc|रेडबस/redbus|मेकमायट्रिप/makemytrip|वेज़/waze|लिंक्डइन/linkedin|ज़ूम/zoom|माइक्रोसॉफ्ट टीम्स/microsoft teams|किंडल/kindle|ऑडिबल/audible|नोट्स/notes|गूगल कीप/google keep|गूगल लेंस/google lens|गूगल अर्थ/google earth|डुओलिंगो/duolingo|पिंटरेस्ट/pinterest|गूगल न्यूज़/google news|विकिपीडिया/wikipedia|मिंत्रा/myntra|ब्लिंकिट/blinkit|बिगबास्केट/bigbasket|ज़ेप्टो/zepto|साउंडक्लाउड/soundcloud|गूगल चैट/google chat')
people=pairs('अनु/anu|दीपा/deepa|रवि/ravi|किरण/kiran|अमन/aman|सुमन/suman|मनीष/manish|रेखा/rekha|सना/sana|रीना/reena|अजय/ajay|विजय/vijay|नील/neel|निर्मल/nirmal|गौरी/gauri|दीपक/deepak|राहुल/rahul|राधा/radha|रीमा/reema|माया/maya|मोहन/mohan|इरफ़ान/irfan|अली/ali|निशा/nisha|नेहा/neha|जसप्रीत/jaspreet|गुरप्रीत/gurpreet|मीना/meena|सूरज/suraj|अभय/abhay|तारा/tara|रानी/rani|कविता/kavita|राकेश/rakesh|रोहन/rohan|पंकज/pankaj|बबीता/babita|ममता/mamta|अंकित/ankit|साक्षी/sakshi|ज्योति/jyoti|हिना/hina|साहिल/sahil|सलमा/salma|अदिति/aditi|सुधा/sudha|सोहन/sohan|दीया/diya|तनु/tanu|प्रिया/priya|रतन/ratan|शिवम/shivam|महेश/mahesh|वंदना/vandana|रूपा/roopa|अमित/amit|आशा/asha|मीनू/meenu|सोनू/sonu|नितिन/nitin')
cities=pairs('दिल्ली/dilli|मुंबई/mumbai|भोपाल/bhopal|जयपुर/jaipur|पटना/patna|लखनऊ/lucknow|आगरा/agra|उदयपुर/udaipur|बीकानेर/bikaner|जोधपुर/jodhpur|कोटा/kota|अजमेर/ajmer|सीकर/sikar|अलवर/alwar|मेरठ/meerut|गोरखपुर/gorakhpur|कानपुर/kanpur|वाराणसी/varanasi|प्रयागराज/prayagraj|मथुरा/mathura|बरेली/bareilly|अयोध्या/ayodhya|बलिया/ballia|गया/gaya|मुज़फ़्फ़रपुर/muzaffarpur|दरभंगा/darbhanga|भागलपुर/bhagalpur|राँची/ranchi|धनबाद/dhanbad|इंदौर/indore|उज्जैन/ujjain|ग्वालियर/gwalior|जबलपुर/jabalpur|रायपुर/raipur|दुर्ग/durg|नागपुर/nagpur|पुणे/pune|नाशिक/nashik|अमृतसर/amritsar|लुधियाना/ludhiana|चंडीगढ़/chandigarh|रोहतक/rohtak|हिसार/hisar|पानीपत/panipat|गुरुग्राम/gurugram|फरीदाबाद/faridabad|शिमला/shimla|देहरादून/dehradun|हरिद्वार/haridwar|हल्द्वानी/haldwani|सूरत/surat|अहमदाबाद/ahmedabad|कोलकाता/kolkata|चेन्नई/chennai|बेंगलुरु/bengaluru|हैदराबाद/hyderabad|कोच्चि/kochi|गुवाहाटी/guwahati|श्रीनगर/srinagar|जम्मू/jammu')
def pat(k,s):templates[k]=pairs(s)
templates={}
pat('OPEN_APP','{a} ऐप खोल दो/{a} app khol do|फोन में {a} चलाओ/phone me {a} chalao|{a} ओपन कर देना/{a} open kar dena|मुझे {a} ऐप पर ले चलो/mujhe {a} app par le chalo|{a} ऐप चालू करोगे क्या/{a} app chalu karoge kya|{a} खोल के दिखाओ/{a} khol ke dikhao')
pat('APP_INFO','{a} की ऐप जानकारी दिखाओ/{a} ki app jankari dikhao|सेटिंग में {a} का ऐप इन्फो खोलो/settings me {a} ka app info kholo|{a} ऐप की डिटेल दिखा दो/{a} app ki detail dikha do|फोन में {a} की ऐप जानकारी कहाँ है/phone me {a} ki app jankari kahan hai|{a} का ऐप इन्फो पेज दिखाओ/{a} ka app info page dikhao|{a} की ऐप डिटेल खोल देना/{a} ki app detail khol dena')
pat('APP_NOTIFICATION_SETTINGS','{a} की नोटिफिकेशन सेटिंग खोलो/{a} ki notification setting kholo|{a} की सूचनाओं वाली सेटिंग दिखाओ/{a} ki suchnaon wali setting dikhao|सेटिंग में {a} के नोटिफिकेशन का पेज दिखाओ/settings me {a} ke notification ka page dikhao|{a} में सूचना की सेटिंग कहाँ है/{a} me suchna ki setting kahan hai|{a} के अलर्ट की सेटिंग खोल देना/{a} ke alert ki setting khol dena|{a} के नोटिफिकेशन की सेटिंग पर ले चलो/{a} ke notification ki setting par le chalo')
pat('FIND_APP_IN_STORE','प्ले स्टोर पर {a} ढूँढो/play store par {a} dhundo|{a} ऐप प्ले स्टोर में दिखाओ/{a} app play store me dikhao|प्ले स्टोर खोल के {a} सर्च करो/play store khol ke {a} search karo|{a} का प्ले स्टोर पेज खोलो/{a} ka play store page kholo|गूगल प्ले पर {a} खोज दो/google play par {a} khoj do|प्ले स्टोर में {a} मिलेगा क्या/play store me {a} milega kya')
pat('CALL_CONTACT','{p} को फोन लगाओ/{p} ko phone lagao|{p} को कॉल कर दो/{p} ko call kar do|{p} का नंबर मिला दो/{p} ka number mila do|फोन पर {p} से बात करा दो/phone par {p} se baat kara do|मेरी कॉल {p} को लगा दो/meri call {p} ko laga do|{p} को फोन मिला दोगे क्या/{p} ko phone mila doge kya')
pat('SHOW_CONTACT','{p} का कॉन्टैक्ट दिखाओ/{p} ka contact dikhao|फोनबुक में {p} को ढूँढो/phonebook me {p} ko dhundo|{p} का कॉन्टैक्ट कार्ड खोलो/{p} ka contact card kholo|कॉन्टैक्ट लिस्ट में {p} दिखा दो/contact list me {p} dikha do|{p} की कॉन्टैक्ट डिटेल खोलना/{p} ki contact detail kholna|फोनबुक से {p} की एंट्री दिखाओ/phonebook se {p} ki entry dikhao')
pat('CORRECT_CONTACT','{q} नहीं {p} को फोन लगाना था/{q} nahi {p} ko phone lagana tha|गलत नाम है {q} की जगह {p} को कॉल करो/galat naam hai {q} ki jagah {p} ko call karo|कॉल {p} को करनी है {q} को नहीं/call {p} ko karni hai {q} ko nahi')
pat('SEND_SMS','{p} को एसएमएस लिखो कि {b}/{p} ko sms likho ki {b}|एसएमएस से {p} को भेजो {b}/sms se {p} ko bhejo {b}|{p} को एसएमएस कर दो {b}/{p} ko sms kar do {b}')
pat('SEND_WHATSAPP','{p} को व्हाट्सऐप पर लिखो कि {b}/{p} ko whatsapp par likho ki {b}|वाट्सएप से {p} को भेजो {b}/watsapp se {p} ko bhejo {b}|{p} को व्हाट्सऐप मैसेज कर दो {b}/{p} ko whatsapp message kar do {b}')
pat('SET_ALARM','कल सुबह {t} का अलार्म लगाओ/kal subah {t} ka alarm lagao|सुबह {t} बजे कल जगा देना/subah {t} baje kal jaga dena|कल सुबह {t} बजे अलार्म सेट कर दो/kal subah {t} baje alarm set kar do|कल सवेरे {t} बजे उठाने के लिए अलार्म लगाना/kal savere {t} baje uthane ke liye alarm lagana')
pat('CREATE_REMINDER','कल सुबह {t} बजे याद दिलाना कि {b}/kal subah {t} baje yaad dilana ki {b}|{b} इसके लिए कल सुबह {t} बजे रिमाइंडर लगाओ/{b} iske liye kal subah {t} baje reminder lagao')
pat('START_TIMER','{n} मिनट का टाइमर लगाओ/{n} minute ka timer lagao|टाइमर {n} मिनट के लिए चला दो/timer {n} minute ke liye chala do|{n} मिनट की उलटी गिनती शुरू करो/{n} minute ki ulti ginti shuru karo|अभी से {n} मिनट का टाइमर सेट करो/abhi se {n} minute ka timer set karo')
pat('TIME_AFTER','{n} मिनट बाद कितने बजेंगे/{n} minute baad kitne bajenge|अभी से {n} मिनट बाद क्या समय होगा/abhi se {n} minute baad kya samay hoga|घड़ी में {n} मिनट बाद क्या टाइम होगा/ghadi me {n} minute baad kya time hoga|अभी के समय में {n} मिनट जोड़कर टाइम बताओ/abhi ke samay me {n} minute jodkar time batao')
pat('CORRECT_TIME','अलार्म सुबह {u} नहीं {t} बजे का करो/alarm subah {u} nahi {t} baje ka karo|सुबह का अलार्म {u} से बदलकर {t} कर दो/subah ka alarm {u} se badalkar {t} kar do')
pat('WEATHER_SEARCH','{c} में मौसम कैसा है/{c} me mausam kaisa hai|आज {c} का तापमान बताओ/aaj {c} ka tapman batao|{c} में आज बारिश होगी क्या/{c} me aaj barish hogi kya|{c} का वेदर दिखाओ/{c} ka weather dikhao|कल {c} में मौसम कैसा रहेगा/kal {c} me mausam kaisa rahega|{c} की मौसम रिपोर्ट सुनाओ/{c} ki mausam report sunao')
pat('NEWS_SEARCH','{c} की खबरें सुनाओ/{c} ki khabren sunao|आज {c} की ताज़ा न्यूज़ दिखाओ/aaj {c} ki taza news dikhao|{c} के स्थानीय समाचार बताओ/{c} ke sthaniya samachar batao|{c} से क्या खबर है/{c} se kya khabar hai|{c} की सुर्खियाँ पढ़कर सुनाओ/{c} ki surkhiyan padhkar sunao|आज की खबरों में {c} का हाल बताओ/aaj ki khabron me {c} ka haal batao')
pat('CALCULATE','{n} में {m} जोड़ो/{n} me {m} jodo|{n} और {m} का जोड़ कितना होगा/{n} aur {m} ka jod kitna hoga|{n} में से {m} घटाओ/{n} me se {m} ghatao|{n} का {m} से गुणा करो/{n} ka {m} se guna karo')
pat('BILL_SHARE','{n} रुपये का बिल {m} लोगों में बराबर बाँट दो/{n} rupaye ka bill {m} logon me barabar baant do|बिल {n} का है {m} लोगों के हिसाब से एक का कितना हुआ/bill {n} ka hai {m} logon ke hisab se ek ka kitna hua')
pat('TIP_AMOUNT','{n} रुपये के बिल पर {m} फीसदी टिप कितनी होगी/{n} rupaye ke bill par {m} feesadi tip kitni hogi|बिल {n} है {m} परसेंट टिप का हिसाब बताओ/bill {n} hai {m} percent tip ka hisab batao')
pat('DISCOUNT_PRICE','{n} रुपये में {m} फीसदी छूट के बाद कितने देने हैं/{n} rupaye me {m} feesadi chhoot ke baad kitne dene hain|दाम {n} है {m} परसेंट डिस्काउंट के बाद क्या कीमत होगी/daam {n} hai {m} percent discount ke baad kya keemat hogi')
pat('DATE_SHIFT','आज से {n} दिन बाद क्या तारीख होगी/aaj se {n} din baad kya tarikh hogi|आज की तारीख में {n} दिन जोड़ दो/aaj ki tarikh me {n} din jod do|{n} दिन पहले कौन सी तारीख थी/{n} din pehle kaun si tarikh thi|आज से {n} दिन पीछे की तारीख बताओ/aaj se {n} din peeche ki tarikh batao')
pat('CALENDAR_DAY','{date} को कौन सा वार है/{date} ko kaun sa vaar hai|कैलेंडर में {date} का दिन बताओ/calendar me {date} ka din batao|{date} को हफ़्ते का कौन सा दिन होगा/{date} ko hafte ka kaun sa din hoga')
pat('NO_ACTION','मैंने {p} को बताया कि {b} तुम कुछ मत करना/maine {p} ko bataya ki {b} tum kuch mat karna|{p} ने कहा था कि {b} मैं बस बता रहा हूँ/{p} ne kaha tha ki {b} mai bas bata raha hu|मैं बस बात दोहरा रही हूँ {p} ने कहा {b}/mai bas baat dohra rahi hu {p} ne kaha {b}')
pat('SOCIAL_NAME','मुझे {p} कहकर बुलाया करो/mujhe {p} kehkar bulaya karo|मेरा नाम {p} है इसी नाम से बुलाना/mera naam {p} hai isi naam se bulana|मुझे {p} बुलाओगे क्या/mujhe {p} bulaoge kya|मुझे अब से {p} कहा करो/mujhe ab se {p} kaha karo|तुम मुझे {p} कह सकते हो/tum mujhe {p} keh sakte ho|बात करते समय मुझे {p} बुलाना/baat karte samay mujhe {p} bulana')
pat('SOCIAL_FEELINGS','{p} की बात सुनकर {b}/{p} ki baat sunkar {b}|आज {p} से मिलकर {b}/aaj {p} se milkar {b}|{p} का फोन आया तो {b}/{p} ka phone aaya to {b}|{p} की याद आई और {b}/{p} ki yaad aayi aur {b}')
messages=pairs('मैं रास्ते में हूँ/mai raste me hu|बस निकल गई है/bus nikal gayi hai|चाबी घर पर है/chabi ghar par hai|शाम को मिलते हैं/shaam ko milte hain|चाय तैयार है/chai taiyar hai|काम हो गया है/kaam ho gaya hai|दुकान खुल गई है/dukan khul gayi hai|मैं घर पर हूँ/mai ghar par hu|आज छुट्टी है/aaj chhutti hai|खाना बन गया है/khana ban gaya hai|बारिश हो रही है/barish ho rahi hai|ट्रेन देर से आएगी/train der se aayegi|बैठक कल है/baithak kal hai|हम ठीक हैं/hum theek hain|दरवाज़ा खुला है/darwaza khula hai|टिकट मिल गया/ticket mil gaya')
tasks=pairs('पौधों को पानी देना है/paudhon ko pani dena hai|दूध लाना है/doodh lana hai|किताब लौटानी है/kitab lautani hai|टिफिन रखना है/tiffin rakhna hai|बस पकड़नी है/bus pakadni hai|चाबी लेनी है/chabi leni hai|सब्ज़ी खरीदनी है/sabzi kharidni hai|फ़ॉर्म जमा करना है/form jama karna hai|कपड़े सुखाने हैं/kapde sukhane hain|साइकिल ठीक करानी है/cycle theek karani hai')
quotes=pairs('टॉर्च जला दो/torch jala do|आवाज़ कम करो/awaz kam karo|कैमरा खोलो/camera kholo|गाना बंद करो/gana band karo|फोन लगाओ/phone lagao|अलार्म लगाओ/alarm lagao|समय बताओ/samay batao|फोटो खींचो/photo kheecho|टाइमर रोक दो/timer rok do|बैटरी देखो/battery dekho')
moods=pairs('मन खुश हो गया/man khush ho gaya|मन उदास हो गया/man udas ho gaya|बहुत हँसी आई/bahut hansi aayi|थोड़ी घबराहट हुई/thodi ghabrahat hui|दिल हल्का हो गया/dil halka ho gaya|मुझे गुस्सा आ गया/mujhe gussa aa gaya|मन भर आया/man bhar aaya|अच्छा लगा/achha laga|बहुत सुकून मिला/bahut sukoon mila|चिंता होने लगी/chinta hone lagi')
prefix=pairs('/|बिल्लू /billu |ज़रा /zara |सुनो /suno |अच्छा /achha |भैया /bhaiya |अरे बिल्लू /are billu |एक बात बताओ /ek baat batao ')
months=pairs('जनवरी/january|फ़रवरी/february|मार्च/march|अप्रैल/april|मई/may|जून/june|जुलाई/july|अगस्त/august|सितंबर/september|अक्टूबर/october|नवंबर/november|दिसंबर/december')
def sample(k,i,j,rng):
 def pick(pool):return rng.choice(pool)[i]
 def tm():return '%d:%02d'%(rng.randint(5,10),rng.choice([0,5,10,15,20,25,30,35,40,45,50,55]))
 p,q=rng.sample(people,2);p=p[i];q=q[i]
 t,u=tm(),tm()
 if t==u:return
 n=rng.randint(2,180);m=rng.randint(2,12)
 if k in ('TIP_AMOUNT','DISCOUNT_PRICE','BILL_SHARE','CALCULATE'):
  n=rng.randrange(100,5001,5);m=rng.randint(2,12) if k=='BILL_SHARE' else rng.choice([5,8,10,12,15,18,20,25,30] if k=='DISCOUNT_PRICE' else [5,8,10,12,15,18,20]) if k!='CALCULATE' else rng.randint(2,99)
 if k=='DATE_SHIFT':n=rng.randint(1,365)
 b=pick({'SOCIAL_FEELINGS':moods,'NO_ACTION':quotes,'CREATE_REMINDER':tasks}.get(k,messages))
 date=f'{rng.randint(1,28)} {pick(months)} {rng.randint(2027,2030)}'
 fmt=templates[k][j][i]
 values=dict(a=pick(app),p=p,q=q,c=pick(cities),b=b,t=t,u=u,n=n,m=m,date=date)
 core=fmt.format(**values)
 prev=[]
 if k=='CORRECT_CONTACT':prev=[('फोन लगाओ '+q+' को','phone lagao '+q+' ko')[i]]
 if k=='CORRECT_TIME':prev=[('सुबह '+u+' का अलार्म लगाओ','subah '+u+' ka alarm lagao')[i]]
 mode={'CALL_CONTACT':'resolve_contact','SEND_SMS':'resolve_contact','SEND_WHATSAPP':'resolve_contact','CORRECT_TIME':'revise_pending','CORRECT_CONTACT':'revise_pending','SOCIAL_FEELINGS':'reply','SOCIAL_NAME':'clarify','NO_ACTION':'withhold'}.get(k,'candidate')
 risk='high' if k in ('CALL_CONTACT','SEND_SMS','SEND_WHATSAPP','CORRECT_CONTACT') else 'medium' if k in ('SHOW_CONTACT','SOCIAL_NAME','CORRECT_TIME','SET_ALARM','CREATE_REMINDER','START_TIMER') else 'low'
 slots={key:str(v) for key,v in values.items() if '{'+key+'}' in fmt}
 return core,prev,dict(route=k,mode=mode,risk=risk,correction='replace' if k.startswith('CORRECT_') else None,polarity='uncertain' if k in ('NO_ACTION','SOCIAL_FEELINGS') else 'positive',mentions=slots)
def build(root,out):
 old=root/'14 Training data/CP08-v01';sys.path.insert(0,str(old))
 from overlap import canon,masks
 bench=root/'02 Benchmarks/CP02-v0.4'
 pilot=old.parent/'CP08-pilot-v01/pilot.jsonl'
 tr=old.parent/'CP03-v1.2'
 h9=old.parent/'CP05-H009-review'
 pins=json.loads((old/'overlap.json').read_text())['pins']
 for f in (tr/'candidate.jsonl',bench/'inputs.jsonl',bench/'gold.jsonl'):check(sha(f)==pins[f.name])
 check(sha(pilot)=='d3dd1cac7241bb11205ee784fc3c27d64771cf0e2fb53afc01606bf046a85bd6')
 from screen import held,norm
 forbidden=set();index=set();allold=set()
 for txt in set(held(root)):
  forbidden.add(canon(txt));index.update(masks(txt))
 for x in lines(bench/'inputs.jsonl'):
  forbidden.add(canon(x['text']));index.update(masks(x['text']))
 for x in itertools.chain(lines(tr/'candidate.jsonl'),lines(h9/'additions.jsonl')):
  allold.add(canon(x['text']))
  if x['id'] in bans:forbidden.add(canon(x['text']));index.update(masks(x['text']))
 for x in lines(pilot):allold.add(canon(x['inputs']['text']))
 reserved=set(json.loads((tr/'excluded.json').read_text()))
 def bad(t):
  norm=' '.join(re.sub(r'[^a-z0-9ऀ-ॿ ]',' ',unicodedata.normalize('NFKC',t.lower()).replace('़','')).split())
  return norm in reject or canon(t) in forbidden or hashlib.sha256(norm.encode()).hexdigest() in reserved or any(key in index for key in masks(t))
 rng=random.Random(20261215);seen=set();data=[];counts=collections.Counter();cores=collections.Counter()
 for k,patterns in templates.items():
  for i in (0,1):
   got=0
   for attempt in range(30000):
    j=rng.randrange(len(patterns));v=sample(k,i,j,rng)
    if not v:continue
    core,prev,y=v
    if cores[canon(core)]>=2:continue
    pref=prefix[rng.choice([0,0,0,1,3,4,6])][i]
    t=pref+core
    if canon(t) in seen or canon(t) in allold or bad(t) or bad(core) or any(bad(u) for u in prev):continue
    inp=dict(text=t,prior_user=prev)
    rid=hashlib.sha256(json.dumps(inp,sort_keys=True).encode()).hexdigest()[:24]
    data.append(dict(id=rid,source='cp08_original_v02',family=k+'_'+str(j),script=['devanagari','roman'][i],inputs=inp,labels=y,execute=False))
    seen.add(canon(t));cores[canon(core)]+=1;counts[k]+=1;got+=1
    if got==500:break
   check(got==500,(k,i,got))
 rng.shuffle(data);out.mkdir(exist_ok=True)
 with (out/'candidates.jsonl').open('w',encoding='utf8',newline='\n') as f:
  for r in data:print(json.dumps(r,ensure_ascii=False,sort_keys=True),file=f)
 print(len(data),len(cores),len(reserved),len(forbidden),sha(out/'candidates.jsonl'))
