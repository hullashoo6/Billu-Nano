from pathlib import Path as P
import sys,json,hashlib,csv,collections,unicodedata,re,itertools
C=collections.Counter
def check(x):
    if not x:raise ValueError('CP08 gate failed')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return p.read_text(encoding='utf-8-sig')
def write(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n',encoding='utf8')
def rows(p):
    with p.open(encoding='utf-8-sig') as f:yield from map(json.loads,f)
def canon(s):
    return ' '.join(''.join(' ' if unicodedata.category(c)[0] in 'PS' else c for c in unicodedata.normalize('NFKC',s).casefold()).split())
def masks(t):
    w=unicodedata.normalize('NFC',t).casefold().split()
    if len(w)>=4:
        for i in range(len(w)):yield (i,tuple(w[:i]+w[i+1:]))

def scan(root,out):
    tr=root/'14 Training data/CP03-v1.2';d=tr.parent/'CP07-v1.1'
    ev=root/'02 Benchmarks/CP02-v0.4'
    cand=tr/'candidate.jsonl'
    pins=json.loads(read(d/'baseline.json'))['sha256']
    for p in [cand,ev/'inputs.jsonl',ev/'gold.jsonl']:check(sha(p)==pins[p.name])
    expected={x[0] for x in json.loads(read(d/'review.json'))}
    check(len(expected)==147)
    index=collections.defaultdict(list); exact=collections.defaultdict(list)
    for r in rows(ev/'inputs.jsonl'):
        exact[canon(r['text'])].append(r['id'])
        for k in masks(r['text']):index[k].append(r['id'])
    links=collections.defaultdict(set);blocked=set();sessions=set();counts=C();sources=C();extra=set()
    for r in rows(cand):
        sources[r['source']]+=1
        ids=set(i for k in masks(r['text']) for i in index.get(k,()))
        for i in ids:links[i].add(r['id'])
        if canon(r['text']) in exact:extra.add(r['id'])
        if ids or r['id'] in extra:
            blocked.add(r['id']);counts[r['source']]+=1
            if r.get('session'):sessions.add(r['session'])
    check(set(links)==expected)
    direct=len(blocked)
    for r in rows(cand):
        if r.get('session') in sessions:blocked.add(r['id'])
    write(out/'decisions.json',{k:sorted(v) for k,v in links.items()})
    write(out/'excluded.json',sorted(blocked))
    residual=0
    for r in rows(cand):
        if r['id'] not in blocked:
            residual+=int(canon(r['text']) in exact or any(k in index for k in masks(r['text'])))
    check(residual==0)
    result=dict(evaluation_ids=len(links),pairs=sum(map(len,links.values())),direct=direct,additional_normalized_matches=len(extra),sessions=len(sessions),excluded=len(blocked),residual=residual,affected_sources=dict(counts),sources=dict(sources),pins=pins)
    write(out/'overlap.json',result);print(result)
if __name__=='__main__':scan(P(sys.argv[1]),P(__file__).parent)