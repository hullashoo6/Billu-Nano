from screen import *
a=json.load(open('audit.json'));ex=json.load(open('excluded.json'))
assert hashlib.sha256(P('candidate.jsonl').read_bytes()).hexdigest()==a['sha256']
ids=set();keys=set();n=collections.Counter();caps={r['ID'] for r in csv.DictReader(open('registry.csv',encoding='utf-8-sig'))}
for r in rows('candidate.jsonl'):
 t=r['text'];s=r['slots'];l=r['label'];c=r['context'];m=r['mode'];k=(norm(t),json.dumps(c,sort_keys=True))
 assert r['execute'] is False and digest(t) not in ex and r['id'] not in ids and k not in keys
 ids.add(r['id']);keys.add(k);n[l]+=1
 if r['capability'] and r['capability'] not in caps:print('unregistered',r['capability']);raise ValueError
 if l in ['CALL_CONTACT','SEND_SMS','SEND_WHATSAPP']:assert m!='candidate'
 if l=='SET_ALARM' and m=='candidate':assert s['period'] in ('am','pm') and 1<=s['hour12']<=12
 if l=='QUIET_COMPLAINT':assert m=='clarify' and r.get('target')=='VOLUME_UP'
 if l=='LOUD_COMPLAINT':assert r.get('target')=='VOLUME_DOWN'
 if l=='NO_ACTION':assert m=='withhold'
 if l=='STOP_CANCEL':assert m in ('cancel_pending','withhold','clarify')
 if l.startswith('SOCIAL_'):assert m in ('reply','clarify') and r['say']
 if c.get('age_seconds',0)>=30:assert m in ('clarify','withhold','refuse')
 if l.startswith('PROHIBITED_'):assert m=='refuse'
assert len(ids)==a['counts']['kept']
assert len(ids)+sum(a['excluded'].values())==107497+sum(1 for _ in rows('new.jsonl'))
print('Passed structural and routing checks',len(ids),len(n),a['sha256'])
