from prompts import prompt
from screen import *
import subprocess,sys
assert hashlib.sha256(P('base.jsonl').read_bytes()).hexdigest()=='534282329c3d616f6c70e20143426feaaebd993d34115c4ce3d2604419930a48'
subprocess.run([sys.executable,'-X','utf8','grow.py'],check=True)
def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
C=collections.Counter
ex=json.load(open('excluded.json'))
before=C();after=C();bound=C();drop=C();seen=set();ids=set();unique=collections.defaultdict(set)
registry={r['ID'] for r in csv.DictReader(open('registry.csv',encoding='utf-8-sig'))}
def resolve(x):
 l=x['label'];m=x['mode'];c=x['context'];s=x['slots']
 if m=='clarify':return 'assistant.clarify'
 if m=='confirm_unmute':return 'audio.unmute'
 if m=='unavailable':return 'policy.unsupported'
 if m=='candidate' and l=='LOUD_COMPLAINT':return 'audio.volume_down'
 if l in ('WALK','SIT','WAKE'):
  x['mode']='unavailable';return 'policy.unsupported'
 assert c['age_seconds']<30
 if m=='fill_pending' and c['question']=='alarm_time':return 'alarm.set'
 if m=='confirm_pending' and c['pending']=='SEND_SMS' and c['resolved'] and c['body'] and c['person']:return 'messages.sms'
 if m=='adjust_pending':
  assert s['direction'] in ['up','down']
  return {'volume':'audio.volume_','brightness':'display.brightness_'}[c['last_target']]+s['direction']
 raise ValueError(l)
with open('candidate.jsonl','w',encoding='utf8',newline='\n') as out:
 for f in ['base.jsonl','extra.jsonl']:
  for r in rows(f):
   t=norm(r['text']);k=(t,js(r['context']))
   if f=='base.jsonl':
    before[r['capability']]+=1
    if not r['capability']:
     if r['mode']=='clarify':r['say']=prompt(r)
     m=r['mode'];r['capability']=resolve(r);bound[m,r['label'],r['capability']]+=1
    if r['capability']=='assistant.clarify' and not r.get('say'):r['say']='मैसेज भेजना है या फ़ोन करना है?' if r['group']=='message_contrasts' else 'कौन सा काम करना है? थोड़ा और बताइए।'
   elif digest(t) in ex:drop['overlap']+=1;continue
   elif k in seen:drop['duplicate']+=1;continue
   assert k not in seen and r['id'] not in ids and r['execute'] is False
   cap=r['capability'];assert cap in registry
   if cap.startswith('social.'):assert r['mode'] in ('reply','clarify') and r.get('say')
   if cap.startswith('policy.'):assert r['mode'] in ('refuse','unavailable','withhold')
   if cap=='assistant.clarify':assert r['mode']=='clarify'
   seen.add(k);ids.add(r['id']);after[cap]+=1;unique[cap].add(t)
   print(js(r),file=out)
assert min(len(unique[k]) for k in registry)>=10 and sum(bound.values())==10058
for name,header,lines in [('bindings',['prior_mode','label','route','count'],[(*k,v) for k,v in sorted(bound.items())]),('coverage',['capability','prior','after','distinct_text'],[(k,before[k],after[k],len(unique[k])) for k in sorted(registry)])]:
 with open(name+'.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(lines)
summary=dict(total=len(ids),bound=sum(bound.values()),excluded=drop,social=sum(v for k,v in after.items() if k.startswith('social.')),min_distinct=min(map(len,unique.values())),sha256=hashlib.sha256(P('candidate.jsonl').read_bytes()).hexdigest())
print(summary);P('report.json').write_text(js(summary),encoding='utf8')
