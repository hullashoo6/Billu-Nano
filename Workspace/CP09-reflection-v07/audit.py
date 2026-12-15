from pathlib import Path as P
import json,csv,hashlib,collections,sys
b=P('14 Training data')
v=b/'CP09-corrected-v06'
out=P('16 Audit/CP09-reflection-v07')
out.mkdir(exist_ok=True,parents=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for line in (v/'SHA256SUMS').read_text().splitlines():
 s,n=line.split('  ')
 assert sha(v/n)==s
src=next(v.glob('Billu*.jsonl'))
assert sha(src)=='2dafefece0db922a8bbe7f45f15504ceded5daf92bf640f48a367e159bc86faf'
def rows(p):
 with p.open(encoding='utf-8-sig') as f:
  for l in f: yield json.loads(l)
a=list(csv.DictReader(next(v.glob('*.csv')).open(encoding='utf-8-sig')))
by={r['id']:r for r in a}
assert len(by)==len(a)==15000
assert [r for r in a if not r['AI_flags']]==list(rows(next(v.glob('personality*.jsonl'))))
fix=dict(x.split(' ',1) for x in """040ab6 मेहमान गए तो आपको एहसास हुआ कि आप कितने थक गए हैं।
070cdd आप घंटा भर लाइन में खड़े रहे। फिर खिड़की बंद हो गई और अब कल फिर आना पड़ेगा।
096c74 कल आप पहली बार अकेले ट्रेन से जा रहे हैं और इसी बात से घबराहट हो रही है।
0a7229 आज आपकी बेटी ने आपको साइकिल चलाना सिखाया।
0ae440 आज बस छूटते-छूटते बची और आप वक्त पर पहुँच गए।
0cebfd आज आपने अपनी पहली कविता सबके सामने पढ़ी।
171172 इतनी तैयारी के बाद आपको यक़ीन था कि इस बार टीम में नाम आएगा, पर ऐसा नहीं हुआ।
1d8294 दोस्त का जन्मदिन था और आपको बुलाया ही नहीं गया। शायद इसी बात की चुभन है।
1fbe44 आपकी गली की टीम फ़ाइनल जीत गई और आखिरी गेंद पर चौका आपकी बहन ने मारा!
219d14 आज नौकरी का आखिरी दिन था और आपको कुछ अजीब सा लग रहा है।
21e623 आपने आज बिना किसी की मदद लिए खुद ऑनलाइन टिकट बुक किया।
22a65b रिज़ल्ट का इंतज़ार है, इसलिए आप बार-बार फ़ोन देख रहे हैं।
33d141 आपने छत पर जो बीज बोए थे, उनमें दो पत्तियाँ निकल आई हैं।
37ccf1 जिस कागज़ के लिए आपने इतने चक्कर लगाए, वो आखिरकार मिल गया।
38fe39 आपने लाइन में घंटा भर इंतज़ार किया, फिर खिड़की बंद हो गई।
3dcb25 आज आपने जो बनाया, उसे किसी ने चखकर भी नहीं देखा।
419e15 नया घर पसंद है, फिर भी पुराने मोहल्ले की याद आती है। वहाँ पड़ोस की आंटी रोज़ आवाज़ देती थीं।
442daf अभी रिज़ल्ट नहीं आया। आप बार-बार फ़ोन देख रहे हैं और दोस्त भी बार-बार पूछ रहे हैं।
452c6b आपकी गली की टीम आज फ़ाइनल जीत गई!
493d29 बेटा पढ़ने बाहर जा रहा है। खुशी भी है और मन भी भारी है। सुबह चाय पर आप दोनों की रोज़ बहस होती थी।
63354c वीडियो कॉल पर आप बोलते रहे और माइक बंद था।
63a4da आपने इतनी तैयारी की, फिर भी टीम में आपका नाम नहीं आया।
63effe आज घर में सब बाहर हैं। घर सूना लग रहा है और बस किसी की आवाज़ सुनने का मन है।
6910f4 आज दुकान पर इतनी भागदौड़ रही कि आपको बैठने की भी फुरसत नहीं मिली।
6b0e48 हर बार कोई अलग कागज़ माँग लेते थे। इतने चक्करों के बाद वो कागज़ मिल गया।
6bd6a0 आज पहली बार दुकान पर आपका बनाया हुआ सामान बिका।
703b63 आज इंटरव्यू के बाद फिर से मना कर दिया गया।
70762e आज नौकरी का आखिरी दिन था। मेज़ खाली करते वक्त आपको एक पुरानी पर्ची मिली।
731681 आज सबके सामने गलत नाम बोल दिया और आपको बड़ी झेंप लगी।
7a2571 बारिश की खुशबू से नानी का घर याद आया, जहाँ आप छत पर कागज़ की नाव बनाते थे।
7a6f4e बस में वो गाना आप लोग बिल्कुल बेसुरा गाते थे! मैं सुन रहा हूँ, पहले आप पूरी बात कह लीजिए।
7d1b63 बहुत दिनों से अटका काम आज पूरा हो गया। अब बस घर जाकर सोने का मन है।
8aed0e इंटरव्यू के बाद आज फिर मना कर दिया। सब अगली बार की बात करते हैं, पर अभी ये सुनना भी मुश्किल लग रहा है।
9b4a2a आज बस छूटते-छूटते बची। कंडक्टर ने आपको दौड़ते हुए देख लिया था और आप वक्त पर पहुँच गए।
a47e4f रेडियो पर पुराना गाना सुनकर आपको कॉलेज के दिन याद आ गए।
a4ed71 बारिश की खुशबू आई तो आपको नानी का घर याद आ गया।
a96f3f सुबह से तीन बार बिजली गई। काम अधूरा रह गया और फ़ाइल भी सेव नहीं हुई।
aa7432 नया घर आपको अच्छा लगता है, पर पुराने मोहल्ले की याद भी आती है।
ac688e आज आपने पूरी मीटिंग हिंदी में संभाल ली।
b03d5a आज खेत से लौटते-लौटते अँधेरा हो गया था।
b6d20e सुबह से तीन बार बिजली गई और आपका काम पूरा नहीं हो पाया।
bd4c01 आज पहली बार आपकी रोटी गोल बनी!
bda4e7 बारिश आने वाली थी और गेहूँ समेटना था। खेत से लौटते-लौटते अँधेरा हो गया।
bfcbaf कल आपको मंच पर बोलना है और अभी से डर लग रहा है।
c576c2 आपने खुद ऑनलाइन टिकट निकाला। आप माँ से मिलने जा रहे हैं और उन्हें अभी बताया नहीं है।
cb6303 आज सब बाहर हैं और आपको घर बड़ा सूना लग रहा है।
d1768a आज बरसों बाद आपकी स्कूल वाली सहेली मिल गई।
dc9202 कल मंच पर बोलना है। आपको डर पहली लाइन का है, एक बार शुरू कर लें तो बोल लेते हैं।
dd3714 पहले डर था कि लोग अंग्रेज़ी में बोलने को कहेंगे, फिर भी आपने पूरी मीटिंग हिंदी में संभाल ली।
e34c00 बेटा पढ़ने बाहर जा रहा है। आप खुश भी हैं और मन भी भारी है।
eab0a0 आज पहली बार आपका बनाया सामान बिका। वो मिट्टी का एक छोटा सा दीया था।
eb5751 मेहमान गए तो थकान का एहसास हुआ। बच्चों ने बर्तन उठाने में हाथ बँटाया।
f9cae6 पहली बार आपकी रोटी गोल बनी और माँ ने सबूत के लिए फ़ोटो भी खींच ली!
fd0868 ठीक है, ज्योति। सिर्फ़ इस बातचीत में आपको ज्योति बुलाऊँगा। नाम सेव नहीं करूँगा।
fe41ed आज आपका बहुत दिनों से अटका हुआ काम पूरा हो गया।""".splitlines())
assert len(fix)==55
seen=set(); tasks=collections.Counter(); changes=[]; mismatch=collections.Counter()
for r in rows(src):
 k=r['id'];assert k not in seen and r['execute'] is False and r['persist'] is False and r['review_status']=='pending_independent_review'
 seen.add(k);tasks[r['task']]+=1
 if k in by:
  t=by[k]; assert t['native_human_approved']==t['training_cleared']=='false'
  for field,x in [('response',r['labels']['reply']),('user_text',r['inputs']['text']),('act',r['labels']['act']),('history',r['inputs']['history'])]:
   if (json.loads(t['history_json']) if field=='history' else t[field])!=x:mismatch[field]+=1
  if t['AI_flags']:
   changes.append(dict(id=k,before=t['response'],after=fix.pop(k[:6]),flag=t['AI_flags'],input=r['inputs'],review='AI_proposed_pending_native'))
   t['edited_since_v04']='true';t['response']=changes[-1]['after'];t['AI_flags']='';t['AI_editorial_status']='AI_curated_pending_native_acceptance'
  t['source_version']='CP09-v07-overlay'
assert not fix and len(seen)==250000 and by.keys()<=seen
old={r['id'] for r in rows(b/'CP08-250K-v06/Billu-CP08-250000.jsonl')}
stats=dict(tasks=tasks,cp08_matching_ids=len(old&seen),personality_mismatches=mismatch,distinct_personality=len(set(i['response'] for i in a)),changes=len(changes),human_approved=0)
print(stats,flush=True)
assert not mismatch
for name,data in [('review-delta',changes),('personality',a)]:
 (out/(name+'.jsonl')).write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in data),encoding='utf8')
(out/'audit.json').write_text(json.dumps(stats,indent=2))

patch={x['id']:x for x in changes}
dest=out/'Billu-CP09-v07-candidates.jsonl'
with dest.open('wb') as f, src.open('rb') as origin:
 for line in origin:
  r=json.loads(line)
  edit=patch.get(r['id'])
  if edit:
   assert r['labels']['reply']==edit['before']
   r['labels']['reply']=edit['after']
   line=(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n').encode()
  f.write(line)
for r,t in zip(rows(src),rows(dest),strict=True):
 k=r['id']
 if k in by:assert by[k]['response']==t['labels']['reply']
 if k in patch:r['labels']['reply']=patch.pop(k)['after']
 assert r==t
assert not patch and list(rows(out/'personality.jsonl'))==a
(out/'SHA256SUMS').write_text(''.join(sha(out/n)+'  '+n+'\n' for n in [dest.name,'review-delta.jsonl','personality.jsonl','audit.json']))
print('Verified 250000 rows; only 55 reply changes')
