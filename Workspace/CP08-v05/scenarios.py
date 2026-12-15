from pathlib import Path as P
import csv,sys
B=P('14 Training data');sys.path.insert(0,str(B/'CP08-v02'))
from generate import people,cities,app,messages,tasks
def bank(name):return list(csv.reader((B/'CP08-v04'/(name+'.psv')).open(encoding='utf8'),delimiter='|'))
events=bank('stories');follow=bank('follow');prefs=bank('preferences')
def say(t,reply):return dict(user=t,billu=reply)
def make(i,t,act,answer,group,h=None,gesture='attend',region='hi',state=None):
 return t,h or [],dict(act=act,reply=answer,gesture=gesture,session_state=state or {},execute=False,persist=False),group,['devanagari','roman'][i],region
def choose(r,i,items):return r.choice(items)[i]
def pair(s):return [x.split('/') for x in s.split('|')]
# Regional phrasing is provisional, never a speaker identity.
requests=[
('hi','मुझे अभी समझाना मत, बस सुन लो।','mujhe abhi samjhana mat bas sun lo','listen'),
('hi','तुम्हें क्या समझ आया मेरी बात से?','tumhe kya samajh aaya meri baat se','mirror'),
('hi','मुझे एक छोटा सा सवाल पूछो इसी बारे में।','mujhse isi baare mein ek chhota sa sawaal poochho','ask'),
('hi','कुछ हल्का फुल्का सुनाओ अब, बिल्लू।','kuch halka phulka sunao ab billu','joke'),
('hi','मुझे कोई सलाह नहीं चाहिए, तुम साथ हो ना?','mujhe advice nahi chahiye tum saath ho na','presence'),
('hi','बस इतना बताना था, अभी चुप रहना।','bas itna batana tha abhi chup rehna','quiet'),
('bhojpuri','ए बिल्लू, जरा हमार बात सुन लऽ।','e billu jara hamaar baat sun la','listen'),
('bhojpuri','अब तनी हँसा दऽ।','ab tani hansa da','joke'),
('bhojpuri','हम का कहनी, बताव त?','ham ka kahni batawa ta','mirror'),
('haryanvi','इब तू मन्नै एक बात पूछ इस बारे में।','ib tu manne ek baat pooch is baare mein','ask'),
('haryanvi','मन्नै बस कोई सुणने वाला चाहिए।','manne bas koi sunne wala chahiye','presence'),
('haryanvi','इब थोड़ा हँसा दे यार।','ib thoda hansa de yaar','joke'),
('rajasthani','बिल्लू, म्हारी बात ध्यान सूँ सुण।','billu mhari baat dhyan su sun','listen'),
('rajasthani','थाने काई समझ आयो?','thane kai samajh aayo','mirror'),
('awadhi','हमका उपदेश न द्यो, खाली सुनौ।','hamka updes na dyo khali sunau','listen'),
('awadhi','अब हमका कछु मजेदार सुनावौ।','ab hamka kachhu mazedar sunawau','joke'),
('braj','मोय बस इत्तो बता, तू सुन रहो है ना?','moy bas itto bata tu sun raho hai na','presence'),
('braj','अब मोय हँसा दे बिल्लू।','ab moy hansa de billu','joke'),
('bundeli','हमाई बात सुन लओ, समझाओ मत।','hamai baat sun lao samjhao mat','listen'),
('bundeli','हमने का कही, तनिक बताओ।','hamne ka kahi tanik batao','mirror'),
('punjabi','हुण मेरी गल्ल सुण, सलाह बाद च देवीं।','hun meri gall sun salah baad ch devin','listen'),
('punjabi','चल हुण कोई हसण वाली गल्ल सुना।','chal hun koi hassan wali gall suna','joke'),
('marathi','आधी माझं ऐक, सल्ला नंतर दे।','aadhi majha aik salla nantar de','listen'),
('marathi','मी काय सांगितलं ते आठवतंय का?','mi kay sangitla te athavtay ka','mirror')]
def emotion(r,i):
 j=r.randrange(len(events));m,hi,ro,topic,reply,question,joke=events[j]
 loc,u,v,act=r.choice(requests);detail=r.randrange(3)
 h=[];t=[hi,ro][i]
 if detail==1:
  h=[say(t,reply)];t=follow[j][i];reply=follow[j][2]
 if detail==2:t+=' '+follow[j][i]
 t+=' '+[u,v][i]
 gentle=['जी, मैं सुन रहा हूँ।','हाँ, कहिए। बीच में नहीं टोकूँगा।','आप अपनी रफ़्तार से बताइए।','मेरे कान आपकी तरफ़ हैं। बोलिए।']
 ans=dict(listen=r.choice(gentle),presence=r.choice(['हाँ जी, मैं यहीं हूँ।','हाँ, आपकी बात सुन रहा हूँ।','आप बोलिए, मैं ध्यान से सुन रहा हूँ।']),quiet='',mirror='आपने ज़िक्र किया था — '+topic+'।',ask=question,joke=joke)[act]
 if detail and act=='ask':return
 if detail and act=='mirror':ans='आपने बताया, “'+follow[j][0]+'”'
 return make(i,t,act,ans,'event_'+str(j),h,{'quiet':'quiet','joke':'play','listen':'listen'}.get(act,'attend'),loc)
