"""CP07 v1.0. Read-only streaming audit. Python 3.10+."""
import json, hashlib, sys, unicodedata, itertools
from pathlib import Path

def require(ok):
    if not ok:
        raise ValueError("CP07 contract violation")

def string(s):
    return isinstance(s,str) and bool(s.strip())

def norm(s):
    return ' '.join(unicodedata.normalize('NFC',s).split())

def fields(d,keys):
    require(type(d) is dict and set(d)==set(keys.split()))

def validate(r):
    fields(r,'version id split observed labels provenance')
    require(r['version']=='1.0' and string(r['id']) and r['split'] in ('candidate','evaluation'))
    x,y,p=r['observed'],r['labels'],r['provenance']
    fields(x,'raw normalized script language region asr context device')
    require(string(x['raw']) and x['normalized']==norm(x['raw']))
    require(x['script'] in (None,'devanagari','roman','mixed'))
    for k in ('language','region'):
        require(x[k] is None or string(x[k]))
    require(type(x['asr']) is list and all(string(a) for a in x['asr']))
    require(type(x['context']) is dict and type(x['device']) is dict)
    fields(y,'goal category capability entities polarity correction direction arguments response outcome risk target execute')
    for k in ('goal','outcome'):
        require(string(y[k]))
    for k in ('category','capability','polarity','correction','direction','response','risk','target'):
        require(y[k] is None or isinstance(y[k],str))
    require(type(y['arguments']) is dict and type(y['entities']) is dict and y['execute'] is False)
    fields(p,'source revision family group session turn')
    require(string(p['source']) and string(p['family']))
    require(p['revision']==('CP03-v1.2' if r['split']=='candidate' else 'CP02-v0.4'))
    require(p['group'] is None or string(p['group']))
    require((p['session'] is None and p['turn'] is None) or
            (string(p['session']) and type(p['turn']) is int and p['turn']>0))
    if r['split']=='candidate':
        require(string(y['capability']) and string(p['group']))
    else:
        require(p['source']=='gold.jsonl' and string(y['category']))
    return r

def features(r):
    # Only vetted fields may reach a model. Legacy context can include labels.
    return {'text':validate(r)['observed']['normalized']}

def migrate(a,b=None):
    if b is None:
        keys='id text context capability execute family group label mode script slots source'
        fields(a,keys+' '+' '.join(k for k in ('say','session','turn','target') if k in a))
        goal,route,slots=a['label'],a['mode'],a['slots']
        split,revision,source='candidate','CP03-v1.2',a['source']
    else:
        fields(a,'id text context')
        fields(b,'id text context expected family section')
        require(all(a[k]==b[k] for k in a))
        e=b['expected']
        fields(e,'goal route slots')
        goal,route,slots=e['goal'],e['route'],e['slots']
        split,revision,source='evaluation','CP02-v0.4','gold.jsonl'
    require(string(a['text']))
    x=dict(raw=a['text'],normalized=norm(a['text']),context=a['context'],script=a.get('script'),
           language=None,region=None,device={},asr=[])
    y=dict(goal=goal,outcome=route,arguments=slots,category=b['section'] if b else None,
           capability=a.get('capability'),response=a.get('say'),target=a.get('target'),
           polarity=None,correction=None,direction=None,risk=None,entities={},execute=a.get('execute',False))
    p=dict(source=source,revision=revision,family=(b or a)['family'],group=a.get('group'),
           session=a.get('session'),turn=a.get('turn'))
    return validate(dict(version='1.0',id=a['id'],split=split,observed=x,labels=y,provenance=p))

def tests():
    from copy import deepcopy
    a=dict(text='  hello  Billu ',id='1',context={})
    b=dict(a,expected=dict(goal='greet',route='reply',slots={}),family='social',section='chat')
    r=migrate(a,b)
    t=migrate(dict(a,capability='social.greet',execute=False,family='social',group='g',
                   label='greet',mode='reply',script='roman',slots={},source='fixture'))
    for row in (r,t):
        row['observed']['context']['goal']='secret'
        row['labels']['response']='secret'
        require(features(row)=={'text':'hello Billu'})
    bad=[]
    for section,k,v in [('', 'version','2'),('','split','test'),('','id',''),('observed','normalized','x'),
        ('observed','asr',[0]),('observed','goal','leak'),('observed','device',[]),
        ('labels','execute',True),('labels','arguments',[]),('labels','goal',''),
        ('provenance','source',''),('provenance','turn',1)]:
        q=deepcopy(r)
        (q[section] if section else q)[k]=v
        bad.append(lambda q=q:features(q))
    bad.extend([lambda:migrate(a,dict(b,id='x')),lambda:migrate(dict(a,goal='x'),b)])
    for fn in bad:
        try: fn()
        except ValueError: continue
        raise RuntimeError('accepted malformed fixture')
    return len(bad)

def rows(p):
    with p.open(encoding='utf-8-sig') as f:
        for line in f: yield json.loads(line)

def audit(root):
    tr=root/'14 Training data/CP03-v1.2/candidate.jsonl'
    ev=root/'02 Benchmarks/CP02-v0.4'
    inp,gold=ev/'inputs.jsonl',ev/'gold.jsonl'
    report=dict(rejections=tests(),sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (tr,inp,gold)})
    texts=set()
    for split,pairs in [('candidate',((x,None) for x in rows(tr))),
                        ('evaluation',itertools.zip_longest(rows(inp),rows(gold)))]:
        ids=set()
        overlap=0
        for i,(a,b) in enumerate(pairs,1):
            try:
                require(a is not None and (split=='candidate' or b is not None))
                r=migrate(a,b)
                require(r['id'] not in ids)
                ids.add(r['id'])
                s=features(r)['text']
                if split=='candidate': texts.add(s)
                elif s in texts: overlap+=1
            except Exception as exc: raise ValueError((split,i)) from exc
        require(len(ids)>0)
        report[split]=len(ids)
    report['evaluation_rows_matching_candidate_text']=overlap
    return report

if __name__=='__main__':
    print(json.dumps(audit(Path(sys.argv[1])) if len(sys.argv)>1 else {'rejections':tests()},indent=2))