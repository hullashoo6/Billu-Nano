from backup import *
from collections import Counter,defaultdict
import csv,lzma,unicodedata
b=P.home()/'OneDrive/Desktop/Billu'
exec(P('historical.py').read_text(encoding='utf-8-sig').split('exposed=')[0])
bench=[json.loads(l) for l in lzma.open(n/'V5/bench.xz')]
field=list(csv.DictReader((b/'01 Requirements/Billu-Field-66.csv').open(encoding='utf-8-sig')))
assert len(field)==66 and len(bench)==20000
r={'owner_index_count':len(field),'bench':len(bench),'bench_groups':Counter(x['group'] for x in bench)}
def shape(t):
 s=signature(norm(t))
 s=re.sub(r'\d+','<N>',s)
 return ' '.join('REL' if x in 'बेटे बेटे माँ मम्मी पापा भाई बहन दादी दीदी अम्मा मां पिताजी बाबा भैया'.split() else x for x in s.split())
q=Counter(norm(x['text']) for x in bench)
templates=Counter(shape(x['text']) for x in bench)
r['bench_unique']=len(q)
r['bench_repeats']=len(bench)-len(q)
r['bench_label_collisions']=sum(len(v)>1 for v in (lambda dd:dd.values())({k:{j['label'] for j in vs} for k,vs in __import__('itertools').groupby(sorted(bench,key=lambda x:norm(x['text'])),lambda x:norm(x['text']))}))
for v in ('V4','V5','V6','candidate'):
 if v=='candidate':
  rows=[json.loads(l) for l in (b/'14 Training data/CP03-v1.2/candidate.jsonl').open(encoding='utf-8-sig')]
  raw=[(x['text'],x['label'],x['context'],[x['mode'],x['slots'],x['execute']]) for x in rows]
  r['candidate_sources']=Counter(x['source'] for x in rows)
  r['candidate_scripts']=Counter(x['script'] for x in rows)
  r['candidate_id_collisions']=len(rows)-len({x['id'] for x in rows})
  r['candidate_empty']=sum(not x['text'].strip() for x in rows)
  r['source_mentions_instinct']=sum('instinct' in str(x['source']).lower() for x in rows)
  r['mixed_review']=[(x['id'],x['text'],x['label'],x['mode']) for x in rows if x['id'] in ('98182edcc6a8b901','c22252b61b6033e8')]
 else:
  if v=='V4':data=json.loads(lzma.open(n/'nano4/data/data.xz').read())[0]
  else:
   ns=runpy.run_path(str(n/v/'model.py'));data,val,cards,base,novel,extra=ns['read'](n/'V5/data.xz')
   held={ns['norm'](row[0]) for rr in [val,novel,*base.values()] for row in rr}
   audit=ns['improve'](data,held)
   if v=='V6':ns['expand'](data,held,audit)
   r[v+'_adjustments']=audit
  raw=[(x[0],x[1],x[2],x[3:]) for x in data]
 buckets=defaultdict(set);lex=Counter();counts=Counter();word=Counter()
 for text,k,ctx,plan in raw:
  key=norm(text);lex[key]+=1;word.update(key.split());counts[k]+=1
  buckets[key,json.dumps(ctx,sort_keys=True)].add(json.dumps([k,plan],sort_keys=True))
 r[v]=dict(rows=len(raw),vocabulary=len(word),singleton_words=sum(x==1 for x in word.values()),labels_below_20=sum(x<20 for x in counts.values()),min_rows=min(counts.values()),max_rows=max(counts.values()),full_target_conflicts=sum(len(s)>1 for s in buckets.values()),bench_exact_strings=len(q.keys()&lex.keys()),bench_template_strings=sum(shape(t) in templates for t in lex),template_count=len({shape(t) for t in lex}))
 del raw,buckets
P('lineage.json').write_text(json.dumps(r,indent=2,ensure_ascii=False),encoding='utf8')
print([r[v] for v in ('V4','V5','V6','candidate')])