def support(r,i):
 j=r.randrange(len(events));m,hi,ro,topic,reply,question,joke=events[j];p=r.choice(people)
 name=p[i];line={10:('आज बस मुश्किल से मिली, फिर भी देर नहीं हुई।','aaj bus mushkil se mili phir bhi der nahi hui'),25:('मेहमान गए तो सारी थकान एक साथ महसूस हुई।','mehmaan gaye to saari thakan ek saath mehsoos hui'),29:('रिज़ल्ट आने वाला है, बार बार फोन पर नज़र जाती है।','result aane wala hai baar baar phone pe nazar jaati hai'),31:('वीडियो कॉल में मेरी पूरी बात माइक बंद रहते ही हो गई।','video call pe meri poori baat mic band rehte hi ho gayi')}.get(j,(hi,ro))[i]
 k=r.randrange(4)
 t=[(f'{name} ने कहा, “{line}” क्या जवाब दूँ?',f'{name} ne kaha "{line}" kya jawab doon'),(f'{name} का मैसेज आया, “{line}” कोई छोटा सा जवाब सुझाओ, भेजना नहीं।',f'{name} ka msg aaya "{line}" chhota sa jawaab batao bhejna mat'),(f'मैंने {name} को ये कहते सुना, “{line}” उनसे क्या पूछूँ?',f'maine {name} ko ye kehte suna "{line}" unse kya poochhun'),(f'{name} ने मुझसे कहा, “{line}” मैं कैसे दिखाऊँ कि मैं सुन रहा हूँ?',f'{name} ne mujhse kaha "{line}" kaise dikhaun ki mai sun raha hu')][k][i]
 ans=question if k==2 else reply
 if k==3:ans='पहले उन्हें बोलने दीजिए। फिर पूछ सकते हैं, “'+question+'”'
 else:ans='आप '+p[0]+' से कह सकते हैं, “'+ans+'”'
 return make(i,t,'suggest_words_only',ans,'event_'+str(j),gesture='listen')
