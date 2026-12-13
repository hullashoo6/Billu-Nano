questions=dict(CONTACT_PROBLEM='नंबर ढूँढना है या बात करनी है?',DESCRIBE_APP='उसमें क्या करते हैं, बात या कुछ और?',MESSAGE_PROBLEM='फ़ोन का मैसेज है या वॉट्सऐप का?',APP_PROBLEM='ऐप फिर खोलूँ या उसकी जानकारी दिखाऊँ?',NEED_HELP='फ़ोन चलाने में मदद चाहिए या किसी और काम में?',FOLLOW_UP='आवाज़ बदलूँ या स्क्रीन की रोशनी?',NETWORK_PROBLEM='वाईफ़ाई की जाँच करूँ या मोबाइल डेटा की?',VISION_PROBLEM='रोशनी बढ़ानी है या अक्षर बड़े करने हैं?',CHARGING_PROBLEM='बैटरी कितनी है बताऊँ या चार्ज लग रहा है ये देखूँ?',ALARM_PROBLEM='बजता अलार्म रोकना है या लगा हुआ अलार्म देखना है?',LIST_PROBLEM='सूची खोलूँ या उसकी चीज़ें पढ़ूँ?',TIMER_PROBLEM='टाइमर में कितना समय बचा है बताऊँ या उसे रोकना है?')
def prompt(r):
 l=r['label'];c=r['context'];s=r['slots']
 if l=='AFFIRM':
  return dict(alarm_time='कितने बजे जगाऊँ?',period='सुबह या शाम?',recipient='किसके लिए?',contact_choice='किससे बात करनी है? उनका नाम बोलिए।',choose_person='किसका नाम चुनूँ?').get(c.get('question'),r.get('say') or 'आप कौन सा काम करवाना चाहते हैं?')
 if l=='AUDIO_PROBLEM':
  t=s.get('sound','')
  if any(w in t for w in ['गान','gane','gaane','music','म्यूज़िक']):return 'गाना चल रहा है पर सुनाई नहीं देता, या चल ही नहीं रहा?'
  if any(w in t for w in ['कॉल','call']):return 'आपको उनकी आवाज़ नहीं आती या उन्हें आपकी?'
 if l=='DESCRIBE_APP' and s.get('description'):return 'उस ऐप की कोई और पहचान बता सकते हैं, रंग या निशान?'
 return questions.get(l) or r['say']
