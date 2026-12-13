from pathlib import Path as P
import json,csv,re,unicodedata,hashlib,collections
def norm(t):return ' '.join(re.sub(r'[^a-z0-9\u0900-\u097f ]',' ',unicodedata.normalize('NFKC',t.lower()).replace('़','')).split())
def digest(t):return hashlib.sha256(norm(t).encode()).hexdigest()
def rows(p):return map(json.loads,open(p,encoding='utf8'))
if __name__=='__main__':
 from sklearn.feature_extraction.text import TfidfVectorizer
 import numpy as np
 hold=set()
 def add(t):
  if t:hold.add(norm(t))
 for k in 'dev held valid regression unseen test'.split():
  for r in json.load(open('../patch/'+k+'.json')):add(r[0])
 for card in json.load(open('../patch/evaluation-cards.json'))['cards']:
  for t in card['examples']:add(t)
 for f in ['../patch/dialogue_test.jsonl','../patch/instinct_eval.jsonl','../cp2/cases.jsonl','../cp2/pilot.jsonl','../cp24/gold.jsonl','../field/field.jsonl']:
  for x in rows(f):
   for k in ['text','input','command','reconstructed_hindi']:add(x.get(k))
   for y in x.get('turns',[]):add(y.get('user'))
 for f,k in [('device.csv','request'),('Tauji.csv','input')]:
  for r in csv.DictReader(open('../cp24/prior/'+f,encoding='utf-8-sig')):add(r[k])
 for l in open('../cp24/prior/social.txt'):
  for i in (1,3):add(l.split('|')[i])
 import lzma
 for v in (5,6):
  for l in lzma.open(f"../V{v}/bench.xz","rt",encoding="utf8"):
   x=json.loads(l);add(x["text"] if isinstance(x,dict) else x[0])
 texts=sorted({norm(x['text']) for x in rows('../patch/train.jsonl')}|{norm(x['text']) for x in rows('new.jsonl')})
 tf=TfidfVectorizer(analyzer='char_wb',ngram_range=(3,4),dtype=np.float32)
 X=tf.fit_transform(sorted(hold)).T.tocsr()
 out={}
 for i in range(0,len(texts),96):
  a=texts[i:i+96];scores=(tf.transform(a)@X).max(axis=1).toarray().ravel()
  for t,v in zip(a,scores):
   if t in hold or v>=.85:out[digest(t)]='exact' if t in hold else 'near'
 print(len(hold),collections.Counter(out.values()))
 P('excluded.json').write_text(json.dumps(out,sort_keys=True))