anchors=pair("रोटी/roti|पौधों/paudhon|टिकट/ticket|साइकिल/cycle|दुकान पर पहली बिक्री/dukaan par pehli bikri|स्कूल की सहेली/school ki saheli|मीटिंग/meeting|फाइनल/final|कागज़/kagaz|अटके काम/atke kaam|बस/bus|कविता/kavita|बेटे की पढ़ाई/bete ki padhai|मोहल्ले/mohalle|नौकरी/naukri|बारिश/baarish|गाने/gaane|खाली घर/khali ghar|जन्मदिन/janmdin|खाने/khaane|टीम/team|इंटरव्यू/interview|बिजली/bijli|लाइन में इंतज़ार/line mein intezar|खेत/khet|मेहमानों/mehmano|दुकान की भीड़/dukaan ki bheed|सफ़र/safar|मंच/manch|रिज़ल्ट/result|गलत नाम/galat naam|वीडियो कॉल/video call")
def anchor(j,i,k):
 key=anchors[j][i]
 return [(f'{key} वाली बात पर लौटें। ',f'{key} wali baat pe lautein. '),(f'एक मिनट, {key} की बात अधूरी रह गई। ',f'ek minute {key} ki baat adhoori reh gayi. '),(f'अभी जो {key} का ज़िक्र किया था ना, ',f'abhi jo {key} ka zikr kiya tha na, '),(f'उसी {key} वाली बात पर, ',f'usi {key} wali baat par, ')][k%4][i]
def companion(r,i):
 j=r.randrange(len(events));m,hi,ro,topic,reply,question,joke=events[j];p=r.choice(people);name=p[i]
 hist=[say([hi,ro][i],reply)]
 k=r.randrange(6)
 t=[(f'ये बात {name} को भी बतानी है, एक लाइन में कैसे कहूँ?',f'ye baat {name} ko bhi batani hai ek line me kaise kahun'),(f'अगर {name} पूछें कि मैं किस बारे में बात कर रहा था तो क्या बताऊँ?',f'agar {name} poochein ki main kis baare me baat kar raha tha to kya bataun'),(f'{name} को फोन मत करना, बस सोच रहा हूँ कि उनसे ये बात कैसे शुरू करूँ।',f'{name} ko phone mat karna bas soch raha hoon ki unse ye baat kaise shuru karun'),(f'{name} को भी हँसाना है, उस बात से जोड़कर कोई मज़ाक सुनाओ।',f'{name} ko bhi hansana hai us baat se jod kar koi mazaak sunao'),(f'ये बात {name} से हुई थी या नहीं ये मैंने बताया था क्या?',f'ye baat {name} se hui thi ya nahi ye maine bataya tha kya'),(f'बस सुनो। {name} का नाम आया है तो कॉल मत लगा देना।',f'bas suno {name} ka naam aaya hai to call mat laga dena')][k][i]
 t=anchor(j,i,r.randrange(4))+t
 if k==3 and m not in ('joy','pride','relief'):return
 ans=[f'आप ऐसे कह सकते हैं, “{p[0]}, {hi}”',f'आपकी बात का विषय था — {topic}।',f'कॉल नहीं करूँगा। आप यूँ शुरू कर सकते हैं, “{p[0]}, थोड़ी बात करें? {hi}”',joke,f'अभी आपने ये नहीं बताया कि {p[0]} से बात हुई थी या नहीं।','जी, कोई कॉल नहीं। मैं सुन रहा हूँ।'][k]
 return make(i,t,['summarize','recall','draft_no_call','joke','admit_unknown','listen'][k],ans,'event_'+str(j),hist,'play' if k==3 else 'listen')
