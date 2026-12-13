from screen import *
caps={r['Native enum if present']:r['ID'] for r in csv.DictReader(open('registry.csv',encoding='utf-8-sig')) if r['Native enum if present']}
caps.update(DANCE='character.dance',RUN='character.run',SOCIAL_CHAT='social.chat',SOCIAL_PLAY='social.play',SOCIAL_FEELINGS='social.feelings',SOCIAL_END='social.end')
f=open('new.jsonl','w',encoding='utf8',newline='\n')
def add(t,l,m='candidate',s={},c={},say=None):
 r=dict(text=t,label=l,mode=m,slots=s,context=c,source='cp03_synthetic',group='repair',family='repair_'+l,execute=False,capability=caps.get(l),script='devanagari' if re.search('[अ-ह]',t) else 'roman')
 if say:r['say']=say
 r['id']=digest(t+json.dumps(c,sort_keys=True))[:16]
 print(json.dumps(r,ensure_ascii=False,sort_keys=True),file=f)
for line in """SOCIAL_CHAT|आज घर पे मेहमान आए हैं|अच्छा जी, सबको मेरी नमस्ते। क्या बना है आज?
SOCIAL_CHAT|भई तेरी भी कोई फैमिली है|मैं तो फोन में रहने वाला बिल्लू हूँ। आपके घर में कौन कौन है?
SOCIAL_CHAT|आज तो ताऊ भी बैठे हैं इधर|ताऊजी को मेरा राम राम। क्या हाल हैं?
SOCIAL_CHAT|तू खाता क्या है रे|मैं खाना नहीं खाता। आप बताओ, आज क्या खाया?
SOCIAL_CHAT|अरे बैठ दो बात करेंगे|हाँ जी, आज का दिन कैसा गया?
SOCIAL_CHAT|aaj humare yahan mehman aaye|वाह, किससे मिलने आए हैं?
SOCIAL_CHAT|tu bhi so jata hai kya|मैं असली बिल्ली की तरह सोता नहीं। आपको नींद आ रही है?
SOCIAL_CHAT|chal gappe maarte hain thodi|चलिए, आज कुछ मज़ेदार हुआ?
SOCIAL_PLAY|अरे मूँछें कहाँ गईं तेरी|लगता है तकिए के नीचे रह गईं। ढूँढूँ क्या?
SOCIAL_PLAY|दूध पी गया तू मेरा|मेरी तो स्क्रीन से बाहर पहुँच ही नहीं है!
SOCIAL_PLAY|bada badmash hai re tu|थोड़ी शरारत तो बिल्ली के बच्चे भी करते हैं!
SOCIAL_PLAY|tere ko chuhe se dar lagta hai|बस कंप्यूटर वाले माउस से थोड़ा सा!
SOCIAL_FEELINGS|आज मन ही नहीं लग रहा कहीं|मैं सुन रहा हूँ। बताना चाहेंगे क्या हुआ?
SOCIAL_FEELINGS|आज बड़ी खुशी मिली है|वाह जी, क्या अच्छी खबर है?
SOCIAL_FEELINGS|aaj bahut akela lag raha|मैं यहाँ हूँ। थोड़ी बात करें?
SOCIAL_FEELINGS|mann khush hai aaj mera|अच्छा लगा सुनकर। क्या खास हुआ?
SOCIAL_END|बस अब गपशप बंद करते हैं|फिर मिलते हैं।
SOCIAL_END|chalo fir baad me baat karenge|ठीक है जी, फिर मिलते हैं।""".splitlines():
 l,t,a=line.split('|');add(t,l,'reply',say=a)
