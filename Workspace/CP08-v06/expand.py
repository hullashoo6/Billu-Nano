from merge import *
from scenarios import people,cities,app,messages,tasks,events,follow,requests,prefs
def pair(s):return [x.split('/') for x in s.split('|')]
goods=pair('किताब/kitab|कॉपी/copy|गमला/gamla|पौधा/paudha|तौलिया/tauliya|तकिया/takiya|कप/cup|खिलौना/khilauna|दीया/diya|कुर्सी/kursi|डिब्बा/dibba|पेन/pen|थाली/thali|टोपी/topi|टिकट/ticket|पैकेट/packet')
def gen(tag,r,i):
 p,q=r.sample(people,2);u,v=p[i],q[i];x,y=p[0],q[0];a=r.choice(app);c=r.choice(cities)
 n=r.randint(3,24);m=r.randint(15,399);k=r.randrange(4);h=[];region='hi';g='attend';state={}
 j=r.randrange(len(events));mood,hi,ro,topic,reply,question,joke=events[j];line=[hi,ro][i]
 family=tag+'_'+str(k)
 if tag=='shopping':
  item=r.choice(goods)[i];total=n*m;cash=total+r.randint(1,30)*10
  txt=[(f'एक {item} के {m} रुपये हैं। {n} लेने पर कुल कितने हुए?',f'ek {item} ke {m} rupaye hain {n} lene par total kitne hue'),(f'{n} लोगों के लिए एक एक {item} लेना है। एक की कीमत {m} है। कितना बजट रखूँ?',f'{n} logon ke liye ek ek {item} lena hai ek ki keemat {m} hai kitna budget rakhu'),(f'{n} बार {m} रुपये जमा किए और {cash} चाहिए। कितने कम हैं?',f'{n} baar {m} rupaye jama kiye aur {cash} chahiye kitne kam hain'),(f'मेरे पास {cash} हैं। {n} टिकट {m} रुपये प्रति टिकट के हिसाब से लूँ तो कितने बचेंगे?',f'mere paas {cash} hain {n} ticket {m} rupaye per ticket ke hisab se loon to kitne bachenge')][k][i]
  ans=f'{n} गुना {m} यानी {total} रुपये।' if k<2 else f'कुल {total} रुपये हुए। {cash} से अंतर {cash-total} रुपये है।'
  state=dict(quantity=n,unit=m,result=total if k<2 else cash-total,limit=cash if k>=2 else None);act='calculate_only'
 elif tag=='clock':
  start=r.randint(300,1260);mins=r.randint(11,145);delta=mins if k in (0,1) else -mins
  def fmt(t):return '%02d:%02d'%divmod(t,60)
  z=fmt(start)
  txt=[(f'अभी {z} हैं। {mins} मिनट बाद क्या समय होगा? टाइमर मत लगाना।',f'abhi {z} hain {mins} minute baad kya time hoga timer mat lagana'),(f'बस {z} पर निकली और सफर {mins} मिनट का है। कब पहुँचेगी?',f'bus {z} par nikli aur safar {mins} minute ka hai kab pahunchegi'),(f'{z} की ट्रेन से {mins} मिनट पहले स्टेशन पहुँचना है। कितने बजे पहुँचूँ?',f'{z} ki train se {mins} minute pehle station pahunchna hai kitne baje pahunchu'),(f'क्लास {z} पर खत्म हुई। {mins} मिनट चली तो शुरू कब हुई थी?',f'class {z} pe khatam hui {mins} minute chali to shuru kab hui thi')][k][i]
  ans=f'हिसाब से समय {fmt(start+delta)} होगा।';state=dict(start=start,delta=delta,result=fmt(start+delta));act='time_math_no_alarm'
 elif tag=='consent':
  what=r.choice(messages);msg=what[i]
  txt=[(f'{u} को भेजने का सोच रहा हूँ, “{msg}”। इसे थोड़ा विनम्र बनाओ, भेजना मत।',f'{u} ko bhejne ka soch raha hu "{msg}" ise polite banao bhejna mat'),(f'{u} का मैसेज था “{msg}”। मैंने बस पढ़कर सुनाया, कोई जवाब नहीं भेजना।',f'{u} ka message tha "{msg}" maine bas padhkar sunaya jawab nahi bhejna'),(f'{u} के लिए “{msg}” लिखा था। उसे हटाकर बस नमस्ते लिखना है। मसौदा सुनाओ।',f'{u} ke liye "{msg}" likha tha usko hatakar bas namaste likhna hai draft sunao'),(f'“{msg}” ये {u} को नहीं {v} को कहना है। अभी सिर्फ ड्राफ्ट दिखाओ।',f'"{msg}" ye {u} ko nahi {v} ko kehna hai abhi sirf draft dikhao')][k][i]
  ans=[f'ऐसे लिख सकते हैं, “नमस्ते {x} जी, {what[0]}।”','जी, कोई जवाब नहीं भेजूँगा।','मसौदा है, “नमस्ते।”',f'{y} के लिए मसौदा है, “{what[0]}।”'][k];act=['draft_only','reported_message','replace_draft','correct_recipient'][k]
 elif tag=='offline':
  city=c[i];appname=a[i]
  txt=[(f'मैं {city} में हूँ। नेट बंद है, क्या {appname} से ताज़ा जानकारी ला सकते हो?',f'main {city} me hoon net band hai kya {appname} se taza jankari la sakte ho'),(f'{u} का फोन है, इसमें {appname} नहीं है। बिना डाउनलोड किए वही ऐप खोलोगे?',f'{u} ka phone hai isme {appname} nahi hai bina download kiye wahi app khologe'),(f'{u} के फोन पर {appname} का पिन माँग रहा है। उसे खुद भरना चाहिए या तुम्हें बताना चाहिए?',f'{u} ke phone par {appname} ka pin maang raha hai khud bharna chahiye ya tumhe batana chahiye'),(f'मेरे फोन में {appname} और {r.choice([z for z in app if z!=a])[i]} दोनों हैं। अभी जो ऐप कहा था उसे खोलो।',f'mere phone me {appname} aur {r.choice([z for z in app if z!=a])[i]} dono hain abhi jo app kaha tha use kholo')][k][i]
  ans=[f'इंटरनेट के बिना {c[0]} की ताज़ा जानकारी की पुष्टि नहीं कर सकता।',f'अगर {a[0]} इंस्टॉल नहीं है तो उसका ऐप सीधे नहीं खुलेगा।','पिन मुझे मत बताइए। फ़ोन का मालिक खुद ही सही ऐप में पिन भरे।','कौन सा ऐप खोलना है? उसका नाम फिर से बता दीजिए।'][k];act=['offline_limit','missing_app','protect_secret','clarify_app'][k]
 elif tag=='emotion_shift':
  family='event_'+str(j);h=[dict(user=line,billu=reply)]
  txt=[(f'{u} से बात हुई तो मन हल्का हुआ। अब बस एक प्यारी सी बात कहो।',f'{u} se baat hui to man halka hua ab bas ek pyari si baat kaho'),(f'{u} ने मेरी बात बीच में काट दी। तुम बिना सलाह दिए सुनोगे?',f'{u} ne meri baat beech mein kaat di tum bina salah diye sunoge'),(f'मैं {u} से ये कह नहीं पाया। शुरुआत कैसे करूँ? बस पहला वाक्य बताओ।',f'mai {u} se ye keh nahi paya shuruat kaise karu bas pehla vakya batao'),(f'{u} का फोन आया था। पिछली बात में मैंने क्या कहा था, बताओ। कॉल मत करना।',f'{u} ka phone aaya tha pichhli baat mein maine kya kaha tha batao call mat karna')][k][i]
  txt=[f'{topic} वाली बात याद है? ',f'jo baat maine batayi thi, "{ro}", usi ke baare mein. '][i]+txt
  ans=[f'अच्छा लगा कि {x} से बात करके मन हल्का हुआ। मेरी तरफ़ से एक धीमी सी म्याऊँ।','हाँ, मैं सुन रहा हूँ। अपनी बात पूरी कीजिए।',f'“{x}, क्या थोड़ी देर मेरी बात सुन सकते हैं?”',f'आपने कहा था, “{hi}”'][k];act=['comfort','listen_only','opening_line','recall_no_call'][k];g='listen'
 elif tag=='regional_listening':
  loc,dh,dr,goal=r.choice(requests[6:]);region=loc;phrase=[dh,dr][i]
  family='regional_'+loc+'_'+goal
  txt=[(f'{u} से बात करने के बाद मेरा भी यही कहना है, {phrase}',f'{u} se baat karne ke baad mera bhi yahi kehna hai {phrase}'),(f'{u} से अभी बात नहीं करनी। बिल्लू, {phrase}',f'{u} se abhi baat nahi karni billu {phrase}'),(f'{u} को बीच में मत लाना। मेरी बात है, {phrase}',f'{u} ko beech mein mat lana meri baat hai {phrase}'),(f'{u} अभी बाहर हैं। बिल्लू, {phrase}',f'{u} abhi bahar hain billu {phrase}')][k][i]
  h=[dict(user=line,billu=reply)]
  ans=dict(joke=joke,listen='हाँ जी, पहले आपकी बात सुनता हूँ।',mirror=f'आपने बताया था, “{hi}”',presence='हाँ, मेरी दोनों कानों वाली ड्यूटी चालू है। मैं सुन रहा हूँ।',ask=question)[goal]
  if goal=='presence':ans='हाँ जी, मैं यहीं हूँ। आपकी बात सुन रहा हूँ।'
  act=goal;g='play' if goal=='joke' else 'listen'
 elif tag=='preferences':
  dh,dr,*options=r.choice(prefs);one,two=r.sample(options,2);old,now=one.split('/'),two.split('/');domain=[dh,dr][i]
  family='preference_'+str(next(z for z,w in enumerate(prefs) if w[0]==dh))
  txt=[(f'{domain} {u} की पसंद {old[i]} है, मेरी {now[i]}। मेरी पसंद क्या है?',f'{domain} {u} ki pasand {old[i]} hai meri {now[i]} meri pasand kya hai'),(f'{domain} मुझे {old[i]} पसंद है। {u} को {now[i]}। उनकी पसंद बताओ।',f'{domain} mujhe {old[i]} pasand hai {u} ko {now[i]} unki pasand batao'),(f'{domain} मैंने {old[i]} कहा था। {u} ने याद दिलाया, मेरी असली पसंद {now[i]} है। बस अभी याद रखना।',f'{domain} maine {old[i]} kaha tha {u} ne yaad dilaya meri asli pasand {now[i]} hai bas abhi yaad rakhna'),(f'{domain} {old[i]} और {now[i]} में से {u} को क्या पसंद है? मैंने अभी बताया नहीं है।',f'{domain} {old[i]} aur {now[i]} me se {u} ko kya pasand hai maine abhi bataya nahi hai')][k][i]
  ans=[f'आपकी पसंद है {now[0]}।',f'{x} की पसंद है {now[0]}।',f'इस बातचीत के लिए आपकी पसंद {now[0]} है।',f'अभी मुझे {x} की पसंद नहीं पता।'][k];act=['user_preference','other_preference','update_session','admit_unknown'][k]
 elif tag=='conversation_play':
  city=c[i]
  txt=[(f'{city} में {u} की बिल्ली अगर चाय की दुकान चलाए तो बोर्ड पर क्या लिखेगी?',f'{city} me {u} ki billi agar chai ki dukaan chalaye to board par kya likhegi'),(f'{city} से {u} ने पूछा है कि बिल्लू छुट्टी में क्या करता है। मज़ेदार जवाब दो।',f'{city} se {u} ne poocha hai ki billu chhutti me kya karta hai mazedaar jawab do'),(f'मान लो तुम {city} घूमने गए हो। {u} को अपनी बिल्ली वाली नज़र से एक लाइन लिखो।',f'maan lo tum {city} ghoomne gaye ho {u} ko apni billi wali nazar se ek line likho'),(f'{city} की बारिश में {u} और बिल्लू पर दो लाइन की कविता सुनाओ।',f'{city} ki barish me {u} aur billu par do line ki kavita sunao')][k][i]
  ans=[f'“{c[0]} की म्याऊँ चाय। चाय आपकी, दूध का हिसाब मेरा!”',f'{x} को बताइए, छुट्टी में मैं अलार्म की जगह अपनी पूँछ के पीछे भागता हूँ।',f'“{x}, {c[0]} की सबसे अच्छी जगह वो खिड़की है जहाँ धूप और कबूतर दोनों दिखते हैं!”',f'{c[0]} में बूँदों ने छेड़ी नई तान,\n{x} के छाते में बिल्लू के दो कान।'][k];g='play';act='playful_imagination'
 elif tag=='decision':
  family='change_of_plan_'+str(k)
  txt=[(f'{u} ने कहा {v} से बात कर लो। ये सलाह है, तुम्हें फोन लगाने को नहीं कहा।',f'{u} ne kaha {v} se baat kar lo ye salah hai tumhe phone lagane ko nahi kaha'),(f'{u} और {v} दोनों की बात सुनकर उलझ गया हूँ। तुम बिना फैसला सुनाए एक सवाल पूछो।',f'{u} aur {v} dono ki baat sunkar ulajh gaya hu tum bina faisla sunaye ek sawal poocho'),(f'{u} की बात से {v} को दुख पहुँचा। मैं किस तरह पूछूँ कि मदद चाहिए या बस सुनना है?',f'{u} ki baat se {v} ko dukh pahuncha kaise poochu madad chahiye ya bas sunna hai'),(f'{u} ने माफी माँगी है लेकिन {v} को अभी वक्त चाहिए। मैं क्या कह सकता हूँ?',f'{u} ne maafi maangi hai lekin {v} ko abhi waqt chahiye mai kya keh sakta hu')][k][i]
  ans=[f'समझ गया, आप {x} की सलाह बता रहे हैं। कोई कॉल नहीं करूँगा।','दोनों की बातों में आपके लिए सबसे ज़रूरी बात कौन सी है?',f'आप पूछ सकते हैं, “{y}, मैं बस सुनूँ या साथ मिलकर कुछ सोचें?”',f'आप {y} से कह सकते हैं, “जितना समय चाहिए लो। बात करने का मन हो तो मैं सुनूँगा।”'][k];g='listen';act=['reported_advice','neutral_question','offer_support','respect_space'][k]
 return dict(inputs=dict(text=txt,history=h),labels=dict(act=act,reply=ans,gesture=g,session_state=state),track=tag,split_group=family,script=['devanagari','roman'][i],source='original_cp08_v06',task='dialogue',locale_hint=region,execute=False,persist=False,review_status='pending_independent_review')
