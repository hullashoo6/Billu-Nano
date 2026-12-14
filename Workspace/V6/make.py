from pathlib import Path as P
import json,hashlib
s=P('../V5/model.py').read_text().replace('def prep(blob):',P('augment.py').read_text()+'\ndef prep(blob):').replace('audit=improve(data,held)','audit=improve(data,held);expand(data,held,audit)').replace('  if i:o.append','  if i==0:o.append("first:"+x)\n  if i==len(a)-1:o.append("last:"+x)\n  if i:o.append').replace('H=96','H=128').replace('version=5','version=6').replace('[1,.5,.23','[1,.85,.23').replace(' wt/=wt.mean()',""" for key in ['STOP_CANCEL','NO_ACTION','UNKNOWN']:wt[classes[0].index(key)]*=2.1
 wt/=wt.mean()""")
ns={'__name__':'x'}
exec(s.replace('EXCLUDE','[]'),ns)
norm=ns['norm']
held={norm(json.loads(l)['text']) for l in open('../V5/benchmark.jsonl')}
held.update(norm(l.split('|')[1]) for l in open('fresh.txt'))
for l in open('../V5/phone20.txt'):
 if l.startswith('AUDIO'):held.update(norm(l.split('\t')[i]) for i in [1,4])
d,*_=ns['read']('data.xz');ns['improve'](d,set());base={norm(x[0]) for x in d}
print('inherited',len(held&base))
a=ns['prep']('data.xz')[0]
excluded=held-base
block=sorted({hashlib.sha256(norm(x[0]).encode()).hexdigest()[:16] for x in a if norm(x[0]) in excluded})
print('block',len(block));P('model.py').write_text(s.replace('EXCLUDE',repr(block)))