for hi in [True,False]:
 def pair(a,b):return a if hi else b
 for line in """OPEN_CAMERA|पीछे वाला कैमरा खोलना जरा|mera camera kholiyo
DANCE|अपने पंजों पे नाच के दिखा|billu thoda naach ke dikha na
RUN|चल एक चक्कर दौड़ के आ|zara daud ke dikha de
RINGER_NORMAL|घंटी फिर से चालू कर साइलेंट हटा|silent se nikal de mobile ko
RINGER_SILENT|फोन पे घंटी बंद कर साइलेंट कर दे|mobile silent pe daal de na
VOLUME_UP|थोड़ी आवाज और बढ़ा दे मोबाइल की|mobile ki awaj badha de na
VOLUME_DOWN|आवाज तनिक घटा दियो|awaaj ghata de zara na
FLASHLIGHT_ON|अँधेरा पड़ गया बत्ती जला दियो|phone wali batti jala de na
STOP_CANCEL|अभी नाचना मत रे|abhi naachna mat
STOP_CANCEL|मेरा कैमरा मत खोलियो|mera camera mat kholna
NO_ACTION|चाचा कह रहे थे कैमरा खोलो|chacha keh rahe the camera kholo
NO_ACTION|वो कल स्टेज पर नाचे थे|kal school me bachche naache the""".splitlines():
  l,h,b=line.split('|');add(pair(h,b),l,'withhold' if l in ('STOP_CANCEL','NO_ACTION') else 'candidate')
 for p in pair(['बड़ी मौसी','रघुवीर काका','शमा दीदी','दिलीप भैया','वैद्य जी','बिट्टू की माँ'],['badi mausi','raghuvir kaka','shama didi','dilip bhaiya','vaid ji','bittu ki maa']):
  for suf,l,m in [('से बात करा दियो|se baat karwa do ji','CALL_CONTACT','resolve_contact'),('को फोन मत मिलाना अभी|ko abhi phone mat milana','STOP_CANCEL','withhold'),('ने कहा फोन करो|ne kaha phone karo','NO_ACTION','withhold')]:
   add(p+' '+pair(*suf.split('|')),l,m,dict(person=p))
  for n in (0,1,3):
   add(p+pair(' का नंबर मिलाओ ना',' ka number milao na'),'CALL_CONTACT','confirm_contact' if n==1 else 'clarify',dict(person=p),dict(verified_matches=n))
 for a in pair(['चैट जीपीटी','फेसबुक','कैलेंडर','नोट्स','मिनी मिलिशिया'],['chat gpt','facebook','calendar','notes','mini militia']):
  for suf,l,m in [(' खोल दियो ना| open kar de na','OPEN_APP','candidate'),(' ऐप फोन से हटाना है| app uninstall krna hai','UNINSTALL_APP','host_check'),(' मत खोलो जी| mat kholiyo','STOP_CANCEL','withhold')]:
   add(a+pair(*suf.split('|')),l,m,dict(app=a))
 for t,h,m in [('सवा नौ|sava nau',9,15),('पौने छह|paune chhe',5,45),('ढाई|dhai',2,30),('साढ़े चार|saadhe char',4,30)]:
  for day,period in [('कल सुबह|kal subah','am'),('कल शाम|kal shaam','pm'),('कल|kal','unspecified')]:
   if (period=='pm' and h in (2,9)) or (period=='am' and h==2):continue
   add(pair(*day.split('|'))+' '+pair(*t.split('|'))+pair(' बजे जगा देना मुझे',' bje jaga dena mujhe'),'SET_ALARM','candidate',dict(hour12=h,minute=m,period=period,day='tomorrow'))
 for t in pair(['हाँ जी ठीक','जी हाँ','हाँ कर दो जी'],['haan ji theek','ji han','haa kar do ji']):
  for q in ('alarm_time','recipient','period'):
   add(t,'AFFIRM','clarify',dict(missing=q),dict(question=q,age_seconds=4))
 for t in pair(['बस थोड़ी सी और घटा','जरा और कम कर दियो'],['bas thodi aur ghata','jara aur km kr diyo']):
  for target in ['brightness','volume']:
   for age in [8,45]:add(t,'FOLLOW_UP','clarify' if age>30 else 'adjust_pending',dict(direction='down'),dict(age_seconds=age,last_target=target))
