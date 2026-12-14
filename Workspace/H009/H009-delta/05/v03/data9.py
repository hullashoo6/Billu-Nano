from backup import *
import csv,unicodedata,lzma,collections
from collections import Counter,defaultdict
b=P.home()/'OneDrive/Desktop/Billu'
src=b/'14 Training data/CP03-v1.2/candidate.jsonl'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='50057666f8925da7fbb04ab968c16406331e016e22259d25e6bf0d0b05099dda'
def norm(s):
 return ' '.join(''.join(' ' if unicodedata.category(c).startswith('P') else c for c in unicodedata.normalize('NFKC',s.casefold())).replace('़','').split())
def core(s):
 return ' '.join(x for x in norm(s).split() if x not in {'जरा','please','कृपया','भाई','प्लीज'})
def rows(f):return [json.loads(x) for x in f.open(encoding='utf-8-sig')]
def dump(f,rs):
 with P(f).open('w',encoding='utf8',newline='\n') as fp:
  for x in rs:fp.write(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n')
old=rows(src)
held={norm(x['text']) for x in rows(b/'02 Benchmarks/CP02-v0.4/inputs.jsonl')}
held.update(norm(json.loads(x)['text']) for x in lzma.open(n/'V5/bench.xz'))
held.update(norm(x['utterance']) for x in csv.DictReader(open('../H008/coverage.csv',encoding='utf-8-sig')))
for q in ['सात और पाँच कितने होते हैं','बैटरी कितनी बची है','चौदह दिसंबर दो हजार छब्बीस को कौन सा दिन है','बीस दिसंबर दो हजार छब्बीस को कौन सा दिन है']:held.add(norm(q))
seen={norm(x['text']) for x in old}
quarantine=[x for x in old if x['group']=='03_bystander' and not x['context']]
assert len(quarantine)==479 and any(x['id']=='98182edcc6a8b901' for x in quarantine)
keep=[x for x in old if x['group']!='03_bystander']
assert len(keep)+len(quarantine)==len(old)
dump('quarantine.jsonl',quarantine)
new=[];skipped=Counter()
def add(k,t,slots=None):
 key=norm(t)
 if key in held:skipped['held']+=1;return
 if key in seen:skipped['duplicate']+=1;return
 proto=next(x for x in old if x['label']==k and not x['context'])
 row=dict(id=hashlib.sha256(('h009|'+key).encode()).hexdigest()[:16],label=k,mode=proto['mode'],capability=proto['capability'],execute=False,source='h009_authored',group='everyday',family='h009_'+k,context={},slots=slots or {},text=t,script='roman' if t.isascii() else 'devanagari')
 assert row['mode']!='execute'
 if k.startswith('PROHIBITED_'):assert row['mode']=='refuse'
 if k=='CALL_CONTACT':assert row['mode']=='resolve_contact' and row['slots']['relation']
 seen.add(key);new.append(row)
for line in P('everyday.txt').read_text(encoding='utf8').splitlines():
 k,*items=line.split('|')
 for t in items:add(k,t)
for role,person,phrases in [
 ('son','बेटे',['बेटे को जरा फोन मिला देना','अपने बेटे से बात करवानी थी','मेरे बेटे को फोन लगाना जरा','जरा मेरे बेटे से बात करा दोगे','छोरे को फोन मिला दे मेरा बेटा है']),
 ('mother','अम्मा',['अम्मा से जरा बात करवा दे','मेरी अम्मा को फोन लगाएगा','अम्मा को एक बार फोन मिला दियो','घर पे अम्मा को कॉल लगा दे']),
 ('daughter','बिटिया',['बिटिया से जरा बात करवाओ','मेरी बिटिया को कॉल कर देना','बिटिया का फोन मिला दोगे क्या','बिटिया से बात कराओ जरा']),
 ('father','बाबूजी',['बाबूजी से बात करा दोगे क्या','मेरे बाबूजी को फोन मिलाना','बाबूजी को एक बार कॉल करिए','जरा बाबूजी से मेरी बात करवा दो'])]:
 for phrase in phrases:add('CALL_CONTACT',phrase,dict(person='बेटा' if 'छोरे' in phrase else person,relation=role))
for t,u,v in [('नौ और छह कितने होते हैं',9,6),('चार और आठ कितने होते हैं',4,8),('तीन और दो कितने होंगे',3,2),('ग्यारह में सात जोड़ो',11,7),('आठ और पाँच का जोड़ बता देना',8,5),('चौदह में तीन मिला के कितने होंगे',14,3),('दो और नौ कितने होते हैं',2,9)]:
 add('CALCULATE',t,dict(left=u,operator='+',right=v))
for t in ['बिल्लू तुम जरा बैठ जाओ','बिल्लू बैठ जाओ ना','बिल्लू बैठो जरा']:add('SIT',t)
for t in ['मैंने बच्चे को कहा था जरा बैठ जाओ','वो मुझसे बोल रहे थे बैठ जाओ','उन्होंने बताया कि बेटा फोन लगा रहा है','वो कह रही थी कि टॉर्च जला दो','पड़ोसी ने कहा आवाज कम करो मैं बस बता रहा हूँ']:add('NO_ACTION',t)
for t in ['नौ जनवरी दो हजार सत्ताईस को कौन सा दिन है','पंद्रह अगस्त दो हजार सत्ताईस को कौन सा वार है','एक फरवरी दो हजार सत्ताईस को कौन सा दिन होगा','तीन मई दो हजार सत्ताईस को कौनसा दिन है']:add('CALENDAR_DAY',t)
dump('additions.jsonl',new)
groups=defaultdict(set)
for x in keep+new:groups[core(x['text']),json.dumps(x['context'],sort_keys=True)].add(x['label'])
clashes=[k for k,labels in groups.items() if len(labels)>1]
assert not any(k[0]==core('जरा बैठ जाओ') for k in clashes)
assert not any(norm(x['text']) in held for x in new)
assert len({x['id'] for x in keep+new})==len(keep)+len(new)
dump('review-candidate.jsonl',keep+new)
r=dict(base=len(old),quarantined=len(quarantine),added=len(new),skipped=skipped,by_label=Counter(x['label'] for x in new),candidate=len(keep)+len(new),conflicts=len(clashes),low_labels={k:v for k,v in Counter(x['label'] for x in keep+new).items() if v<20},sha256=hashlib.sha256(P('review-candidate.jsonl').read_bytes()).hexdigest())
print(r)
P('audit9.json').write_text(json.dumps(r,indent=2),encoding='utf8')
