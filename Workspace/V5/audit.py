from model import *
t,v,c,b,n,e=read('data.xz')
old=len(t);held={norm(r[0]) for rr in [v,n,*b.values()] for r in rr}
def stat(t):
 z=collections.defaultdict(set)
 for r in t:z[norm(r[0]),json.dumps(r[2],sort_keys=True)].add(r[1])
 return dict(rows=len(t),unique_words=len(set(w for r in t for w in r[0].split())),distinct_inputs=len(z),conflicts=sum(len(l)>1 for l in z.values()),held_overlap=sum(norm(r[0]) in held for r in t),labels=collections.Counter(r[1] for r in t),modes=collections.Counter(r[3] for r in t))
r={'before':stat(t)}
r['changes']=improve(t,held);r['after']=stat(t)
r['fresh_overlap']=[s for s in P('fresh.txt').read_text().splitlines() if norm(s.split('|')[1]) in {norm(t1[0]) for t1 in t}]
P('audit.json').write_text(json.dumps(r,ensure_ascii=False,indent=1))
P('v5_projection.jsonl').write_text(''.join(json.dumps(dict(zip(('text','label','context','mode','relation','direction','capability','negative','steps'),row)),ensure_ascii=False)+'\n' for row in t))
print(r['changes'],r['fresh_overlap'],[{k:v for k,v in r[i].items() if type(v)==int} for i in ['before','after']])
