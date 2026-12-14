from backup import *
import unicodedata,lzma,collections,base64,zlib,runpy,csv
from collections import Counter,defaultdict
b=P(os.environ['BILLU_DESKTOP']) if 'BILLU_DESKTOP' in os.environ else P.home()/'OneDrive/Desktop/Billu'
def norm(t):
 return ' '.join(''.join(' ' if unicodedata.category(c).startswith('P') else c for c in unicodedata.normalize('NFKC',t).casefold()).replace('़','').split())
def read(f):return json.loads(f.read_bytes())
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
probes={'FLASHLIGHT_ON':['बत्ती जला दो','लाइट चालू कर','जरा उजाला कर दे','अंधेरा है रोशनी चाहिए'],'CALL_CONTACT':['बेटे को फोन करो','बेटे से बात करनी है','अम्मा से बात करा दे','घर वाली को मिला दे'],'VOLUME_DOWN':['अवाज कम कर','आवाज़ थोड़ी धीमी कर','बहुत तेज बज रहा है'],'CALENDAR_DAY':['चौदह दिसंबर दो हजार छब्बीस को कौन सा दिन है','बीस दिसंबर दो हजार छब्बीस को कौन सा दिन है'],'BATTERY_LEVEL':['बैटरी कितनी बची है','फोन कितना चार्ज है'],'MATH':['सात और पाँच कितने होते हैं','सात में पांच जोड़ो']}
def signature(t):
 for src,rep in [('रोशनी','light'),('बत्ती','light'),('लाइट','light'),('टॉर्च','light'),('torch','light'),('आवाज','sound'),('अवाज','sound'),('वॉल्यूम','sound'),('फोन','call'),('कॉल','call'),('जला दो','on'),('चालू करो','on'),('चालू कर','on'),('बंद करो','off'),('बन्द करो','off'),('पाँच','पांच'),('कितना','कितनी'),('धीमी','कम')]:
  t=(' '+t+' ').replace(' '+src+' ',' '+rep+' ').strip()
 return ' '.join(x for x in t.split() if x not in {'जरा','कृपया','प्लीज','please','भाई'})
exposed={norm(json.loads(l)['text']) for l in (b/'02 Benchmarks/CP02-v0.4/inputs.jsonl').open(encoding='utf-8-sig')}
report={};covers={};review=[]
def audit(name,data,val,src):
 count=Counter();labels=Counter();plans=defaultdict(set);sem=defaultdict(set);seen=set()
 for i,row in enumerate(data):
  t=norm(row[0]);k=row[1];ctx=json.dumps(row[2] if len(row)>2 else {},sort_keys=True,ensure_ascii=False)
  count[t]+=1;labels[k]+=1;plans[t,ctx].add(k);sem[signature(t),ctx].add((t,k))
 hold={norm(r[0]) for r in val}
 groups=[v for v in sem.values() if len({t for t,k in v})>1]
 mixed=[v for v in groups if len({k for t,k in v})>1]
 report[name]=dict(source=str(src.relative_to(n if src.is_relative_to(n) else b)),sha256=sha(src),rows=len(data),distinct=len(count),labels=len(labels),top=labels.most_common(4),exact_conflicting_inputs=sum(len(v)>1 for v in plans.values()),validation=len(val),validation_overlap_strings=len(hold&count.keys()),exposed_overlap_strings=len(exposed&count.keys()),paraphrase_groups=len(groups),mixed_groups=len(mixed))
 keys=Counter(signature(t) for t in count)
 covers[name]=[(count[norm(q)],keys[signature(norm(q))]) for k,qs in probes.items() for q in qs]
 print(name,len(data),len(count),len(groups),len(mixed),flush=True)
for version in ('E01','E02'):
 f=n/version/'train.json';audit(version,read(f),read(f.parent/'validation.json'),f)
f=n/'dynamic3/experiment.py'
data,val,_,_=json.loads(zlib.decompress(base64.b64decode(re.search("b64decode\\('([^']+)'",f.read_text(encoding='utf8'))[1])))
audit('V3',data,val,f)
f=n/'nano4/data/data.xz'
data,val,*_=json.loads(lzma.decompress(f.read_bytes()))
audit('V4',data,val,f)
for v in ('V5','V6'):
 f=n/v/'model.py'
 ns=runpy.run_path(str(f))
 data,val,*_=ns['prep'](n/'V5/data.xz')
 audit(v,data,val,f)
f=b/'14 Training data/CP03-v1.2/candidate.jsonl'
cand=[json.loads(l) for l in f.open(encoding='utf8')]
audit('candidate',[[x['text'],x['label'],x['context']] for x in cand],[],f)
groups=defaultdict(list)
for x in cand:groups[signature(norm(x['text'])),json.dumps(x['context'],sort_keys=True)].append(x)
with open('clusters.csv','w',newline='',encoding='utf8') as dst:
 wr=csv.writer(dst);wr.writerow(['cluster','row_id','label','mixed'])
 for i,v in enumerate(groups.values()):
  if len({norm(x['text']) for x in v})>1:
   for x in v:wr.writerow([i,x['id'],x['label'],int(len({r['label'] for r in v})>1)])
with open('coverage.csv','w',newline='',encoding='utf-8-sig') as dst:
 wr=csv.writer(dst);wr.writerow(['goal','utterance']+list(covers)+['candidate_alias_strings'])
 for i,(k,q) in enumerate((k,q) for k,qs in probes.items() for q in qs):wr.writerow([k,q]+[covers[v][i][0] for v in covers]+[covers['candidate'][i][1]])
P('history.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print('missing',sum(x[0]==0 for x in covers['candidate']))

