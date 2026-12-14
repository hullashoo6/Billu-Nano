from pathlib import Path as P
from collections import Counter,defaultdict
import json,csv,lzma,hashlib,unicodedata,sys,re
b=P(sys.argv[1])
root=P.home()/'Billu-Nano'
out=P(__file__).parent
report={}
def norm(s):
 return ' '.join(''.join(' ' if unicodedata.category(c).startswith('P') else c for c in unicodedata.normalize('NFKC',s).casefold()).split())
def rows(f):
 with f.open(encoding='utf-8-sig') as src:
  for line in src:yield json.loads(line)
def desc(f):
 with f.open('rb') as src:return dict(bytes=f.stat().st_size,sha256=hashlib.file_digest(src,'sha256').hexdigest())
c=b/'14 Training data/CP03-v1.2/candidate.jsonl'
e=b/'02 Benchmarks/CP02-v0.4/inputs.jsonl'
refs=Counter(norm(x['text']) for x in rows(e))
report['exposed']=dict(**desc(e),rows=sum(refs.values()),unique=len(refs))
text=Counter();labels=Counter();family=Counter();words=Counter();groups=defaultdict(set);ids=defaultdict(list)
for x in rows(c):
 t=norm(x['text']);text[t]+=1
 key=(t,json.dumps(x['context'],sort_keys=True,ensure_ascii=False))
 groups[key].add((x['label'],x['mode'],str(x['execute'])))
 ids[key].append(x['id'])
 labels[x['label']]+=1;family[x['family']]+=1;words.update(t.split())
amb=[k for k in groups if len(groups[k])>1]
report['candidate']=dict(**desc(c),rows=sum(text.values()),unique=len(text),duplicate_surplus=sum(text.values())-len(text),same_context_groups=len(groups),conflicting_groups=len(amb),affected_rows=sum(len(ids[k]) for k in amb),vocabulary=len(words),singletons=sum(n==1 for n in words.values()),labels=len(labels),largest_label=labels.most_common(1),families=len(family),largest_family=family.most_common(1),overlap_strings=len(text.keys()&refs.keys()),overlap_rows=sum(text[t] for t in refs))
with (out/'review.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['group','candidate_row_id'])
 for i,k in enumerate(amb):
  for rid in ids[k]:w.writerow([i,rid])
for ver in ('V5','V6'):
 d=root/ver
 for f in sorted(d.glob('m*/**/*.bin')):
  report[str(f.relative_to(root))]=desc(f)
for f in [root/'V5/data.xz',root/'V5/bench.xz',root/'V6/commands.jsonl',root/'train.json']:
 if not f.exists():continue
 item=report[str(f.relative_to(root))]=desc(f)
 if f.suffix=='.xz':
  with lzma.open(f) as src:
   first=json.loads(next(src))
   second=next(src,None)
   if second is not None:
    item['jsonl_rows']=2+sum(1 for line in src if json.loads(line) is not None)
    json.loads(second)
    continue
   data=first
  item['top_count']=len(data)
  if isinstance(data,list) and len(data)<20:item['part_lengths']=[len(x) for x in data if hasattr(x,'__len__')]
  del data
 elif f.suffix=='.jsonl':item['rows']=sum(1 for _ in rows(f))
 else:item['top_count']=len(json.loads(f.read_bytes()))
(out/'audit.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(report['candidate'])
