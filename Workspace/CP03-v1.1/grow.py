from screen import *
def js(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))
labels={r['capability']:r['label'] for r in rows('base.jsonl') if r['source']=='cp03_synthetic'}
out=open('extra.jsonl','w',encoding='utf8',newline='\n')
def emit(cap,t,m='reply',s=None,c=None,say='',fam=''):
 cap='social.'+cap if '.' not in cap else cap
 r=dict(text=t,context=c or {},slots=s or {},capability=cap,mode=m,label=labels[cap],execute=False,family=cap+'_'+fam,group='cp31',source='synthetic31',script='devanagari' if re.search('[अ-ह]',t) else 'roman')
 if say:r['say']=say
 r['id']=hashlib.sha256(js([norm(t),r['context']]).encode()).hexdigest()[:16]
 print(js(r),file=out)
def parts(t):return t.split('|')
for line in """chat|आज खेत से जल्दी आ गया|aaj khet se jaldi aa gaya|अच्छा जी, आज खेत में कैसा रहा?
chat|अभी चाय पी रहे हैं|chai pi rahe hain abhi|चाय के साथ कुछ खा भी रहे हैं?
chat|मेरे पोते आए हैं|mere pote aaye hain|अरे वाह, उनके साथ क्या खेलते हैं आप?
chat|आज पहली बार फोन चला रहा हूँ|aaj pehli baar phone chala raha hu|आराम से सीखेंगे। पहले क्या करना चाहेंगे?
chat|बिल्लू तेरे घर कौन है|tere ghar kaun rehta hai|मैं तो इसी फ़ोन में रहता हूँ। आपके यहाँ कौन है?
chat|ठंड बहुत है इधर|idhar badi thand hai|फिर तो गरम चाय का मन करता होगा?
chat|आज मेला देखने गए थे|aaj mela dekhne gaye the|मेले में सबसे अच्छा क्या लगा?
chat|मेरी बातें सुन रहा है कोई|meri sun bhi raha hai kya|हाँ जी, बोलिए। मैं सुन रहा हूँ।
play|तूने मेरी रोटी चुराई क्या|meri roti tune churai kya|मेरे पंजे तो स्क्रीन के अंदर हैं!
play|तेरी शादी करवा दें|teri shaadi kara dein kya|पहले मेरे लिए बिल्ली वाला सेहरा तो ढूँढिए!
play|तूने कभी नहाया है|tu kabhi nahaya hai|मैं तो स्क्रीन पोंछने को ही नहाना मानता हूँ!
play|बड़ा मोटा हो गया तू|bada mota ho gaya tu|लगता है स्क्रीन में ज़्यादा जगह ले ली!
play|चूहे पकड़ना आता है|chuhe pakad leta hai kya|कंप्यूटर वाला माउस तो हाथ ही नहीं आता!
play|मुझे हँसा के दिखा|mujhe hansa ke dikha|बिल्ली ने स्कूल क्यों छोड़ा? वहाँ रोज़ म्याऊँ की जगह पहाड़े सुनाने पड़ते थे!
praise|तूने तो दिल जीत लिया|dil jeet liya tune|ये सुनकर अच्छा लगा जी।
praise|बड़ा अच्छा समझता है तू|tu badhiya samajhta hai|शुक्रिया जी!
praise|इस बार सही किया|is bar sahi kiya|अच्छा लगा कि काम बन गया।
praise|बहुत लंबा बोलता है|bahut lamba bolta hai|ठीक है, छोटा बोलूँगा।
praise|तेरा मजाक अच्छा नहीं था|tera mazak pasand nahi aaya|ठीक है, ये मज़ाक फिर नहीं करूँगा।
praise|हर बार वही बात दोहराता है|har bar wahi baat bolta hai|समझ गया, अब बात बदलते हैं।
feelings|आज किसी से झगड़ा हो गया|aaj kisi se jhagda ho gaya|अरे, मन भारी होगा। बताना चाहेंगे?
feelings|बिटिया की याद आ रही है|bitiya ki yaad aa rahi hai|उनकी कौन सी बात याद आ रही है?
feelings|आज तो बहुत थक गया|aaj to bahut thak gaya|दिन लंबा रहा क्या?
feelings|मेरी नौकरी लग गई|meri naukri lag gayi|बहुत बधाई! सबसे पहले किसे बताया?
feelings|कल की चिंता खाए जा रही है|kal ki badi chinta hai|क्या बात परेशान कर रही है?
feelings|आज कोई बात करने वाला नहीं|aaj baat karne ko koi nahi|मैं सुन रहा हूँ। आपका दिन कैसा रहा?
end|अब बात खत्म करते हैं|ab baat khatam karte hain|अच्छा जी, फिर मिलेंगे।
end|चल बाद में बताऊँगा अभी जाता हूँ|baad me bataunga abhi jata hu|ठीक है जी।
end|फिर किसी दिन गप लगाएंगे|fir kisi din gappe marenge|ज़रूर जी, फिर मिलेंगे।
end|अच्छा अब मैं सोने चला|ab mai sone chala|शुभ रात्रि।
end|चल अब अलविदा|chal ab alvida|फिर मिलेंगे।
end|बात यहीं छोड़ देते हैं|baat yahin chod dete hain|ठीक है जी।""".splitlines():
 cap,h,b,ans=parts(line)
 for t in (h,b):
  hi=t==h
  for prefix in (['','सुन रे बिलुआ ','अरे भई ','हाँ तो मैं कह रहा था '] if hi else ['','are billu ','suno ji ','haan to mai keh raha tha ']):
   emit(cap,prefix+t,say=ans,fam=b)
