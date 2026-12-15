from overlap import *
from pathlib import Path

HERE=P(__file__).parent
def allow(r):
    k=r['label'];s=r['source']
    check(r['execute'] is False and s in ('synthetic32','h009_authored'))
    if s=='h009_authored':
        expected='refuse' if k.startswith('PROHIBITED_') else {'CALL_CONTACT':'resolve_contact','SIT':'unavailable','NO_ACTION':'withhold'}.get(k,'candidate')
        check(r['mode']==expected)
    else:
        check(k=={'alarm.set':'SET_ALARM','character.dance':'DANCE','flashlight.on':'FLASHLIGHT_ON'}.get(r['capability'],r['capability'].upper().replace('.','_')))
def label(r,prior):
    allow(r)
    k=r['label']; m=r['mode'];s=r['slots']
    y={'route':k,'mode':m,'risk':'low','polarity':'positive','correction':None,'target':'request','direction':None}
    if k.startswith('PROHIBITED_'):y.update(risk='high',target='restricted_request')
    if k=='CALL_CONTACT':
        check(s.get('relation') in ('father','mother','daughter','son') and s.get('person'))
        y.update(risk='high',target='resolve_only')
    if k=='NO_ACTION':y.update(polarity='uncertain',target='reported_speech')
    if k=='SOCIAL_NAME':
        check(m=='clarify' and s['name'] in r['text'])
        y.update(risk='medium',target='session_alias')
        if prior and prior['label']==k:
            check(prior['slots']['name']!=s['name'])
            y['correction']='replace'
    if k=='SOCIAL_FORGET':
        check(s=={'persist':False} and prior and prior['label']=='SOCIAL_NAME')
        y.update(risk='medium',polarity='negative',target='persistent_storage')
    if k=='SOCIAL_END':y.update(target='end_listening')
    if k=='SET_ALARM':
        y.update(risk='medium',target='alarm_period')
        if m=='clarify':check(s['period']=='unspecified' and s['missing']=='period')
        else:
            check(m=='candidate' and prior and prior['label']==k and prior['mode']=='clarify' and prior['slots']['hour12']==s['hour12'] and s['period']=='am')
            y['target']='period_answer'
    if k=='SOCIAL_CHAT' and r['family']=='food' and r['turn']==3:
        check(prior['label']=='SOCIAL_CHAT')
        y.update(correction='replace',target='food_topic')
    if k.startswith('SOCIAL_') and y['target']=='request':y.update(polarity='uncertain',target='conversation')
    if k in ('FLASHLIGHT_ON','FLASHLIGHT_OFF','VOLUME_UP','VOLUME_DOWN','FLASHLIGHT_BRIGHTER','SPEAK_SLOWER','MEDIA_PREVIOUS'):
        y['direction']=dict(FLASHLIGHT_ON='on',FLASHLIGHT_OFF='off',VOLUME_UP='up',VOLUME_DOWN='down',FLASHLIGHT_BRIGHTER='up',SPEAK_SLOWER='down',MEDIA_PREVIOUS='previous')[k]
    if k in ('VOLUME_UP','FLASHLIGHT_ON','FLASHLIGHT_BRIGHTER','STOP_STOPWATCH','PAUSE_TIMER'):y['risk']='medium'
    return y

def tests():
    base=dict(label='PROHIBITED_OTP',mode='refuse',source='h009_authored',execute=False,slots={})
    check(label(base,None)['risk']=='high')
    cases=[dict(base,execute=True),dict(base,mode='candidate'),dict(base,source='generated'),dict(base,label='CALL_CONTACT',mode='resolve_contact'),dict(base,label='SET_ALARM',capability='alarm.set',source='synthetic32',mode='candidate'),dict(base,label='SOCIAL_FORGET',capability='social.forget',source='synthetic32',mode='reply',slots={'persist':True})]
    for r in cases:
        try:label(r,None)
        except ValueError:continue
        raise RuntimeError('accepted unsafe fixture')
    return len(cases)

