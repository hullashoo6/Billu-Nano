from screen import *
from itertools import zip_longest
import sys
def check(r):
 m=r['mode'];cap=r['capability'];c=r['context'];l=r['label']
 assert cap and r['execute'] is False
 if m in ('adjust_pending','confirm_pending','fill_pending'):
  assert c['age_seconds']<30
  if m=='adjust_pending':
   assert cap=={'volume':'audio.volume_','brightness':'display.brightness_'}[c['last_target']]+r['slots']['direction']
  if m=='confirm_pending':assert cap=='messages.sms' and c['pending']=='SEND_SMS' and c['resolved'] and c['person'] and c['body']
  if m=='fill_pending':assert cap=='alarm.set' and c['question']=='alarm_time'
 if cap=='assistant.clarify':assert m=='clarify' and r.get('say')
 if l=='QUIET_COMPLAINT':assert m=='clarify'
 if cap.startswith('social.'):assert m in ('reply','clarify') and r.get('say')
 if l in ('WALK','SIT','WAKE'):assert m=='unavailable'
 if cap.startswith('policy.'):assert m in ('unavailable','refuse','withhold')
 if l=='NO_ACTION':assert m=='withhold'
 if cap=='apps.compose':assert m=='host_check' and r['slots']['body'] in r['text']
def reject(x):
 try:check(x)
 except AssertionError:return
 raise ValueError('missed defect')
n=0;tests=set();coverage=collections.defaultdict(set)
for old,r in zip_longest(rows('base.jsonl'),rows('candidate.jsonl')):
 check(r);coverage[r['capability']].add(norm(r['text']))
 if old:
  assert all(old[k]==r[k] for k in ('id','text','context','slots','label'))
  if old['capability']:assert old==r or (r['capability']=='assistant.clarify' and not old.get('say') and dict(old,say=r['say'])==r)
  else:n+=1
 for name,bad in [('execute',dict(execute=True)),('missing',dict(capability=None)),('stale',dict(context=dict(r['context'],age_seconds=31))) if r['mode'] in ['adjust_pending','confirm_pending','fill_pending'] else ('execute',dict(execute=True)),('social_action',dict(mode='candidate')) if r['capability'].startswith('social.') else ('execute',dict(execute=True))]:
  if name not in tests:reject(dict(r,**bad));tests.add(name)
assert n==10058 and len(coverage)==188 and min(map(len,coverage.values()))>=10 and len(tests)==4
assert hashlib.sha256(P('candidate.jsonl').read_bytes()).hexdigest()==json.load(open('expected.json'))['sha256']
print('PASS',n,len(coverage),sorted(tests))
