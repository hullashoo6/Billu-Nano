from guard12 import proposal
from pathlib import Path
import json,csv,collections,unicodedata,shutil
p=Path('CP06-v02')
shutil.copy2('expand12.py',p/'expand12.py')
def norm(s):return ' '.join(unicodedata.normalize('NFC',s).lower().split())
known={norm(json.loads(l)['text']) for name in [p/'hi-train.jsonl',Path('review-candidate.jsonl')] for l in name.open(encoding='utf-8-sig')}
known.update(norm(r['text']) for r in csv.DictReader((p/'results.csv').open(encoding='utf-8-sig')))
new=[]
for reg,targets,frames in [
('east','अम्मा बाबूजी भइया दीदी बिटिया बेटवा',['{} से बतिया करवा दीं','{} के फोन ना लगाईं','{} के ना @ के फोन लगाईं']),
('northwest','माँ बापू भाई बहण छोरी छोरे',['मन्ने {} से बात करवा दे','{} नै फोन मत लगाइयो','{} नै नहीं @ नै मिला दे']),
('mixed','मम्मी पापा भैया बहन बेटी बेटे',['{} को ज़रा call लगा देना','{} को अभी call न करना','{} को नहीं @ को call लगाना']),
('roman','maa papa bhai behen beti bete',['{} se baat kara doge zara','{} ko abhi phone mat lagana','{} ko nahi @ ko milana'])]:
 names=targets.split()
 roles='mother father brother sister daughter son'.split()
 for i,t in enumerate(names):
  for j,fr in enumerate(frames):
   text=fr.format(t).replace('@',names[(i+1)%6])
   assert norm(text) not in known,text
   known.add(norm(text))
   new.append(dict(text=text,style=reg,operation=['request','negate','correct'][j],proposed_relation=[roles[i],None,roles[(i+1)%6]][j],excluded_relation=roles[i] if j else None,execute=False,status='needs native review',source='H012 original template',split_group='family_'+str(j)))
assert len(new)==72
with (p/'family-review.jsonl').open('w',encoding='utf8') as f:
 for r in new:f.write(json.dumps(r,ensure_ascii=False)+'\n')
with (p/'transfer.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['style','text','expected','observed'])
 counts=collections.Counter()
 for r in new:
  g=proposal(r['text']);assert not g['execute']
  actual=g['result'];target=r['proposed_relation'] or 'stop'
  counts['correct' if target==actual else 'ask' if actual=='ask' else 'wrong']+=1
  w.writerow([r['style'],r['text'],target,actual])
 print(counts)