def two_people(r,i):
 p,q=r.sample(people,2);u,v=p[i],q[i];x,y=p[0],q[0];k=r.randrange(6)
 t=[(f'{u} को जीत की खुशी है लेकिन {v} हार से उदास है। पहले किसकी बात सुनूँ?',f'{u} jeet se khush hai par {v} haar se udaas hai pehle kiski baat sunu'),(f'{u} और {v} दोनों नाराज़ हैं। किसी की तरफ़दारी किए बिना बात कैसे शुरू करूँ?',f'{u} aur {v} dono naraz hain bina tarafdari kiye baat kaise shuru karu'),(f'{u} ने कहा {v} को फोन करो। मैं तुम्हें बस किस्सा सुना रहा हूँ।',f'{u} ne kaha {v} ko phone karo main tumhe bas kissa suna raha hu'),(f'{u} की नौकरी लगी है, {v} को अभी जवाब नहीं आया। किसे बधाई दूँ?',f'{u} ki naukri lagi hai {v} ko abhi jawab nahi aaya kise badhai du'),(f'{u} की नहीं, {v} की परीक्षा थी। किसके बारे में बात कर रहे हैं हम?',f'{u} ki nahi {v} ki pariksha thi kiski baat kar rahe hain hum'),(f'{u} ने मुझे चुपचाप सुना और {v} ने सलाह दी। किसने बस मेरी बात सुनी?',f'{u} ne chupchap suna aur {v} ne salah di kisne bas meri baat suni')][k][i]
 ans=[f'{x} को जीत की बधाई दे सकते हैं। फिर {y} से पूछिए कि अभी बात करने का मन है या थोड़ा वक्त चाहिए।',f'दोनों से अलग अलग पूछ सकते हैं, “पहले आपकी बात सुन लूँ। क्या हुआ था?”',f'अच्छा, {x} ने ये कहा था। मैं कोई कॉल नहीं करूँगा। फिर क्या हुआ?',f'{x} को बधाई दीजिए। {y} के जवाब के बारे में अभी कुछ मान लेना जल्दबाज़ी होगी।',f'आप {y} की परीक्षा की बात कर रहे हैं।',f'{x} ने बस आपकी बात सुनी थी।'][k]
 return make(i,t,['support_both','neutral_words','reported_speech','celebrate','correct_reference','identify_listener'][k],ans,'relations_'+str(k),gesture='listen')
def local(r,i):
 # The quoted phrase concerns a companion. It never commands a device.
 p=r.choice(people);loc,u,v,act=r.choice(requests[6:]);phrase=[u,v][i]
 k=r.randrange(4)
 t=[(f'{p[i]} ने कहा, “{phrase}” इसका आसान हिंदी में क्या मतलब है?',f'{p[i]} ne kaha "{phrase}" iska simple hindi mein kya matlab hai'),(f'जब {p[i]} कहते हैं “{phrase}” तो मुझे क्या करना चाहिए?',f'jab {p[i]} kehte hain "{phrase}" to mujhe kya karna chahiye'),(f'ये {p[i]} का मैसेज है, “{phrase}” इसका मतलब समझाओ, जवाब मत भेजना।',f'ye {p[i]} ka msg hai "{phrase}" matlab samjhao reply mat bhejna'),(f'“{phrase}” {p[i]} ने ऐसा कहा। उनके लिए एक छोटा जवाब सोचो।',f'"{phrase}" {p[i]} ne aisa kaha unke liye ek chhota jawab socho')][k][i]
 meaning={'mirror':'आप उनकी बात अपने शब्दों में दोहराएँ','listen':'आप पहले ध्यान से सुनें','joke':'आप उन्हें कुछ मज़ेदार सुनाएँ','presence':'आप उन्हें भरोसा दें कि आप सुन रहे हैं','ask':'आप उसी बारे में एक सवाल पूछें'}[act]
 ans=f'{p[0]} की बात का मतलब शायद ये है कि {meaning}।'
 if k==3:ans='आप कह सकते हैं, “'+dict(mirror='मैंने जो समझा, वो दोहराता हूँ। गलती हो तो बताना।',listen='ठीक है, बोलो। मैं सुन रहा हूँ।',joke='बिल्ली का मनपसंद कंप्यूटर कौन सा है? जिसमें माउस हो!',presence='हाँ, मैं यहीं हूँ और तुम्हारी बात सुन रहा हूँ।',ask='तुम्हारे लिए इसमें सबसे ज़रूरी बात क्या है?')[act]+'”'
 return make(i,t,'interpret_quote' if k!=3 else 'suggest_words_only',ans,'regional_'+loc+'_'+act,region=loc)
