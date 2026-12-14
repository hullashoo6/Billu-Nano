from pathlib import Path as P
import json,sys,hashlib,shutil,csv,unicodedata,collections
import duckdb,numpy as np,onnxruntime as ort,tokenizers
from guard12 import proposal
d=P('CP06-v02');d.mkdir(exist_ok=True)
c=P('cache12')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,s):(d/n).write_text(s,encoding='utf8')
def table(n,rows):
 with (d/n).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
for name in ['run12.py','guard12.py','download12.py']:shutil.copy2(name,d/name)
db=duckdb.connect()
kv=dict(db.execute("select key,value from parquet_kv_metadata('cache12/hi.parquet')").fetchall())
features=json.loads(kv[b'huggingface'])['info']['features']
print(str(features)[:370])
def label(k,i):return features[k]['names'][i] if isinstance(i,int) else i
data=db.execute("select id,locale,partition,intent,utt from 'cache12/hi.parquet' order by id").fetchall()
print(data[0][:4])
assert all(label('locale',l)=='hi-IN' and label('partition',p)=='train' for i,l,p,k,t in data)
rows=[dict(source_id=i,text=t,intent=label('intent',k),execute=False) for i,l,p,k,t in data]
assert len(rows)==len({x['source_id'] for x in rows})==11514
save('hi-train.jsonl',''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
counts=collections.Counter(x['intent'] for x in rows)
save('counts.json',json.dumps(counts,indent=2))
print('massive',len(counts),{k:v for k,v in counts.items() if 'alarm' in k or 'cancel' in k})
cases=[x.split('|') for x in """FLASHLIGHT_ON|टॉर्च जलाओ|मोबाइल की बत्ती जला दोगे|तनिक टॉर्च जरावा|यो फोन की लाइट जला दे|torch on kar do|फोन की flashlight चालू कर
FLASHLIGHT_OFF|टॉर्च बंद करो|मोबाइल वाली बत्ती बुझा देना|टॉर्च बुझा दीं|यो लाइट बुझा दे|torch bujha dena|flashlight ऑफ कर दो
VOLUME_UP|आवाज़ बढ़ाओ|फोन का स्वर और तेज करो|तनिक आवाज बढ़ा दऽ|आवाज घणी तेज कर दे|volume thoda badha|फोन का volume ऊपर कर
VOLUME_DOWN|आवाज़ कम करो|फोन की अवाज जरा धीमी कर देना|आवाज कम कर दीं|आवाज थोड़ी धीमी कर दे भाई|sound kam karna|volume थोड़ा घटाओ
BATTERY_LEVEL|बैटरी कितनी है|मोबाइल में कितना चार्ज बचा हुआ है|बैटरी कतना बाचल बा|बैटरी कितणी रह गई|kitni battery baki hai|battery कितने percent बची
CURRENT_TIME|कितने बजे हैं|घड़ी में अभी क्या वक्त हुआ है|कतना बजल बा|कितणे बज रहे सैं|abhi time kya hua|अभी का time बताना
SET_ALARM|सात बजे उठाओ|सुबह पौने छह पर जगा देना|भोर में पाँच बजे जगा दीं|मन्ने सवेरे छह बजे उठा दीजो|subah saat ka alarm laga|morning में आठ बजे जगा देना
CALL_CONTACT|माँ को फोन करो|बेटी से फोन पर बात करा देना|बाबूजी के फोन लगा दीं|म्हारी बहन को फोन लगा दे|bhai ko call laga|मम्मी को call कर दो
STOP_CANCEL|रहने दो|छोड़ो अब मत करना|रहे दीं अब|छोड़ दे इब|rehne de cancel kar|अब cancel कर दो""".splitlines()]
edge=[x.split('|') for x in """माँ को नहीं पापा को फोन करो|father
मम्मी को कॉल करो नहीं रहने दो|stop
बाबूजी को नहीं अम्मा को मिलाओ|mother
बेटी को नहीं बेटे को फोन लगाओ|son
बेटे को नहीं बेटी को कॉल करो|daughter
भाई को नहीं बहन को फोन लगाओ|sister
माँ को मत मिलाना|stop
बहन को अभी फोन मत करो|stop
बत्ती मत जलाना|stop
टॉर्च बंद मत करना|stop
फोन की आवाज कम मत करना|stop
माँ को फोन नहीं लग रहा|help
आवाज नहीं आ रही|help
मम्मी और पापा को मिलाओ|ask
माँ के भाई को फोन करो|ask
बड़े भाई को फोन करो|ask
माँ को मिलाओ|mother
पापा को कॉल करो|father
दीदी को फोन लगाओ|sister
भैया को फोन करो|brother
papa ko nahi mummy ko call karo|mother
bhai ko call mat karna|stop
mummy ko call nahi lag raha|help
बहन को फोन करो नहीं भाई को|brother
नहीं माँ को फोन करो|ask
मम्मी को नहीं पापा को भी नहीं|stop
माँ को फोन करके पापा को बुलाओ|ask
माँ का फोन आया था|ask
टॉर्च नहीं जल रही|help
पिताजी को फोन लगाओ|father""".splitlines()]
groups=['prototype','hindi','east','northwest','roman','mixed']
rr=[(group,r[0],r[i+1]) for i,group in enumerate(groups) for r in cases]+[('edge',k,t) for t,k in edge]
texts=[r[2] for r in rr]
assert len(set(texts))==len(texts)
v=P('../../V5').resolve()
sys.path.insert(0,str(v))
exec((v/'eval5.py').read_text(encoding='utf-8-sig').split(' _,_,cards')[0]+'\n return score')
score=evaluate(v/'m20/out')
pred,z=score([dict(text=t,context={}) for t in texts])
tok=tokenizers.Tokenizer.from_file(str(c/'tokenizer.json'))
tok.enable_padding(pad_id=1,pad_token='<pad>')
sess=ort.InferenceSession(str(c/'model_quint8_avx2.onnx'),providers=['CPUExecutionProvider'])
batch=tok.encode_batch(texts)
inputs={x.name:np.array([getattr(e,{'input_ids':'ids','token_type_ids':'type_ids','attention_mask':'attention_mask'}[x.name]) for e in batch],dtype=np.int64) for x in sess.get_inputs()}
emb=sess.run(None,inputs)[0]
mask=inputs['attention_mask'][:,:,None]
vec=(emb*mask).sum(1)/mask.sum(1)
vec/=np.linalg.norm(vec,axis=1,keepdims=True)
def near(a):return [cases[i][0] for i in (a@a[:9].T).argmax(1)]
outputs=[pred[0],near(z),near(vec)]
def norm(t):return ' '.join(unicodedata.normalize('NFC',t.lower()).split())
known={norm(x['text']) for x in rows}
known.update(norm(json.loads(l)['text']) for l in P('review-candidate.jsonl').open(encoding='utf-8-sig'))
results=[['set','expected','text','V5 head','V5 nearest','MiniLM nearest','guard','CP05 or MASSIVE match']]
for i,(group,k,t) in enumerate(rr):
 g=proposal(t)
 assert not g['execute']
 results.append([group,k,t,*[a[i] for a in outputs],g['result'] if group=='edge' else '',norm(t) in known])
table('results.csv',results)
for group in groups[1:]+['total','edge']:
 subset=[r for r in results[1:] if r[0]==group or group=='total' and r[0] in groups[1:]]
 print(group,len(subset),[sum(r[i]==r[1] for r in subset) for i in ([6] if group=='edge' else [3,4,5])],'matches',sum(r[-1] for r in subset))
print('guard misses',[i for i,r in enumerate(results) if r[0]=='edge' and r[6]!=r[1]])
print('deps',duckdb.__version__,np.__version__,ort.__version__,tokenizers.__version__)
print('brain',sha(v/'m20/out/brain.bin'))
