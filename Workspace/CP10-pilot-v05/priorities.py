from review import *
import csv
out=root/'pilot-5000'
items=[json.loads(line) for line in read(out/'manifest.jsonl').splitlines()]
scores=json.loads(read(dest/'acoustic.json'))
flags={}
for i in items[:1000]:
 k=i['pcm_sha256']
 x=scores[k]
 flags[k]=list(x['flags'])
 if not 2<=len(norm(i['transcript']))/x['seconds']<=24:flags[k].append('text_rate')
assert len(flags)==1000
with (dest/'priority.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['wav','reasons'])
 for k in sorted(flags,key=lambda k:(-len(flags[k]),k)):w.writerow([k+'.wav',' '.join(flags[k])])
household={'tv_sound','television','pressure_cooker','fan_sound','utensil','utensils','doorbell','mixer','kitchen','washing_machine','door_sound','dishes','vacuum_cleaner','fan_noise','utensil_sound','utensils_sound'}
sounds=collections.Counter()
with (dest/'home-listening.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['wav','heard_noise','setting_evidence','bystander','reviewer'])
 for i in items[1000:]:
  matches={t.strip(' /') for t in i['tags']}&household
  if matches:
   sounds.update(matches)
   w.writerow([i['pcm_sha256']+'.wav','','','',''])
stats=dict(originals=len(flags),priority=sum(bool(x) for x in flags.values()),flags=collections.Counter(t for l in flags.values() for t in l),household_tags=sounds,original_source_matches=1000,human_approved=0)
print(stats)
(Path(__file__).parent/'screening.json').write_text(json.dumps(stats,indent=2))