from pathlib import Path as P
import json,hashlib,csv,collections as C,wave,unicodedata as U,re,sys,os,io
here=P(__file__).resolve().parent
b=here.parents[1]
root=P.home()/'Billu-CP10-private-v04'
out=root/'h038-private'
out.mkdir(exist_ok=True)
gold=b/'02 Benchmarks/CP02-v0.4'
func=b/'14 Training data/CP08-250K-v06/Billu-CP08-250000.jsonl'
dialog=b/'16 Audit/CP09-reflection-v07/Billu-CP09-v07-candidates.jsonl'
audio=root/'collection-10000'
def read(p):return p.read_text(encoding='utf-8-sig')
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def j(p):return json.loads(read(p))
def stream(p):
 with p.open(encoding='utf-8-sig') as f:
  for s in f:yield json.loads(s)
def table(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf8')
def emit(f,v):f.write(json.dumps(v,ensure_ascii=False)+'\n')
def key(s):return hashlib.sha256(s.encode()).hexdigest()
def norm(s):
 s=U.normalize('NFKC',s).casefold()
 return ' '.join(''.join(c if U.category(c)[0] in 'LMN' else ' ' for c in s).split())
def shape(s):
 s=re.sub(r'\d+','num',norm(s))
 s=re.sub(r'^(?:(?:बिल्लू|बिल्‍लू|billu|bilu|please|प्लीज|ज़रा|जरा|अरे|hey|zara) )+','',s)
 aliases={'phn':'phone','fon':'phone','फोन':'phone','फ़ोन':'phone','call':'कॉल','karo':'करो','krdo':'करदो','kardo':'करदो','kr':'कर','nhi':'नहीं','nahi':'नहीं','mat':'मत','awaz':'आवाज','aawaz':'आवाज','आवाज़':'आवाज','msg':'message','मैसेज':'message','bhejo':'भेजो','kholo':'खोलो','mujhe':'मुझे','kya':'क्या','hai':'है','btao':'बताओ','batao':'बताओ'}
 return ''.join(aliases.get(w,w) for w in s.split()).replace('कीजिए','करो').replace('करदीजिए','करदो')
def bucket(g):
 v=int(key('H038-groups|'+g)[:8],16)%100
 return 'A' if v<80 else 'B' if v<90 else 'C'
def text_audit():
 assert digest(func)=='ce229e962f0561bb4e5c0777a1630cf638a7361dd0219dba50fc11167f0ac9e9'
 assert digest(dialog)=='bb2f2293b93599dcb7b438b1acdcac17d30cf7ad96212c85560d0ecebb0d08b5'
 assert digest(gold/'gold.jsonl')==read(gold/'GOLD.sha256').split()[0]
 G=list(stream(gold/'gold.jsonl'));D=table(gold/'prior/device.csv');R=table(gold/'recording_slots.csv')
 assert len(G)==len({x['id'] for x in G})==50000 and len(D)==len({x['ID'] for x in D})==500 and len(R)==len({x['slot'] for x in R})==5000
 assert all(x['status']=='UNRUN' for x in D) and all(x['state']=='UNRECORDED' for x in R)
 fam={(x['section'],x['family']) for x in table(gold/'family_audit.csv') if x['excluded']=='1'}
 goldshape={shape(x['text']) for x in G}
 devices={shape(x['request']) for x in D}
 seen={};amb=set();counts=C.Counter();source=C.Counter();ids={};struct=set();changed=set();conflicts=set();route={};examples={}
 banned=set(j(func.parent/'excluded-legacy-ids.json'))
 for x in stream(func):
  i=x['id'];assert i not in ids and i not in banned and x['execute'] is False and x['persist'] is False
  ids[i]=key(json.dumps(x['inputs'],sort_keys=True))
  source[x['task']]+=1
 assert len(ids)==250000
 print('CP08',source,flush=True)
 bad={x['id'] for x in stream(root/'cp11-v02/text-findings.jsonl')}
 for x in stream(dialog):
  i=x['id'];g=x['split_group'];t=x['inputs']['text'];a=shape(t)
  if ids.pop(i)!=key(json.dumps(x['inputs'],sort_keys=True)):changed.add(i)
  if seen.setdefault(a,g)!=g:amb.add(a)
  struct.add(a)
  if x['task']=='routing':
   k=key(json.dumps([norm(t),x['inputs']['history'],x.get('legacy_metadata',{}).get('context')],sort_keys=True))
   if route.setdefault(k,x['labels']['route'])!=x['labels']['route']:conflicts.add(k)
 assert not ids
 merged=fam|{(x['section'],x['family']) for x in G if shape(x['text']) in struct}
 with (out/'benchmark.jsonl').open('w',encoding='utf8') as fp:
  for x in G:emit(fp,dict(id=x['id'],family_hold=(x['section'],x['family']) in merged,release=False))
 with (out/'device-blind.jsonl').open('w',encoding='utf8') as fp:
  for x in D:emit(fp,{k:x[k] for k in ['ID','request','setup','entry','condition']})
 split=C.Counter();assigned={};queues=C.Counter()
 with (out/'review-groups.jsonl').open('w',encoding='utf8') as dest,(out/'text-blind.jsonl').open('w',encoding='utf8') as queue:
  for x in stream(dialog):
   i=x['id'];u=x['inputs'];a=shape(u['text']);g=x['split_group'];why=[]
   if a in amb:why.append('cross_group')
   if a in goldshape:why.append('gold_shape')
   if a in devices:why.append('device_shape')
   if i in bad:why.append('previous_finding')
   if i in changed:why.append('input_change')
   if x.get('legacy_metadata',{}).get('context'):why.append('context_rebuild')
   if x['task']=='routing' and key(json.dumps([norm(u['text']),u['history'],x.get('legacy_metadata',{}).get('context')],sort_keys=True)) in conflicts:why.append('route_disagreement')
   if not a:why.append('empty_shape')
   counts.update(why);group=None if why else bucket(g)
   if group:assert assigned.setdefault(a,group)==group
   split[group or 'hold']+=1
   emit(dest,dict(id=i,reasons=why,review_fold=group,approved=False))
   tag=(x['task'],x['script'],why[0] if why else 'clean')
   queues[tag]+=1
   if queues[tag]<=25:emit(queue,dict(id=i,inputs=u))
 assert sum(split.values())==250000
 report=dict(cp08_source_tasks=source,ids_matched=250000,input_changes=len(changed),review_only=split,hold_reasons=counts,route_conflict_keys=len(conflicts),cross_shapes=len(amb),distinct_shapes=len(struct),cp02_prior_hold=sum((x['section'],x['family']) in fam for x in G),cp02_union_hold=sum((x['section'],x['family']) in merged for x in G),cp02_shape_hits=sum(shape(x['text']) in struct for x in G),device_shape_hits=sum(shape(x['request']) in struct for x in D),blind_text=sum(min(v,25) for v in queues.values()),cp02_slots=len(R),cp02_device=len(D),release_eligible=0)
 write(here/'text-report.json',report);print(report)
def speech_audit():
 import numpy as np
 manifest=audio/'manifest.jsonl'
 assert digest(manifest)=='89fad9010732aa9259a9ee82b36110e516de1d45459df25b7d80dbc7b305de43'
 rows=list(stream(manifest));assert len(rows)==len({x['pcm_sha256'] for x in rows})==10000
 sources=j(audio/'report.json')['sources']
 verified={k:digest(root/(k+'.parquet'))==v['sha256'] for k,v in sources.items()}
 old={x['pcm']:x['checks'] for x in stream(root/'cp11-v02/audio-holds.jsonl')}
 reserved=set(j(out/'reserved.json'))|{x['pcm_sha256'] for x in stream(root/'pilot-1000/manifest.jsonl')}
 sheet=table(audio/'blind-review.csv')
 assert len(sheet)==10000
 seen={};duplicate=set();flags=C.Counter();modes=C.Counter();q=[];fail=set()
 for x in rows:
  h=x['pcm_sha256'];assert x['training_cleared'] is False and x['review_status']=='QUARANTINE'
  try:
   with wave.open(str(audio/(h+'.wav')),'rb') as f:
    assert (f.getnchannels(),f.getframerate(),f.getsampwidth())==(1,16000,2)
    pcm=f.readframes(f.getnframes())
    assert hashlib.sha256(pcm).hexdigest()==h and abs(len(pcm)/32000-x['seconds'])<.001
   for k in range(0,len(pcm)-31999,16000):
    part=pcm[k:k+32000]
    if np.max(np.abs(np.frombuffer(part,'<i2').astype('i4')))<200:continue
    prev=seen.setdefault(hashlib.sha256(part).digest(),h)
    if prev!=h:duplicate.update([prev,h])
  except (AssertionError,OSError,wave.Error,EOFError):fail.add(h)
 with (out/'audio-decisions.jsonl').open('w',encoding='utf8') as fp:
  for x in rows:
   h=x['pcm_sha256'];why=list(old.get(h,[]))+['training_authority_unverified','speaker_unverified','independent_review_pending','directed_speech_unverified']
   if not verified[x['source_key']]:why.append('source_hash')
   if h in fail:why.append('pcm_failure')
   if h in duplicate:why.append('shared_second')
   if h in reserved:why.append('diagnostic_exposure')
   flags.update(why);modes[x['source_key'][0]]+=1
   emit(fp,dict(id=h,reasons=why,approved=False))
   q.append((0 if h in duplicate else 1 if 'low_similarity' in why else 2,h))
 write(out/'listen.json',[h for _,h in sorted(q) if h not in fail])
 report=dict(rows=len(rows),pcm_pass=len(rows)-len(fail),shards=verified,source_counts=modes,holds=flags,review_decisions=sum(bool(x['decision'].strip()) for x in sheet),eligible=0,approved=0,source_sha=digest(manifest))
 write(here/'speech-report.json',report);print(report)
if __name__=='__main__':
 assert __debug__
 if sys.argv[1]=='speech':speech_audit()
 else:text_audit()
