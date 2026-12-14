from model import *
def rows(f):return [json.loads(l) for l in open(f+'.jsonl',encoding='utf8')]
real={(lang,split):rows(lang+split) for lang in ['hi_in','mr_in','pa_in'] for split in ['train','test']}
test={norm(x[4]) for (lang,s),rr in real.items() if s=='test' for x in rr}
test.update(norm(x[4]) for x in rows('spoken'))
test.update(norm(l.split('\t')[4]) for f in ['phone20.txt','limited20.txt'] for l in open(f,encoding='utf8') if l.startswith('AUDIO'))
test.update(norm(json.loads(l)['text']) for l in lzma.open('bench.xz','rt',encoding='utf8'))
test.update(norm(x[1]) for x in json.loads(P('external.json').read_text()))
d=[json.loads(l) for l in lzma.open('training.jsonl.xz','rt',encoding='utf8')]
rng=random.Random(643);rng.shuffle(d);seen=set(test);seen.add('')
speech=[];clean=[]
def add(group,t,k,src):
 if norm(t) in seen or len(t)>160:return
 seen.add(norm(t));group.append([src,t,k])
for (lang,s),rr in real.items():
 if s=='train':
  for x in rr:add(speech,x[4],'NO_ACTION',lang)
for k,ref,speed,dur,t in rows('commands'):add(speech,t,k,'synth')
for r in d:
 if not r[2] and r[1]!='COMPOUND':add(clean,r[0],r[1],'text')
 if len(clean)==2200:break
print(len(clean),collections.Counter(x[0] for x in speech))
P('guarddata.json').write_text(json.dumps(dict(speech=speech,clean=clean),ensure_ascii=False))