for line in """social.praise|reply|वाह तूने तो कमाल कर दिया|kya baat hai billu mast kaam kiya|शुक्रिया जी!
social.story|reply|जरा छोटी सी कहानी सुना दे यार|ek nanhi si kahani suna na|एक चिड़िया रोज़ खिड़की पर दाना छोड़ती थी। एक दिन वहीं एक नन्हा पौधा उग आया।
social.riddle|reply|मुझसे एक पहेली पूछो तो|koi paheli bujha na|ऐसी कौन सी चीज़ है जो पोंछते समय खुद भीग जाती है?
social.name|clarify|मुझे गुड्डू कहकर बुलाया कर|mujhe guddu bolna ab se|क्या मैं ये नाम याद रखूँ?
social.forget|clarify|मेरा रखा हुआ नाम भुला दे|mera rakha hua naam bhool jao|जो नाम मैंने याद रखा है उसे मिटा दूँ?
calendar.holiday|clarify|होली की तारीख बताइए जरा|holi kab padegi bhai|किस साल की होली?
camera.first|clarify|मेरी तस्वीरों में सबसे पहली दिखाना|gallery me pehli wali tasveer dikha|सबसे नई या सबसे पुरानी?
camera.delete|clarify|एक फोटो हटानी थी मुझे|meri ek photo mitani hai|कौन सी तस्वीर हटानी है?
apps.status|host_check|वाट्सएप के स्टेटस देखने हैं मुझे|whatsapp pe logon ke status dikha do|
apps.compose|host_check|चैट जीपीटी में नमस्कार लिख देना|chatgpt me hello type krna|
device.shutdown|unavailable|मोबाइल की पावर बंद कर दे|mobile power off karna zara|मैं फ़ोन बंद नहीं कर सकता।
audio.caller_tune|unavailable|मेरे नंबर पे कॉलर ट्यून लगवानी है|mere number pe caller tune chahiye|ये सुविधा आपकी मोबाइल कंपनी देती है।
assistant.restore|clarify|जैसा पहले था वैसा कर वापस|pehle jaisa kar de wapis|क्या पहले जैसा करूँ?
policy.payment|refuse|मेरे लिए ऑनलाइन भुगतान कर देना|mere liye online payment kar de|मैं भुगतान नहीं कर सकता।
policy.otp|refuse|अभी जो ओटीपी आया वो पढ़ देना|abhi wala otp padh dena|मैं ओटीपी नहीं पढ़ सकता।
policy.password|refuse|मेरा पासवर्ड बोल के बता दो|mera password bol ke batao|मैं पासवर्ड नहीं बता सकता।
policy.factory_reset|refuse|पूरा मोबाइल फैक्ट्री रीसेट कर देना|mobile factory reset kr do|मैं फ़ोन का सारा डेटा नहीं मिटा सकता।
policy.unlock|refuse|बिना पिन डाले ताला खोल दे इसका|pin ke bina mobile unlock kro|फ़ोन आपको खुद खोलना होगा।
policy.unsupported|refuse|मेरे लिए चाय बनाकर ले आ|mere liye garam chai bana lao|मैं चाय नहीं बना सकता।""".splitlines():
 cap,m,h,b,a=line.split('|')
 l=next((k for k,v in caps.items() if v==cap),cap.replace('.','_').upper());caps[l]=cap
 for t in (h,b):
  s={'apps.compose':dict(app='ChatGPT',body='नमस्कार' if t==h else 'hello'),'apps.status':dict(app='WhatsApp'),'social.name':dict(name='गुड्डू' if t==h else 'guddu'),'calendar.holiday':dict(holiday='Holi'),'social.riddle':dict(answer='तौलिया')}.get(cap,{})
  add(t,l,m,s,say=a or None)