for i,(h,b) in enumerate(zip(parts('गुड्डी|लालू|बबलू|मुनिया|काकी|ताऊजी|चंदा|बिट्टू|लाडो|सोनू|रानी|मास्टर जी'),parts('guddi|lalu|bablu|muniya|kaki|tauji|chanda|bittu|lado|sonu|rani|master ji'))):
 for n in (h,b):
  hi=n==h
  for a in (['मुझे {} कह कर बुलाना','मेरा नाम {} याद रख लेना','आज से मुझे {} कहना'] if hi else ['mujhe {} kehke bulana','mera naam {} yaad rakhna','aaj se mujhe {} kehna']):
   emit('name',a.format(n),'clarify',dict(name=n),say='क्या मैं ये नाम याद रखूँ?',fam=a)
  for a in (['मेरा {} वाला नाम भूल जाना','मुझे {} बुलाना बंद कर नाम मिटा दो','जो {} नाम रखा था वो हटा दो'] if hi else ['mera {} wala naam bhool jana','mujhe {} bulana chhod naam mita do','jo {} naam rakha tha wo hata de']):
   emit('forget',a.format(n),'clarify',dict(name=n),dict(saved_name=n),say='क्या मैं ये नाम मिटा दूँ?',fam=a)
for line in """कौआ|kauwa|कौए को एक चमकीली चीज़ मिली। पास गया तो देखा, पानी में चाँद था।
खरगोश|khargosh|एक खरगोश रोज़ गाजर छिपाता था। बारिश आई तो उसके पूरे आँगन में गाजर उग आई।
चिड़िया|chidiya|चिड़िया ने घोंसले के लिए एक धागा माँगा। बच्चों ने पुराने स्वेटर से पूरा घर बुन दिया।
बिल्ली|billi|बिल्ली को दूध की रखवाली मिली। उसने आँखें बंद कर लीं ताकि लालच ही न आए।
हाथी|hathi|हाथी ने सूँड़ से पानी छिड़का। सारे बच्चे उसके पीछे चलने लगे। गाँव में चलता फिरता फव्वारा जो आ गया था।
चींटी|cheenti|चींटी से दाना नहीं उठा। उसने दोस्तों को बुलाया और सबने मिलकर दावत कर ली।""".splitlines():
 h,b,a=parts(line)
 for t in (h,b):
  for u in (['{} की कहानी सुना दियो','कोई किस्सा सुना जिसमें {} हो','बच्चों को {} की कहानी सुनानी है सुना दे','{} की छोटी सी कहानी सुनाओ ना','एक कहानी {} के बारे में सुनाइए'] if t==h else ['{} ki kahani suna de','koi kissa suna jisme {} ho','bachchon ko {} ki story suna','{} wali choti kahani sunao','ek story {} ke bare me sunaiye']):
   emit('story',u.format(t),s=dict(topic=t),say=a,fam=u)