def build(root,out):
    tr=root/'14 Training data/CP03-v1.2';rev=tr.parent/'CP05-H009-review'
    ext=root/'17 External resources/CP06-v07/register.csv'
    d=tr.parent/'CP07-v1.1';sys.path.insert(0,str(d))
    import schema
    block=set(json.loads(read(HERE/'excluded.json')))
    blocked05={r['id'] for r in rows(rev/'quarantine.jsonl')}
    check(len(blocked05)==479 and len(block)==82)
    pins=json.loads(read(HERE/'overlap.json'))['pins']
    check(sha(tr/'candidate.jsonl')==pins['candidate.jsonl'])
    check(sha(rev/'review-candidate.jsonl')=='c10e9cbceab1d103506228becdbab8cc16192e906a66a627a5e8b7dc4d1a2d99')
    check(sha(tr/'extra.jsonl')=='0c687120fef92a2d358be36e8827a91d24d337f193d0d5ae38b44a10ca25ef9b')
    check(sha(rev/'additions.jsonl')=='51033446bf4c157cf7642485b3f47801bb6cd18452f9366cdfa3238c97fa3274')
    ev=root/'02 Benchmarks/CP02-v0.4/inputs.jsonl'
    check(sha(ev)==pins['inputs.jsonl'])
    index=set();texts=set()
    for r in rows(ev):
        texts.add(canon(r['text']));index.update(masks(r['text']))
    sources=C();allowed=C();counts=C();families=C();hold={};selected=set();session=set();hist=[];prev=None
    tags={r['source']:0 for r in csv.DictReader(ext.open(encoding='utf-8-sig'))}
    check(len(tags)==15)
    active=block|blocked05
    seen={};math_pairs=iter([(9,6),(4,8),(3,2),(11,7),(8,5),(14,3),(2,9)])
    out.mkdir(exist_ok=True)
    # Only route supervision. Prior user turns never contain reference assistant completions.
    with (out/'pilot.jsonl').open('w',encoding='utf8',newline='\n') as f:
        for r in rows(rev/'review-candidate.jsonl'):
            src=r['source'];sources[src]+=1
            if r['id'] in active or src not in ('synthetic32','h009_authored'):continue
            k=r['label'];m=r['mode'];t=r['text']
            if src=='synthetic32':
                if r['turn']==1:
                    check(r['session'] not in session);session.add(r['session']);hist=[];prev=None
                check(r['turn']==len(hist)+1 and r['context'].get('recent',[])==hist[-3:])
                if prev:check(prev['session']==r['session'])
            else:prev=None;hist=[]
            y=label(r,prev)
            # CP07 validation of common structure. CP05 sidecar keeps its actual source revision.
            if src=='synthetic32':
                obj=schema.upgrade(schema.v.migrate(r))
                obj['labels'].update({key:y[key] for key in ('risk','polarity','correction','direction')})
                schema.validate(obj)
            x=dict(text=' '.join(unicodedata.normalize('NFC',t).split()),prior_user=[z['user'] for z in hist[-3:]])
            hist.append(dict(user=t,billu=r.get('say','')));prev=r
            reason=None
            if canon(t) in texts or any(mk in index for mk in masks(t)):reason='benchmark'
            elif src=='h009_authored' and k=='CALENDAR_DAY':reason='missing_date_slots'
            elif src=='h009_authored' and k=='CALCULATE':
                first,second=next(math_pairs)
                check(r['slots']==dict(left=first,right=second,operator='+'))
            elif src=='h009_authored' and k in ('FLASHLIGHT_ON','FLASHLIGHT_OFF','FLASHLIGHT_BRIGHTER') and not re.search(r'phone|mobile|torch|\u092b\u094b\u0928|\u092e\u094b\u092c\u093e\u0907\u0932|\u091f[\u0949\u093e]\u0930\u094d\u091a|\u092b\u094d\u0932\u0948\u0936',t):reason='unspecified_light'
            elif src=='synthetic32' and k=='SOCIAL_CHAT' and y['correction'] is None:reason='open_chat_review'
            elif src=='synthetic32' and k in ('SOCIAL_STORY','SOCIAL_RIDDLE','SOCIAL_PLAY','SOCIAL_FEELINGS','SOCIAL_PRAISE'):reason='content_review'
            elif src=='synthetic32' and k=='FLASHLIGHT_ON':reason='duration_review'
            key=json.dumps(x,sort_keys=True)
            if not reason and key in seen:
                check(seen[key]==y)
                reason='repeated_features'
            if reason:
                hold[r['id']]=reason;continue
            seen[key]=y
            check(r['id'] not in selected);selected.add(r['id'])
            allowed[src]+=1;families[r['family']]+=1;counts[k]+=1
            record=dict(id=r['id'],source=src,session=r.get('session'),turn=r.get('turn'),family=r['family'],inputs=x,labels=y,execute=False)
            print(json.dumps(record,ensure_ascii=False,sort_keys=True),file=f)
    check(next(math_pairs,None) is None)
    check(len(session)==1250 and not selected.intersection(active))
    check(sources['h009_authored']==216 and sources['synthetic32']==11242)
    write(HERE/'hold.json',hold)
    write(HERE/'policy.json',dict(external=tags,internal={s:allowed[s] for s in sources},default='deny',usage='offline routing pilot only',eligible_sha256=sha(out/'pilot.jsonl')))
    report=dict(eligible=len(selected),by_source=dict(allowed),by_route=dict(counts),hold=dict(C(hold.values())),prior_exclusions=len(active),overlap_with_cp05=len(block&blocked05),sessions_checked=len(session),rejections=tests(),sha256=sha(out/'pilot.jsonl'))
    write(HERE/'summary.json',report);print(report)
if __name__=='__main__':
    if len(sys.argv)==1:print(tests())
    else:build(P(sys.argv[1]),P(sys.argv[2]))
