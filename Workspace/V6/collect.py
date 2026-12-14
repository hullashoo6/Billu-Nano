from model import *
import csv
d,v,c,b,n,e,a,V,t,C=prep('data.xz')
seen={norm(r[0]) for r in d}
labels=collections.defaultdict(set)
for x in d:labels[(norm(x[0]),json.dumps(x[2],sort_keys=True))].add((x[1],x[3]))
report=dict(rows=len(d),features=len(V),intents=len(C[0]),unique_text=len(seen),unique_context=len(labels),conflicts=sum(len(x)>1 for x in labels.values()),audit=a)
test=[json.loads(l) for l in lzma.open('bench.xz','rt',encoding='utf8')]
report['benchmark_overlap']=sum(norm(r['text']) in seen for r in test)
report['validation_overlap']=sum(norm(r[0]) in seen for r in v)
report['novel_overlap']=sum(norm(r[0]) in seen for r in n)
report['speech_overlap']=[l.split('\t')[1] for l in open('phone20.txt') if l.startswith('AUDIO') and norm(l.split('\t')[1]) in seen]
mapping=dict(alarm_set='SET_ALARM',alarm_query='SHOW_ALARMS',alarm_remove='ALARM_CANCEL',audio_volume_up='VOLUME_UP',audio_volume_down='VOLUME_DOWN',audio_volume_mute='VOLUME_MUTE',weather_query='WEATHER_SEARCH',play_music='PLAY_MUSIC',email_sendemail='SEND_EMAIL')
ext=[];visited=set();counts=collections.Counter()
for l in open('hi.json',encoding='utf8'):
 r=json.loads(l);k=r['label'];u=norm(r['text'])
 if k not in mapping:counts['unmapped']+=1;continue
 if u in seen:counts['train_overlap']+=1;continue
 if u in visited:counts['duplicate']+=1;continue
 visited.add(u);ext.append([r['id'],r['text'],mapping[k]]);counts['retained']+=1
report['massive']=dict(counts)
print(report)
P('audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
P('external.json').write_text(json.dumps(ext,ensure_ascii=False),encoding='utf8')
with lzma.open('training.jsonl.xz','wt',encoding='utf8',preset=3) as f:
 for x in d:print(json.dumps(x,ensure_ascii=False),file=f)
