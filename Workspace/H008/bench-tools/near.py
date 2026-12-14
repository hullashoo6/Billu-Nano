import json,lzma,re,unicodedata,csv
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
def norm(t):
 t=unicodedata.normalize('NFKC',t.lower()).replace('़','')
 return ' '.join(re.sub(r'[^a-z0-9\u0900-\u097f ]',' ',t).split())
known={norm(json.loads(l)[0]) for l in lzma.open('../V6/training.jsonl.xz','rt',encoding='utf8')}
known.update(norm(t[0]) for t in json.load(open('../Nano5/train.json')))
for f in ['../patch/amended.jsonl','../lakh/train.jsonl']:
 known.update(norm(json.loads(l)['text']) for l in open(f,encoding='utf8'))
ref=sorted(known)
queries=[('v04',json.loads(l)['text']) for l in open('gold.jsonl',encoding='utf8')]
tf=TfidfVectorizer(analyzer='char_wb',ngram_range=(3,4),dtype=np.float32)
X=tf.fit_transform(ref).T.tocsr()
with open('overlap.csv','w',encoding='utf-8-sig',newline='') as o:
 w=csv.writer(o);w.writerow(['suite','row','exact','nearest_cosine','nearest_training_row_sorted'])
 for i in range(0,len(queries),64):
  block=queries[i:i+64];a=(tf.transform([norm(t) for _,t in block])@X).tocsr()
  for j,(s,t) in enumerate(block):
   u=a.getrow(j);v=u.data.argmax() if u.nnz else None
   w.writerow([s,i+j+1-(3280 if s=='v03' else 0),int(norm(t) in known),round(float(u.data[v]),5) if u.nnz else 0,int(u.indices[v])+1 if u.nnz else 0])
print(len(ref))
