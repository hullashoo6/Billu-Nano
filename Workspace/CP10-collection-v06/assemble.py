from screen import *
import shutil,random,tempfile,time
assert __debug__
keys=['i3','i21','i46','i9','i27','i51','v5','v12','v22','v29','v35']
for k in ['i9','i27','i51']:
 for _ in range(900):
  if (root/k/'stats.json').exists():break
  time.sleep(4)
 screen(k)
for _ in range(900):
 if all((review/(k+'.json')).exists() for k in keys+['m0']):break
 time.sleep(4)
sources={};flags={}
for k in keys+['m0']:
 sources[k]=json.loads((root/(k+'.json')).read_text())
 assert '/train-' in sources[k]['file'] and digest(root/(k+'.parquet'))==sources[k]['sha256']
 flags.update(json.loads((review/(k+'.json')).read_text()))
assert digest(pilot/'manifest.jsonl')=='0b1b74ad04d2b977aa0e7a1c56f80e99db962fac19eba27316e7a512a23f2f73'
prior=list(rows(pilot/'manifest.jsonl'))
priority={i['wav'][:-4]:i['reasons'] for i in csv.DictReader((root/'review-v05/priority.csv').open(encoding='utf-8-sig')) if i['reasons']}
assert len(priority)==190
assert set(priority)=={i['pcm_sha256'] for i in prior[:1000] if flags[i['pcm_sha256']]}
old,excluded,gold=load_exclusions()
def token(i):return norm(re.sub('<[^>]+>',' ',i['transcript']))
norms={normal(i['text']) for i in rows(Path('02 Benchmarks/CP02-v0.4/gold.jsonl'))}
chosen=[]
removed=[]
for i in prior:
 sig=i['pcm_sha256']
 assert sig not in old and normal(i['transcript']) not in norms
 if flags[sig]:removed.append(i)
 else:chosen.append(i)
 norms.add(normal(i['transcript']));old.add(sig);excluded.add(token(i))
kept=len(chosen)
print('retained',kept,flush=True)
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
  if flags[i['pcm_sha256']] or not i['state']:continue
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
counts=collections.Counter(i['speaker_hint'] for i in chosen if i['source_key'].startswith('i'))
def take(candidates,target,cap=14):
 groups=collections.defaultdict(collections.deque)
 for i in candidates:groups[i['speaker_hint'] or i['state']].append(i)
 initial=len(chosen)
 while groups and len(chosen)-initial<target:
  for label in list(groups):
   queue=groups[label]
   while queue and len(chosen)-initial<target:
    item=queue.popleft();sig=item['pcm_sha256'];sp=item['speaker_hint']
    if normal(item['transcript']) in norms or sig in old or token(item) in excluded or (sp and counts[sp]>=cap):continue
    norms.add(normal(item['transcript']));old.add(sig);excluded.add(token(item));chosen.append(item)
    if sp:counts[sp]+=1
    break
   if not queue:del groups[label]
conv=[i for i in pool if i['bucket']=='mixed_conversation']
ext=[i for i in pool if i['bucket']=='mixed_extempore']
regional=[i for i in pool if i['bucket']=='regional_hindi']

take([i for i in pool if home(i)],250)
take([i for i in conv if older(i)],850)
take([i for i in ext if older(i)],max(0,1500-sum(map(older,chosen))))
take([i for i in conv if everyday(i)],8400-len(chosen))
take(conv,8400-len(chosen))
take([i for i in ext if everyday(i)],8400-len(chosen))
take([i for i in regional if i['state'] in ('Telangana','Rajasthan','Karnataka','Goa','Uttarakhand','WestBengal')],600)
take([i for i in regional if noisy(i)],9400-len(chosen))
take(ext,10000-len(chosen))
take(conv,10000-len(chosen))
take(regional,10000-len(chosen))
print('selected',len(chosen),flush=True)
assert len(chosen)==10000
ids={x['pcm_sha256'] for x in chosen}
assert len(ids)==len({normal(x['transcript']) for x in chosen})==10000 and not ids&set(priority)
assert not any(flags[k] for k in ids)
out=root/'collection-10000'
assert not out.exists()
stage=Path(tempfile.mkdtemp(dir=root,prefix='stage10000-'))
def copy_checked(i):
 sig=i['pcm_sha256']
 path=stage/(sig+'.wav')
 shutil.copyfile(root/i['source_key']/path.name,path)
 with wave.open(str(path),'rb') as f:
  assert (f.getframerate(),f.getnchannels(),f.getsampwidth())==(16000,1,2)
  assert sha(f.readframes(f.getnframes()))==sig
 return 1
with cf.ThreadPoolExecutor(2) as pool2:assert sum(pool2.map(copy_checked,chosen))==10000
assert len(list(stage.glob('*.wav')))==10000
with (stage/'manifest.jsonl').open('w',encoding='utf8') as fd,(stage/'blind-review.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['wav','transcript','language_mix','accent_evidence','household_noise','bystander','sensitive','reviewer','decision'])
 for i in chosen:
  assert i['training_cleared'] is False
  fd.write(json.dumps(i,ensure_ascii=False)+'\n')
  w.writerow([i['pcm_sha256']+'.wav']+['']*8)
assert list(rows(stage/'manifest.jsonl'))==chosen
with (review/'dispositions.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['old_pcm','reason','in_190','decision','replacement_pcm'])
 for i,j in zip(removed,chosen[kept:],strict=False):
  k=i['pcm_sha256']
  w.writerow([k,','.join(flags[k]),k in priority,'quarantined_from_v06',j['pcm_sha256']])
stats=dict(total=len(ids),retained=kept,excluded=len(removed),excluded_original=190,added=10000-kept,seconds=round(sum(i['seconds'] for i in chosen),2),buckets=collections.Counter(i['bucket'] for i in chosen),states=collections.Counter(i['state'].replace(' ','') for i in chosen if i['state']),ages=collections.Counter(i.get('age_group') or 'unknown' for i in chosen),older_labels=len({i['speaker_hint'] for i in chosen if older(i)}),older_conversation=sum(older(i) and i['bucket']=='mixed_conversation' for i in chosen),topic_hits=sum(i['bucket']=='mixed_conversation' and everyday(i) for i in chosen),household_candidates=sum(map(home,chosen)),noise_candidates=sum(map(noisy,chosen)),labels=len(counts),max_per_label=max(counts.values()),cp02_rows=gold,approved=0,manifest_sha256=digest(stage/'manifest.jsonl'))
print(stats,flush=True)
stats['sources']=sources
for folder in [stage,here]:(folder/'report.json').write_text(json.dumps(stats,indent=2))
stage.rename(out)
