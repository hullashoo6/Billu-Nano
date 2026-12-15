from pathlib import Path as P
import csv,json,sys,collections,hashlib,random,unicodedata,re,zipfile
B=P('14 Training data');D=P(__file__).parent;O=B/'CP08-250K-v06';O.mkdir(exist_ok=True)
sys.path.insert(0,str(B/'CP08-v05'))
from build import inventory,lines,sha,read,put,check,masks,canon,norm,digest,matrix
cp=B/'CP03-v1.2/candidate.jsonl';first=B/'CP08-100K-v05/Billu-CP08-100000.jsonl'
def clean(t):return ' '.join(unicodedata.normalize('NFKC',t).casefold().split())
def key(r):
 x=r['inputs']
 return digest(json.dumps([clean(z['user']) for z in x['history']]+[clean(x['text'])],ensure_ascii=False))
def convert(v):
 c=v['context'];h=c.get('recent',[])
 obs={k:w for k,w in c.items() if k!='recent'}
 x={'text':v['text'],'history':h}
 y={'route':v['label'],'mode':v['mode'],'capability':v['capability'],'arguments':v['slots']}
 for f in ['say','target']:
  if f in v:y[f]=v[f]
 return dict(id=v['id'],source='CP03-v1.2/'+v['source'],task='routing',track='legacy',script=v['script'],locale_hint='unspecified',split_group='legacy/'+v['family'],inputs=x,labels=y,execute=False,persist=False,review_status='pending_independent_review',legacy_metadata={'context':obs,'session':v.get('session'),'turn':v.get('turn'),'group':v['group']})
def score(texts,ref,title):
 ids={};X,w=matrix(sorted(ref),ids);T=X.T.tocsr()
 cache=O/(title+'-screen.json');ver=digest('\n'.join(sorted(ref)))
 scores={}
 if cache.exists():
  z=json.loads(read(cache))
  if z['version']==ver:scores=z['scores']
 scores_needed=sorted(t for t in set(texts) if digest(t) not in scores)
 print('screen',title,len(scores_needed),flush=True)
 for j in range(0,len(scores_needed),128):
  part=scores_needed[j:j+128];Q,_=matrix(part,ids,w)
  for t,v in zip(part,(Q@T).max(axis=1).toarray().ravel()):scores[digest(t)]=float(v)
  if j%16384==0:put(cache,dict(version=ver,scores=scores));print('screened',j,flush=True)
 put(cache,dict(version=ver,scores=scores))
 return scores
def audit():
 check(sha(cp)=='50057666f8925da7fbb04ab968c16406331e016e22259d25e6bf0d0b05099dda')
 check(sha(first)==json.loads(read(B/'CP08-v05/artifacts.json'))[first.name])
 base=set();base_text=set();ids=set()
 for r in lines(first):base.add(key(r));base_text.add(clean(r['inputs']['text']));ids.add(r['id'])
 check(len(base)==len(ids)==100000)
 overlap=collections.Counter();seen=set();raw=set()
 for v in lines(cp):
  k=key(convert(v));raw.add(k);overlap['rows_matching_input']+=k in base;overlap['rows_matching_final_text']+=clean(v['text']) in base_text;overlap['same_id']+=v['id'] in ids
  if k in base:seen.add(k)
 print('raw',len(raw),len(raw|base),len(seen),overlap,flush=True)
 ref,old,blocked=inventory()
 idx={k for t in ref for k in masks(t)}
 removed={};problem=set();texts=set();known=base.copy()
 for v in lines(cp):
  i=v['id'];r=convert(v);k=key(r);t=norm(v['text'])
  check(v['execute'] is False)
  if i in blocked:reason='prior_hold'
  elif k in base or i in ids:reason='overlap_100k'
  elif not t or t in ref:reason='reference'
  elif any(j in idx for j in masks(t)):reason='token'
  elif k in known:reason='same_visible_input'
  else:
   known.add(k);texts.add(t);continue
  removed[i]=reason
  if v.get('session'):problem.add(v['session'])
 print('initial holds',collections.Counter(removed.values()),flush=True)
 scores=score(texts,ref,'legacy')
 for v in lines(cp):
  if v['id'] not in removed and scores[digest(norm(v['text']))]>=.85:
   removed[v['id']]='cosine'
   if v.get('session'):problem.add(v['session'])
 kept=collections.Counter()
 with (O/'legacy.jsonl').open('w',encoding='utf8',newline='\n') as f:
  for v in lines(cp):
   if v.get('session') in problem:removed.setdefault(v['id'],'linked_session')
   if v['id'] in removed:continue
   r=convert(v);print(json.dumps(r,ensure_ascii=False),file=f);kept[v['source']]+=1
 n=sum(kept.values());check(n+len(removed)==116430)
 put(O/'legacy-holds.json',removed)
 report=dict(original=116430,previous=100000,legacy_unique_inputs=len(raw),common_unique_inputs=len(seen),raw_union=len(raw|base),overlap=overlap,legacy_kept=n,by_source=kept,exclusions=collections.Counter(removed.values()),needed=150000-n)
 put(D/'merge.json',report);print(report)
if __name__=='__main__':audit()