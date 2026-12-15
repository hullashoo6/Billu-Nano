from final9 import *
import ast,urllib.request as u,re
p=b/'17 External resources/CP06-v04-local'
p.mkdir(exist_ok=True,parents=True)
m=json.loads(read(q/'CP06-v03/gooftagoo.json'))
x=m['files'][0]
raw=u.urlopen(m['base']+x['rfilename'],timeout=100).read()
assert hashlib.sha256(raw).hexdigest()==x['lfs']['sha256']
existing=[json.loads(l) for l in read(p.parent/'CP06-v03-local/dialogue-review.jsonl').splitlines()]
prior={r['row0'] for r in existing}
seen={json.dumps(r['turns'],sort_keys=True) for r in existing}
out=[]
import io
for i,row in enumerate(csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))):
 if i in prior:continue
 s=row['conversation']
 if len(s)>6500 or not re.search('[ऀ-ॿ]',s):continue
 try:turns=ast.literal_eval(s)
 except Exception:continue
 if len(turns)<2 or not all(type(t)==dict and set(t)=={'user','assistant'} for t in turns):continue
 if re.search(r'@|https?:|[0-9०-९]{4}|phone number|पासवर्ड|ईमेल|password|<[^>]+>',s,re.I):continue
 sig=json.dumps(turns,sort_keys=True)
 if sig in seen:continue
 seen.add(sig)
 out.append(dict(row0=i,turns=turns,execute=False,training=False))
assert not prior.intersection(r['row0'] for r in out)
dest=p/'conversation-review.jsonl'
put(dest,''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in out))
shutil.copy2(q/'CP06-v03/Apache-2.0.txt',p/'Apache-2.0.txt')
put(p/'NOTICE.md','Tensoic/gooftagoo, '+m['base']+'data.csv under Apache 2.0. Subset reformatted to JSONL. Local review only. Check mixed sources and privacy before training. No eligibility for device execution.')
report=dict(upstream=m,records=len(out),turnPairs=sum(len(r['turns']) for r in out),sha256=sha(dest),indices=[r['row0'] for r in out])
put(q/'dialogue14.json',json.dumps(report,indent=1))
print(len(out),report['turnPairs'])
