from prepare import *
import shutil,random
assert __debug__
old,excluded,gold=load_exclusions()
keys=['v12','v29','m0']
metadata={}
scanned={}
pools=collections.defaultdict(lambda:collections.defaultdict(list))
for k in keys:
 metadata[k]=json.loads((root/(k+'.json')).read_text())
 assert digest(root/(k+'.parquet'))==metadata[k]['sha256']
 scanned[k]=json.loads((root/k/'stats.json').read_text())
 for i in rows(root/k/'index.jsonl'):
  if any(re.search('talk|speaker|person|speech|voice|pii|name|address|phone|redact|unintelligible',t) for t in i['tags']):continue
  if k=='m0':kind='hinglish_lecture'
  elif not i['state']:continue
  elif i['noise_tag']:kind='hindi_noise_tag'
  elif not i['tags'] or set(i['tags'])<= {'pause','/pause'}:kind='hindi_no_noise_tag'
  else:continue
  group=i['state'] or i['speaker_hint']
  i['bucket']=kind
  pools[kind][group].append(i)
rng=random.Random(1032)
chosen=[]
for kind,quota in [('hindi_noise_tag',300),('hindi_no_noise_tag',400),('hinglish_lecture',300)]:
 groups=pools[kind]
 for x in groups.values():rng.shuffle(x)
 while quota:
  prior=quota
  for g in sorted(groups):
   while groups[g] and quota:
    i=groups[g].pop()
    tid=norm(re.sub('<[^>]+>',' ',i['transcript']))
    sig=i['pcm_sha256']
    if tid in excluded or sig in old:continue
    old.add(sig);excluded.add(tid);chosen.append(i);quota-=1;break
  if prior==quota:raise ValueError((kind,quota))
rng.shuffle(chosen)
out=root/'pilot-1000'
out.mkdir(exist_ok=False)
assert len(chosen)==1000
with (out/'manifest.jsonl').open('w',encoding='utf8') as f:
 for i in chosen:
  name=i['pcm_sha256']+'.wav'
  shutil.copyfile(root/i['source_key']/name,out/name)
  x,sr=sf.read(out/name,dtype='int16')
  assert x.ndim==1 and sr==16000 and sha(x.astype('<i2').tobytes())==i['pcm_sha256']
  assert i['training_cleared'] is False
  f.write(json.dumps(i,ensure_ascii=False)+'\n')
assert len(list(out.glob('*.wav')))==1000
assert list(rows(out/'manifest.jsonl'))==chosen
report=dict(scanned=scanned,sources=metadata,benchmark_text_rows=gold,prior_excluded=1086,
 buckets=collections.Counter(i['bucket'] for i in chosen),states=collections.Counter(i['state'] for i in chosen if i['state']),
 lecture_speaker_labels=len(set(i['speaker_hint'] for i in chosen if i['speaker_hint'])),
 seconds=round(sum(i['seconds'] for i in chosen),2),manifest_sha256=digest(out/'manifest.jsonl'),
 source_counts=collections.Counter(i['source_key'] for i in chosen),approved=0,verified_pcm=1000)
for dest in [out,here]:(dest/'report.json').write_text(json.dumps(report,indent=2))
with (out/'blind-review.csv').open('x',encoding='utf-8-sig',newline='') as f:
 import csv
 w=csv.writer(f)
 w.writerow(['wav','independent_transcript','heard_language_mix','accent_if_verified','noise','bystanders','sensitive','reviewer_code','decision'])
 for i in chosen:w.writerow([i['pcm_sha256']+'.wav']+['']*8)
print(json.dumps(report)[-850:])