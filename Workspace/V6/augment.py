def expand(data,held,audit):
 import itertools
 rng=random.Random(606)
 seen={norm(x[0]) for x in data}
 block=set(EXCLUDE)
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
