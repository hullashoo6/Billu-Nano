"""Offline CP11 audit. No source edits, split assignment or training permission."""
from pathlib import Path
import collections as C,json,re,hashlib,unicodedata,random
P=Path
here=P(__file__).resolve().parent
base=P.home()/'Billu-CP10-private-v04'
text=here.parents[1]/P('16 Audit/CP09-reflection-v07/Billu-CP09-v07-candidates.jsonl')
speech=base/'collection-10000/manifest.jsonl'
gold=P('02 Benchmarks/CP02-v0.4/gold.jsonl')
excluded=P('14 Training data/CP08-250K-v06/excluded-legacy-ids.json')
scores=base/'review-v06/independent-transcription.json'
def read(p):return p.read_text(encoding='utf-8-sig')
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def rows(p):
 with p.open(encoding='utf-8-sig') as f:
  for line in f:yield json.loads(line)
def norm(s):return ' '.join(re.sub(r'[^\w\u0900-\u097f ]',' ',unicodedata.normalize('NFKC',s).casefold()).split())
def canon(s):return ''.join(c for c in unicodedata.normalize('NFKC',s).casefold() if unicodedata.category(c)[0] in 'LMN')
class Links:
 def __init__(self):self.p={}
 def root(self,k):
  self.p.setdefault(k,k)
  while k!=self.p[k]:
   self.p[k]=self.p[self.p[k]];k=self.p[k]
  return k
 def join(self,a,b):
  a,b=self.root(a),self.root(b)
  self.p[max(a,b)]=min(a,b)
def validate(x):
 flags=[]
 u=x.get('inputs',{});l=x.get('labels',{});task=x.get('task')
 if x.get('execute') is not False or x.get('persist') is not False:flags.append('unsafe_flags')
 if x.get('review_status')!='pending_independent_review':flags.append('status')
 if not isinstance(u.get('history'),list) or not str(u.get('text') or '').strip():flags.append('inputs')
 if not x.get('split_group'):flags.append('group')
 if task=='dialogue':
  quiet=l.get('act') in ('silence','quiet') and l.get('gesture')=='quiet'
  reply=l.get('reply')
  if not l.get('act') or not l.get('gesture') or not isinstance(l.get('session_state'),dict) or not isinstance(reply,str) or (reply!='' if quiet else not reply.strip()):flags.append('dialogue')
 elif task=='routing':
  if not l.get('route') or not l.get('mode'):flags.append('routing')
  if 'arguments' in l and not isinstance(l['arguments'],dict):flags.append('arguments')
 else:flags.append('task')
 return flags
