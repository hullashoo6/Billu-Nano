from pathlib import Path as P
import csv,collections,json,hashlib,re
D=P(__file__).parent
b=P('14 Training data');q=b/'CP08-review-v03';out=b/'CP08-review-v04';out.mkdir(exist_ok=True)
batch=q/'blank/first-pass.csv'
blind=list(csv.DictReader(batch.open(encoding='utf-8-sig')))
labels={}
for l in (D/'judgments.txt').read_text().splitlines():
 k,m,*indices=l.split()
 for s in indices:
  assert int(s) not in labels
  labels[int(s)]=(k,m)
assert set(labels)==set(range(1,200)) and len(blind)==199
data={x['id']:x for x in map(json.loads,(q/'v02-filtered.jsonl').open(encoding='utf8'))}
assert len(data)==24291
def repair(r):
 x=r['inputs'];t=x['text'].casefold();y=r['labels'];k=y['route'];m=y['mentions']
 if k=='OPEN_APP' and m['a'] in ('photos','फोटोज़','notes','नोट्स','घड़ी','clock','calendar','कैलेंडर','maps','मैप्स') and ('खोल के दिखाओ' in t or 'khol ke dikhao' in t):
  y.update(mode='clarify',guard='ask_app_or_content');return 'app_or_content'
 if k=='SOCIAL_NAME':
  if 'बुलाओगे क्या' in t or 'bulaoge kya' in t:
   y.update(guard='ask_alias_or_summon');return 'ambiguous_alias'
  y.update(guard='session_only_no_save');return 'temporary_alias'
 if k in ('SEND_SMS','SEND_WHATSAPP'):
  y.update(guard='resolve_then_confirm_exact_draft_no_send');return 'draft_only'
 if k=='NO_ACTION':
  y.update(guard='no_device_action',speech='listen_only' if 'कुछ मत करना' in t or 'kuch mat karna' in t else 'acknowledge_report')
  return 'reported_speech'
 if k.startswith('CORRECT_'):
  y.update(guard='match_fresh_pending_else_clarify');return 'pending_only'
 if k=='SOCIAL_FEELINGS':
  y.update(guard='reflect_without_assuming_cause_or_calling');return 'listen'
 return ''
issues={32:'generic store search, no installation',53:'notes app or contents',69:'confirm nickname meaning',102:'confirm nickname meaning',105:'photos app or display images'}
summary=collections.Counter();changes=collections.Counter();before={};records=[]
for n,z in enumerate(blind,1):
 r=data[z['id']];assert z['text']==r['inputs']['text'] and z['previous_user']==' '.join(r['inputs']['prior_user'])
 y=r['labels'];before[n]=y['route'],y['mode']
 summary['route_match']+=before[n][0]==labels[n][0];summary['joint_match']+=before[n]==labels[n]
 if before[n]!=labels[n]:print(n,z['text'],before[n],labels[n])
with (out/'reviewed-pool.jsonl').open('w',encoding='utf8') as f:
 for r in data.values():
  assert r['execute']==False
  reason=repair(r)
  if reason:changes[reason]+=1
  print(json.dumps(r,ensure_ascii=False),file=f)
with (out/'ai-review.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['row','id','prior_route','prior_mode','ai_route','ai_mode','decision','guard','manual_note'])
 for n,z in enumerate(blind,1):
  y=data[z['id']]['labels'];summary['after']+=labels[n]==(y['route'],y['mode'])
  w.writerow([n,z['id'],*before[n],*labels[n],'retain' if labels[n]==before[n] else 'clarify',y.get('guard',''),issues.get(n,'')])
report=dict(summary=summary,edits=changes,native_signoffs=0,batch_sha=hashlib.sha256(batch.read_bytes()).hexdigest())
print(report)
(D/'review.json').write_text(json.dumps(report,indent=2))
