from backup import *
import lzma,csv
from collections import defaultdict,Counter
exec(P('historical.py').read_text(encoding='utf-8-sig').split('exposed=')[0])
groups=defaultdict(list)
for i,line in enumerate(lzma.open(n/'V5/bench.xz')):
 x=json.loads(line);groups[norm(x['text'])].append((i,x))
rows=[]
for g in groups.values():
 if len(g)<2:continue
 same=len({json.dumps(x['context'],sort_keys=True) for _,x in g})==1
 for i,x in g:rows.append((i,x['label'],int(same),x['group']))
with open('benchmark-review.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['zero_based_row','label','same_context','group']);w.writerows(rows)
print('repeated rows',len(rows),'same context rows',sum(x[2] for x in rows),flush=True)
candidate=[json.loads(l) for l in (b/'14 Training data/CP03-v1.2/candidate.jsonl').open(encoding='utf8')]
ins=[x for x in candidate if x['source']=='instinct_synthetic']
other={norm(x['text']) for x in candidate if x['source']!='instinct_synthetic'}
summary=dict(rows=len(ins),unique=len({norm(x['text']) for x in ins}),shared_with_other_sources=len({norm(x['text']) for x in ins}&other),labels=len({x['label'] for x in ins}),families=len({x['family'] for x in ins}),same_context_bench_rows=sum(x[2] for x in rows))
print(summary)
P('instinct.json').write_text(json.dumps(summary,indent=2))
