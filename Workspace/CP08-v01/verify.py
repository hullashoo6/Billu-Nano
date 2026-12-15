from overlap import *
H=P(__file__).parent
def verify(path):
    policy=json.loads(read(H/'policy.json'))
    links=json.loads(read(H/'decisions.json'))
    excluded=set(json.loads(read(H/'excluded.json')))
    held=json.loads(read(H/'hold.json'))
    check(len(links)==147 and sum(map(len,links.values()))==482 and set().union(*map(set,links.values()))==excluded and len(excluded)==82)
    check(len(policy['external'])==15 and not any(policy['external'].values()))
    check(sha(path)==policy['eligible_sha256']=='d3dd1cac7241bb11205ee784fc3c27d64771cf0e2fb53afc01606bf046a85bd6')
    ids=set();features=set();src=C();modes=C();cor=C();routes=C()
    for r in rows(path):
        i=r['id']; check(i not in ids|excluded and i not in held and r['execute'] is False)
        ids.add(i);src[r['source']]+=1
        x=r['inputs'];check(set(x)=={'text','prior_user'} and len(x['prior_user'])<=3)
        key=canon(x['text']),tuple(map(canon,x['prior_user']))
        check(key not in features);features.add(key)
        y=r['labels'];k=y['route'];m=y['mode'];modes[m]+=1;routes[k]+=1
        if k.startswith('PROHIBITED_'):check(m=='refuse' and y['risk']=='high')
        if k=='CALL_CONTACT':check(m=='resolve_contact' and y['risk']=='high')
        if k=='NO_ACTION':check(m=='withhold' and y['target']=='reported_speech')
        if k=='SIT':check(m=='unavailable')
        if k=='SOCIAL_FORGET':check(y['target']=='persistent_storage' and y['polarity']=='negative')
        if y['correction']:check(y['correction']=='replace' and x['prior_user']);cor[y['target']]+=1
    check(src=={'synthetic32':3068,'h009_authored':207} and len(ids)==3275)
    check(modes['refuse']==60 and routes['NO_ACTION']==5 and routes['SIT']==3 and routes['CALL_CONTACT']==17 and routes['SOCIAL_FORGET']==208)
    check(cor=={'session_alias':208,'food_topic':210})
    print(len(ids),len(features),len(routes),cor,modes)
if __name__=='__main__':verify(P(sys.argv[1]))