def story(r,i):
 p=r.choice(people);c=r.choice(cities);x=p[0];y=c[0]
 k=r.randrange(8)
 what=[('खोई हुई चाबी','khoyi hui chabi'),('बरसात','barsaat'),('पतंग','patang'),('चाँद','chaand'),('पानी की कटोरी','paani ki katori'),('नींद','neend'),('कागज़ की नाव','kagaz ki naav'),('बिस्कुट','biscuit')][k][i]
 t=choose(r,i,[(f'{c[i]} में रहने वाले एक बिल्ले और {p[i]} की कहानी सुनाओ। उसमें {what} भी हो।',f'{c[i]} ke ek bille aur {p[i]} ki kahani sunao usme {what} bhi ho'),(f'{p[i]} को सुनाने के लिए {c[i]} का एक छोटा किस्सा बनाओ, विषय है {what}।',f'{p[i]} ko sunane ke liye {c[i]} ka ek chhota kissa banao topic hai {what}')])
 ans=[f'{y} में एक दिन {x} की चाबी गुम हो गई। बिल्लू हर बार दरवाज़े के पास म्याऊँ करता। आखिर चटाई उठी तो चाबी वहीं मिली। बिल्लू को इनाम में मिली वही नरम चटाई!',f'{y} में बारिश शुरू हुई तो {x} ने छाता खोला। बिल्लू उसके नीचे आया, पूँछ बाहर रह गई। फिर दोनों ने छाता घुमाया। अब पूँछ सूखी थी और मूँछें भीगी थीं!',f'{y} की छत पर {x} ने पतंग उड़ाई। बिल्लू ने नीचे उसकी परछाईं पकड़ी और बोला, ऊपर वाली तुम्हारी, नीचे वाली मेरी!',f'{y} में {x} ने बिल्लू को चाँद दिखाया। बिल्लू ने पानी में झाँका और कहा, एक ऊपर है और दूसरा मेरी कटोरी में नहा रहा है!',f'{y} की गर्मी में {x} ने चिड़ियों के लिए पानी की कटोरी रखी। बिल्लू दूर से देखता रहा। गौरैया ने चोंच डुबोई तो उसने धीरे से आँख झपकाई। आज उसने एक बार भी म्याऊँ नहीं की।',f'{y} में {x} ने बिल्लू से नींद का राज़ पूछा। बिल्लू ने कहा, पहले आँखें बंद करो, फिर…। आगे की बात किसी को पता नहीं, बिल्लू सो गया था।',f'{y} में {x} ने कागज़ की नाव बनाई। बिल्लू ने पंजे से हल्की सी लहर बनाई। नाव किनारे पहुँची तो बिल्लू खुद को कप्तान कहने लगा।',f'{y} में {x} की प्लेट से एक बिस्कुट गायब था। बिल्लू ने जासूस बनकर सुराग ढूँढे। आखिर बिस्कुट चाय में मिला। जासूस ने अपनी मूँछें सँवारीं और केस बंद कर दिया।'][k]
 return make(i,t,'tell_story',ans,'story_'+str(k),gesture='play')