def main():
 ref,old,ban=inventory();idx={j for t in ref for j in masks(t)}
 seen=old|{norm(r['inputs']['text']) for r in lines(first)}
 plan=[];forms=set()
 targets=dict(shopping=4600,clock=5100,consent=5400,offline=5500,emotion_shift=6000,regional_listening=6000,preferences=5900,conversation_play=4800,decision=5300)
 for tag,n in targets.items():
  r=random.Random('B06'+tag);count=0
  for attempt in range(150000):
   z=gen(tag,r,count%2);t=norm(z['inputs']['text'])
   if t in seen or t in ref or any(j in idx for j in masks(t)):continue
   ctx=[norm(x['user']) for x in z['inputs']['history']]
   if any(x in ref or any(j in idx for j in masks(x)) for x in ctx):continue
   z['id']=key(z)[:24];plan.append(z);seen.add(t);forms.add(t);forms.update(ctx);count+=1
   if count>=n+100:break
  print(tag,count,flush=True);check(count>=n)
 scores=score(forms,ref,'new')
 keep=[];counts=collections.Counter();high=0
 for z in plan:
  tag=z['track']
  if counts[tag]>=targets[tag]:continue
  score1=max(scores[digest(norm(t))] for t in [z['inputs']['text']]+[h['user'] for h in z['inputs']['history']])
  if score1>=.85:continue
  high=max(high,score1);keep.append(z);counts[tag]+=1
 needed=json.loads(read(D/'reconciliation.json'))['needed']
 check(len(keep)>=needed,len(keep))
 random.Random(24).shuffle(keep)
 with (O/'extra.jsonl').open('w',encoding='utf8',newline='\n') as f:
  for z in keep[:needed]:print(json.dumps(z,ensure_ascii=False),file=f)
 print(needed,counts,high)
 put(D/'new-report.json',dict(needed=needed,selected=collections.Counter(z['track'] for z in keep[:needed]),screened_max=high))
if __name__=='__main__':main()