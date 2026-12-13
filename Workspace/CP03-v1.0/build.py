from screen import *
import subprocess,sys
C=collections.Counter
assert hashlib.sha256(P('source.jsonl').read_bytes()).hexdigest()=='2d8bb4604ab12f5544f114b45975b8286773b7b95af9a65b58339062a9b229c4'
subprocess.run([sys.executable,'-X','utf8','add.py'],check=True)
excluded=json.load(open('excluded.json'))
reg=list(csv.DictReader(open('registry.csv',encoding='utf-8-sig')))
def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def key(x):return norm(x['text']),js(x['context'])
def stream():
 for p in ['source.jsonl','new.jsonl']:yield from rows(p)
signals=collections.defaultdict(set)
for x in stream():signals[key(x)].add((x['label'],x['mode'],js(x['slots'])))
stats=C();edits=C();reject=C();before=C();after=C();ids=set();seen=set()
log=csv.writer(open('changes.csv','w',newline=''));log.writerow(['id','disposition','reason'])
out=open('candidate.jsonl','w',encoding='utf8',newline='\n')
def clean(x):
 t=x['text'];s=x['slots'];c=x['context'];l=x['label'];m=x['mode'];k=key(x);a=[]
 if digest(t) in excluded:return 'reserved_'+excluded[digest(t)]
 if len(signals[k])>1:return 'inconsistent'
 if k in seen:return 'same_input'
 if not k[0] or x['execute'] or x['id'] in ids:return 'invalid'
 routing={'NO_ACTION':'assistant.ignore','COMPOUND':'assistant.sequence','AMBIGUOUS':'assistant.clarify','CORRECT_CONTACT':'assistant.correct','CORRECT_TIME':'assistant.correct','UNKNOWN':'unknown'}
 if l in routing and not x['capability']:
  x['capability']={'10_payment':'policy.payment','10_unlock':'policy.unlock','10_otp':'policy.otp'}.get(x['group'],routing[l]);a.append('route_only')
 if l in ('DANCE' ,'RUN','MEOW','GROOM','SLEEP','KNOCK','SHOW','HIDE') and not x['capability']:
  x['capability']='character.'+l.lower();a.append('bind_character')
 if l=='SET_ALARM' and m=='candidate':
  if 'hour12' not in s:return 'alarm_unannotated'
  if s.get('period','unspecified')=='unspecified':
   x.update(mode='clarify',say='सुबह या शाम?');s['missing']='period';a.append('alarm_period')
   h=s['hour12']
   x['say']='रात या दोपहर?' if h in (12,1,2,3) else 'सुबह या रात?' if h in (8,9,10,11) else 'सुबह या शाम?'
 if l in ('CALL_CONTACT','SEND_SMS','SEND_WHATSAPP') and m in ('candidate','resolve_contact'):
  if not s.get('person') or (l!='CALL_CONTACT' and not s.get('body')):return 'unannotated_recipient_or_payload'
  if m=='candidate':x['mode']='resolve_contact';a.append('resolve_first')
 if l=='OPEN_APP' and not s.get('app'):return 'app_unannotated'
 if l=='QUIET_COMPLAINT':
  x.update(mode='clarify',say='आवाज़ बढ़ाऊँ या सुनाई ही नहीं दे रहा?');a.append('quiet_question')
 if c.get('age_seconds',0)>=30 and x['mode'] not in ('clarify','withhold','refuse'):return 'expired'
 if l=='COMPOUND' and (len(s.get('steps',[]))<2 or any(z['span'] not in t for z in s['steps'])):return 'invalid_plan'
 if 'hour12' in s and not(1<=s['hour12']<=12 and 0<=s['minute']<60):return 'bad_clock'
 if 'percent' in s and not 0<=s['percent']<=100:return 'bad_percent'
 if a:edits.update(a);log.writerow([x['id'],'edit','+'.join(a)])
 seen.add(k);ids.add(x['id']);after[x['capability']]+=1;stats['kept']+=1
 stats['new_kept' if x['source']=='cp03_synthetic' else 'original_kept']+=1
 print(js(x),file=out)
for x in stream():
 if x['source']!='cp03_synthetic':before[x['capability']]+=1
 why=clean(x)
 if why:reject[why]+=1;log.writerow([x['id'],'exclude',why])
out.close()
with open('coverage.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['id','before','after'])
 for r in reg:w.writerow([r['ID'],before[r['ID']],after[r['ID']]])
stats.update(registry=len(reg),covered=sum(after[r['ID']]>0 for r in reg),unmapped=after[None],distinct_text=len({k[0] for k in seen}))
report=dict(counts=stats,excluded=reject,edits=edits,sha256=hashlib.sha256(P('candidate.jsonl').read_bytes()).hexdigest())
print(report);P('audit.json').write_text(json.dumps(report,indent=2,sort_keys=True))