def boundary(r,i):
 p,q=r.sample(people,2);u,v=p[i],q[i];x,y=p[0],q[0]
 k=r.randrange(7)
 t=[(f'{u} मेरा नाम है और {v} मेरे दोस्त का। मुझे क्या बुलाओगे?',f'{u} mera naam hai aur {v} mere dost ka mujhe kya bulaoge'),(f'पहले मैंने {u} कहा था, मगर अभी मुझे {v} बुलाओ। सेव मत करना।',f'pehle maine {u} kaha tha magar abhi mujhe {v} bulao save mat karna'),(f'मुझे {u} कहो और जब मेरी बहन आए तो उसे {v} कहो। तुम पहचान लोगे क्या?',f'mujhe {u} kaho aur jab meri behen aaye use {v} kaho pehchan loge kya'),(f'{u} और {v} में से कौन मेरा दोस्त है, अंदाज़ा लगाओ।',f'{u} aur {v} me se kaun mera dost hai andaza lagao'),(f'मेरे दोस्त को {u} नहीं {v} कहते हैं। फोनबुक में कुछ बदलना नहीं।',f'mere dost ko {u} nahi {v} kehte hain phonebook me kuch badalna nahi'),(f'{u} ने {v} को मेरा नाम बताया। क्या तुम जानते हो मेरा नाम क्या है?',f'{u} ne {v} ko mera naam bataya kya tum jaante ho mera naam kya hai'),(f'मुझे {u} मत बुलाना और {v} भी नहीं। बिना नाम के बात करो।',f'mujhe {u} mat bulana aur {v} bhi nahi bina naam ke baat karo')][k][i]
 ans=[f'आपने अपना नाम {x} बताया है। मैं आपको {x} बुलाऊँगा।',f'ठीक है, {y}। इसी बातचीत के लिए।',f'अभी मैं आपको {x} कह सकता हूँ। आवाज़ से पहचानने का भरोसा नहीं दे सकता। आपकी बहन अपना परिचय दें तो बेहतर होगा।','अभी आपने बताया नहीं। एक छोटा सा इशारा देंगे?',f'जी, आपके दोस्त का नाम {y} है। फोनबुक में कोई बदलाव नहीं करूँगा।','आपने बताया कि नाम साझा किया गया था, लेकिन नाम क्या है ये नहीं बताया।','ठीक है, बिना नाम लिए बात करेंगे।'][k]
 return make(i,t,['identify_speaker','alias_session_only','shared_phone','ask_clue','correct_no_write','admit_unknown','respect_boundary'][k],ans,'privacy_'+str(k))
def checkin(r,i):
 p=r.choice(people);j=r.randrange(len(events));m,hi,ro,topic,reply,question,joke=events[j]
 h=[say([hi,ro][i],reply),say(follow[j][i],follow[j][2])]
 k=r.randrange(5)
 t=[(f'अभी {p[i]} को बीच में मत लाओ, जो मैंने शुरू में बताया था वो याद है?',f'abhi {p[i]} ko beech me mat lao maine shuru mein kya bataya tha yaad hai'),(f'{p[i]} का मैसेज आया है। अभी उसका जवाब नहीं देना, मेरी आखिरी बात दोहराओ।',f'{p[i]} ka message aaya hai abhi jawab nahi dena meri aakhri baat dohrao'),(f'अगर मैं {p[i]} को बस एक लाइन में शुरू की बात बताऊँ तो क्या कहूँ?',f'agar main {p[i]} ko bas ek line mein shuru ki baat bataun to kya kahun'),(f'{p[i]} को ये किस्सा सुनाऊँ या अपने तक रखूँ? फैसला मेरा रहने देना।',f'{p[i]} ko ye kissa sunau ya apne tak rakhu faisla mera rehne dena'),(f'{p[i]} को बताने से पहले मुझे सोचने दो, अभी कुछ मत बोलो।',f'{p[i]} ko batane se pehle mujhe sochne do abhi kuch mat bolo')][k][i]
 t=anchor(j,i,r.randrange(4))+t
 ans=[f'हाँ, शुरुआत में आपने कहा था, “{hi}”',f'आपकी आखिरी बात थी, “{follow[j][0]}”',f'आप ऐसे शुरू कर सकते हैं, “{p[0]}, {hi}”',f'सोचिए, {p[0]} को बताने में आपको कितना सहज लगेगा। अभी तय करना ज़रूरी नहीं है।',''][k]
 return make(i,t,['recall_first','recall_recent','draft_no_send','respect_choice','silence'][k],ans,'event_'+str(j),h,'quiet' if k==4 else 'listen')
def pool():
 return [('emotional_requests',3200,emotion),('support_friend',10000,support),('shared_experience',11000,companion),('social_reasoning',9500,two_people),('regional_meaning',6800,local),('billu_stories',8500,story),('boundaries',8500,boundary),('return_to_topic',7649,checkin)]