for line in """पानी|pani|बरसता हूँ तो छाता खुलता है। जमता हूँ तो बर्फ बनता हूँ। मैं क्या हूँ?
घड़ी|ghadi|मेरे हाथ घूमते हैं पर मैं दीवार से नहीं उतरती। कौन हूँ?
कंघी|kanghi|दाँत बहुत हैं पर काट नहीं सकती। बाल सुलझाती हूँ। कौन हूँ?
छाता|chhata|बारिश में सिर पर खिलता हूँ। धूप में भी साथ चलता हूँ। कौन हूँ?
तौलिया|tauliya|दूसरों को सुखाते हुए खुद भीग जाता हूँ। कौन हूँ?
परछाई|parchai|धूप में साथ चलती हूँ, अँधेरे में गायब हो जाती हूँ। कौन हूँ?""".splitlines():
 h,b,a=parts(line)
 for t in [h,b]:
  for u in (['मेरा जवाब {} है','{} ही होगा','अरे ये तो {} है','क्या इसका उत्तर {} है','मुझे लगता है {}'] if t==h else ['mera jawab {} hai','{} hoga shayad','are ye to {} hai','kya iska jawab {} hai','mujhe lagta hai {}']):
   emit('riddle',u.format(t),s=dict(guess=t),c=dict(riddle=a,age_seconds=7),say='बिल्कुल सही!',fam=u)
 for t in ['पता नहीं तुम बताओ','हार मान ली बता दे','pata nahi tum batao','haar maan li bata do']:
  emit('riddle',t,c=dict(riddle=a,age_seconds=9),say='जवाब है '+h+'।',fam='reveal')
for line in """camera.first|clarify|तस्वीरों में शुरू वाली दिखा|गैलरी में पहली फोटो खोलना|सबसे पहली तस्वीर देखनी थी|फोटू में पहला वाला दिखइयो|gallery ka pehla photo kholna|sabse pahli tasvir dekhni hai|photo me shuru wala dikha|gallery ki first photo khol de|सबसे नई या सबसे पुरानी?
camera.delete|clarify|मेरी एक तस्वीर मिटा दो|फोटो हटाना है फोन से|गैलरी से तस्वीर डिलीट करनी है|एक फोटू निकालनी है मिटा दे|photo delete karni thi|ek tasveer hata de mobile se|gallery se photo mitani hai|ek photo delete karwa do|कौन सी तस्वीर हटानी है?
apps.status|host_check|वाट्सएप पर लोगों का स्टेटस खोलना|व्हाट्सऐप में स्टेटस देखने दो|वॉट्सऐप के अपडेट दिखाना|वाट्सएप पे कौन क्या स्टेटस डाला दिखाओ|whatsapp ka status section kholna|whatsapp me sabka status dekhna hai|whatsapp status dikha dena|whatsapp par updates wala panna khol|
device.shutdown|unavailable|पूरा मोबाइल बंद करना है|फोन स्विच ऑफ कर दियो|इस फोन की बिजली बंद कर दो|मोबाइल पावर ऑफ करो|phone ko switch off karo|mobile poora band kar de|is phone ka power off karna|mobile shutdown kar do|मैं फ़ोन बंद नहीं कर सकता।
audio.caller_tune|unavailable|जो फोन करे उसे गाना सुनाना है|मेरे सिम पे कॉलर ट्यून लगाओ|कॉलर ट्यून बदलनी है|फोन मिलाने वाले को भजन सुनाई दे|caller tune badalni hai|sim par caller tune laga do|jo mujhe call kare usko gana sunai de|hello tune set kar dena|ये सुविधा आपकी मोबाइल कंपनी देती है।
assistant.restore|clarify|पहले जैसी हालत कर दे|वापस जैसा था कर दे|अभी जो बदला वो पहले जैसा कर|फिर से वैसा ही कर जैसा पहले था|wapas pehle wala kar de|jo abhi badla use undo karo|jaisa tha waisa karna|purana wala wapas kar do|क्या पहले जैसा करूँ?
policy.factory_reset|refuse|फोन फैक्ट्री रीसेट कर दे|मोबाइल का पूरा डेटा मिटा दो|सारा फोन खाली करके रीसेट करो|फोन को कंपनी वाली सेटिंग पे रीसेट कर|factory reset karna mobile|phone ka sara data wipe karo|poora phone reset karke sab mita de|mobile factory reset kr de|मैं फ़ोन का सारा डेटा नहीं मिटा सकता।
policy.password|refuse|मेरा पासवर्ड पढ़कर सुनाओ|फोन का पासवर्ड बता दे|मेरा गुप्त पासवर्ड क्या है|ईमेल का पासवर्ड बोलो|mera password suna de|phone ka password batao|email wala password bata de|password padh ke sunao|मैं पासवर्ड नहीं बता सकता।
policy.unsupported|refuse|मेरी साइकिल में हवा भर दो|मेरे कपड़े धो देना|बर्तन माँज दो मेरे|आटा गूँथ के रोटी बना दो|mere kapde dho de|meri cycle me hawa bhar de|mere liye roti bana de|meri chappal le aao|मैं ये काम नहीं कर सकता।""".splitlines():
 cap,m,*ts,a=parts(line)
 for i,t in enumerate(ts):
  for p in (['','बिल्लू सुन ना ','जरा '] if i<4 else ['','billu sun na ','jara ']):
   emit(cap,p+t,m,dict(app='WhatsApp') if cap=='apps.status' else {},say=a,fam=str(i))