def main():
 assert __debug__
 hashes={p.name:sha(p) for p in (text,speech,gold,excluded,scores)}
 assert hashes[text.name]=='bb2f2293b93599dcb7b438b1acdcac17d30cf7ad96212c85560d0ecebb0d08b5'
 assert hashes[speech.name]=='89fad9010732aa9259a9ee82b36110e516de1d45459df25b7d80dbc7b305de43'
 out=base/'cp11-v02'
 out.mkdir(exist_ok=True)
 hold={canon(q['text']) for q in rows(gold)}
 banned=set(json.loads(read(excluded)))
 ids=set();uf=Links();first={};cross=set();freq=C.Counter();counts=C.Counter();errors=C.Counter();templates=C.Counter();acts=C.Counter()
 sample=C.defaultdict(list);routes={};conflict=set();rng=random.Random(1102)
 def put(f,x):f.write(json.dumps(x,ensure_ascii=False)+'\n')
 with (out/'script-proposals.jsonl').open('w',encoding='utf8') as patch,(out/'text-findings.jsonl').open('w',encoding='utf8') as f:
  for x in rows(text):
   k=x['id'];assert k and k not in ids
   ids.add(k);issues=validate(x);g=x['split_group'];s=x['inputs']['text'];t=norm(s);l=x['labels']
   freq[t]+=1;counts[x['task']]+=1
   if k in banned:issues.append('previously_excluded_id')
   if canon(s) in hold:issues.append('benchmark_normalized')
   if x['script']=='roman' and re.search('[ऀ-ॿ]',s) or x['script']=='devanagari' and re.search('[a-zA-Z]',s):issues.append('script_check')
   if 'script_check' in issues and re.search('[a-zA-Z]',s) and re.search('[ऀ-ॿ]',s):
    put(patch,dict(id=k,previous=x['script'],proposed='mixed',status='pending_review'))
   if issues:errors.update(issues);put(f,dict(id=k,check=issues))
   if t in first and first[t]!=g:cross.add(t)
   uf.join(first.setdefault(t,g),g)
   if x['task']=='dialogue':
    templates[norm(l['reply'])]+=1;acts[l['act']]+=1
   else:
    context=[x['inputs']['history'],x.get('legacy_metadata',{}).get('context')]
    key=hashlib.sha256(json.dumps([t,context],sort_keys=True).encode()).digest()
    if routes.setdefault(key,l['route'])!=l['route']:conflict.add(key)
   sample[x['task'],x['script']].append(k)
 roots=C.Counter();family={};bounded=C.Counter();orig=C.Counter();viol=0
 selected={k for group in sample.values() for k in rng.sample(group,min(len(group),40))}
 with (out/'family-map.jsonl').open('w',encoding='utf8') as f,(out/'blind-text.jsonl').open('w',encoding='utf8') as blind,(out/'routing-disagreements.jsonl').open('w',encoding='utf8') as review:
  for x in rows(text):
   g=x['split_group'];t=norm(x['inputs']['text']);root=uf.root(g);roots[root]+=1;orig[g]+=1
   if root!=uf.root(first[t]):viol+=1
   if t not in cross:bounded[g]+=1
   put(f,dict(id=x['id'],component=root,alternative_group=None if t in cross else g))
   if x['id'] in selected:put(blind,dict(id=x['id'],inputs=x['inputs']))
   if x['task']=='routing':
    context=[x['inputs']['history'],x.get('legacy_metadata',{}).get('context')]
    if hashlib.sha256(json.dumps([t,context],sort_keys=True).encode()).digest() in conflict:put(review,dict(id=x['id'],route=x['labels']['route']))
 assert not viol and len(ids)==250000
 ratings={i['pcm']:i['classification'] for i in json.loads(read(scores))}
 assert len(ratings)==1000
 seen=set();groups=C.Counter();missing=C.Counter();grades=C.Counter();speech_hits=0
 with (out/'audio-holds.jsonl').open('w',encoding='utf8') as f:
  for i in rows(speech):
   k=i['pcm_sha256'];assert k not in seen and i['training_cleared'] is False;seen.add(k)
   grade=ratings.get(k,'not_in_review');grades[grade]+=1
   reasons=[]
   for field in ['speaker_hint','household_code']:
    if not i.get(field):missing[field]+=1;reasons.append(field)
   if i.get('speaker_hint'):groups[i['source_key'][0],i['speaker_hint']]+=1
   if grade=='low_similarity':reasons.append('low_similarity')
   if canon(re.sub('<[^>]+>',' ',i['transcript'])) in hold:speech_hits+=1;reasons.append('benchmark_text')
   if reasons:put(f,dict(pcm=k,checks=reasons))
 assert len(seen)==10000
 report=dict(alternative_rows=sum(bounded.values()),alternative_largest=max(bounded.values()),hashes=hashes,tasks=counts,findings=errors,normalized_cross_groups=len(cross),affected_rows=sum(freq[t] for t in cross),original_groups=len(orig),components=len(roots),largest_component=max(roots.values()),largest_original=max(orig.values()),remaining_exact_group_violations=viol,route_disagreement_keys=len(conflict),dialogue_unique_replies=len(templates),top10_reply_rows=sum(n for _,n in templates.most_common(10)),acts=acts,blind_text=len(selected),speech_rows=len(seen),speech_missing=missing,speaker_labels=len(groups),speech_benchmark_hits=speech_hits,transcription=grades,training_clearance=False)
 (here/'report.json').write_text(json.dumps(report,indent=2,sort_keys=True))
 del report['hashes'],report['acts']
 print(report)
if __name__=='__main__':main()