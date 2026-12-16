from prepare import *
import csv,shutil,random,wave
pilot=root/'pilot-1000'
keys=['i3','i21','i46','v5','v12','v22','v29','v35']
old,excluded,gold=load_exclusions()
def token(i):return norm(re.sub('<[^>]+>',' ',i['transcript']))
chosen=list(rows(pilot/'manifest.jsonl'))
assert len(chosen)==1000
for i in chosen:
 old.add(i['pcm_sha256']);excluded.add(token(i))
def home(i):return any(re.search(r'^(?:tv_sound|television|pressure_cooker|fan_sound|utensils?|doorbell|mixer|kitchen|washing_machine|door_sound|dishes|vacuum_cleaner|fan_noise|utensil_sound|utensils_sound)$',t.strip(' /')) for t in i['tags'])
def noisy(i):return home(i) or any(re.search('noise|static|horn|background|music|traffic',t) for t in i['tags'])
def older(i):return i.get('age_group')=='60+'
def everyday(i):return bool(re.search(r'\b(?:home|friend|family|children|breakfast|food|kitchen|dinner|school|work|office|shop|time|market|phone|morning|college|travel|train|bus|mother|father|weekend|lunch|cooking|movie|mobile|sister|brother)\b|घर|रोज़|दोस्त|परिवार|खान[ाे]|बच्च|सुबह|शाम|मम्मी|पापा|दादी|नानी|गाँव|गांव|बाज़ार|रसोई|चाय|पढ़ाई|स्कूल|सफ़र|दुकान',i['transcript'],re.I))
pool=[]
pooled=set()
for k in keys:
 for i in rows(root/k/'index.jsonl'):
  if i['pcm_sha256'] in old or token(i) in excluded:continue
  if any(re.search('talk|speaker|person|speech|voice|pii|name|address|phone|redact|unintelligible|overlap|crosstalk',t) for t in i['tags']):continue
  if not i['state']:continue
  if k.startswith('i'):
   if i['scenario'] not in ('Conversation','Extempore'):continue
   i['bucket']='mixed_'+i['scenario'].lower()
  else:i['bucket']='regional_hindi'
  if i['pcm_sha256'] not in pooled:
   pooled.add(i['pcm_sha256'])
   pool.append(i)
rng=random.Random(1033)
rng.shuffle(pool)
pool.sort(key=lambda i:(not home(i),not everyday(i),not noisy(i)))
counts=collections.Counter()
def take(candidates,target,cap=14):
 groups=collections.defaultdict(collections.deque)
 for i in candidates:groups[i['speaker_hint'] or i['state']].append(i)
 initial=len(chosen)
 while groups and len(chosen)-initial<target:
  for label in list(groups):
   queue=groups[label]
   while queue and len(chosen)-initial<target:
    item=queue.popleft();sig=item['pcm_sha256'];sp=item['speaker_hint']
    if sig in old or token(item) in excluded or (sp and counts[sp]>=cap):continue
    old.add(sig);excluded.add(token(item));chosen.append(item)
    if sp:counts[sp]+=1
    break
   if not queue:del groups[label]
conv=[i for i in pool if i['bucket']=='mixed_conversation']
ext=[i for i in pool if i['bucket']=='mixed_extempore']
regional=[i for i in pool if i['bucket']=='regional_hindi']
take([i for i in pool if home(i)],120)
take([i for i in conv if older(i)],550)
take([i for i in ext if older(i)],max(0,750-sum(map(older,chosen))))
take([i for i in conv if everyday(i)],3800-len(chosen))
take(conv,4200-len(chosen))
take([i for i in ext if everyday(i)],4200-len(chosen))
take([i for i in regional if noisy(i)],4600-len(chosen))
take(regional,5000-len(chosen))
take(conv,5000-len(chosen))
take(ext,5000-len(chosen))
assert len(chosen)==len({i['pcm_sha256'] for i in chosen})==5000
assert len(set(map(token,chosen)))==5000
import tempfile
stage=Path(tempfile.mkdtemp(prefix='stage-5000-',dir=root))
out=root/'pilot-5000'
assert not out.exists()
stage.mkdir(exist_ok=True)
sources={k:json.loads((root/(k+'.json')).read_text()) for k in keys+['m0']}
with (stage/'manifest.jsonl').open('w',encoding='utf8') as mf,(stage/'blind-review.csv').open('w',newline='',encoding='utf-8-sig') as bf:
 w=csv.writer(bf)
 w.writerow(['wav','transcript','language_mix','accent_evidence','household_noise','bystander','sensitive','reviewer','decision'])
 for j,i in enumerate(chosen):
  sig=i['pcm_sha256'];name=sig+'.wav'
  assert re.fullmatch('[0-9a-f]{64}',sig) and i['source_key'] in sources
  path=stage/name
  shutil.copyfile((pilot if j<1000 else root/i['source_key'])/name,path)
  with wave.open(str(path),'rb') as wav:
   assert (wav.getframerate(),wav.getsampwidth(),wav.getnchannels())==(16000,2,1)
   assert sha(wav.readframes(wav.getnframes()))==sig
  assert i['training_cleared'] is False
  mf.write(json.dumps(i,ensure_ascii=False)+'\n')
  w.writerow([name]+['']*8)
assert len(list(stage.glob('*.wav')))==5000 and list(rows(stage/'manifest.jsonl'))==chosen
assert chosen[:1000]==list(rows(pilot/'manifest.jsonl'))
new=chosen[1000:]
report=dict(total=5000,added=4000,seconds=round(sum(i['seconds'] for i in chosen),2),buckets=collections.Counter(i['bucket'] for i in chosen),states=collections.Counter(i['state'].replace(' ','') for i in chosen if i['state']),ages=collections.Counter(i.get('age_group') or 'unknown' for i in chosen),older_labels=len({i['speaker_hint'] for i in new if older(i)}),older_conversation=sum(older(i) and i['bucket']=='mixed_conversation' for i in new),topic_hits=sum(i['bucket']=='mixed_conversation' and everyday(i) for i in new),household_candidates=sum(map(home,new)),noise_candidates=sum(map(noisy,new)),labels=len(counts),max_per_label=max(counts.values()),old_inventory=1086,gold_text_rows=gold,approved=0,manifest_sha256=digest(stage/'manifest.jsonl'),sources=sources)
print(str(report).split("'sources'")[0],flush=True)
for p in [stage,here]:(p/'report.json').write_text(json.dumps(report,indent=2))
stage.rename(out)