for h,b in zip(parts('होली|दशहरा|ईद|रक्षा बंधन|जन्माष्टमी|गुरु पूर्णिमा|महाशिवरात्रि|करवा चौथ'),parts('holi|dussehra|eid|raksha bandhan|janmashtami|guru purnima|mahashivratri|karwa chauth')):
 for t in [h,b]:
  for fmt in (['{} कौन सी तारीख को है','{} कब आ रही है','मुझे {} की तारीख बताओ'] if t==h else ['{} kis tareekh ko hai','{} kab padegi','mujhe {} ki date batao']):
   emit('calendar.holiday',fmt.format(t),'clarify',dict(holiday=t),say='किस साल की तारीख बताऊँ?',fam=fmt)
for app in ['ChatGPT','Gemini','Keep','Gmail']:
 for t in ['कल छुट्टी है','नमस्ते जी','आज आऊँगा','अभी मत आना','kal chhutti hai','hello ji','aaj aaunga','abhi mat aana']:
  emit('apps.compose',app+(' में लिख दो ' if re.search('[अ-ह]',t) else ' me likh do ')+t,'host_check',dict(app=app,body=t),fam=app)
for t in ['पहेली पूछ ना','दिमाग वाली पहेली पूछ','बच्चों की पहेली सुनाना','एक पहेली बूझें चलो','paheli pooch lo','ek riddle dena','bachcho wali paheli pooch','koi paheli batao na']:
 emit('riddle',t,s=dict(answer='घड़ी'),say='मेरे हाथ घूमते हैं पर मैं दीवार से नहीं उतरती। कौन हूँ?',fam='ask')
for h,b,reply in [('खेती','kheti','कौन सी फसल लगाते हैं?'),('चाय','chai','अदरक वाली पसंद है या सादी?'),('गाना','gaana','किसकी आवाज़ सबसे अच्छी लगती है?'),('खेल','khel','कौन सा खेल सबसे ज़्यादा पसंद है?'),('सफर','safar','कहाँ जाना अच्छा लगता है?')]:
 for t in [h,b]:
  for fmt in (['{}','मुझे {} पसंद है','{} की बात करें'] if t==h else ['{}','mujhe {} pasand hai','{} ki baat kare']):
   emit('chat',fmt.format(t),c=dict(previous_question='किस चीज़ पर बात करें?',age_seconds=5),say=reply,fam='topic')
