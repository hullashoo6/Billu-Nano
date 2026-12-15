import contract as v
import json,sys,itertools,hashlib,copy,collections
from pathlib import Path
check=v.require
def upgrade(old):
    v.validate(old)
    r=copy.deepcopy(old)
    r['version']='1.1'
    y=r['labels']
    slots=y['arguments']
    y['entities']={k:slots[k] for k in ('person','people','name','city','place','app','relation') if k in slots}
    y['direction']=slots.get('direction')
    return validate(r)

def validate(r):
    check(r['version']=='1.1')
    v.validate(dict(r,version='1.0'))
    x,y=r['observed'],r['labels']
    c=x['context']
    strings='question old_person pending body person relation last_target audio player alarm saved_name riddle previous_question last_topic prior_assistant prior_user time12'.split()
    types={**dict.fromkeys(strings,str), 'age_seconds':int,'verified_matches':int,'resolved':bool,'addressed':bool,'old':dict,'recent':list}
    for k,val in c.items():
        check(k in types and type(val)==types[k])
        if type(val)==int: check(val>=0)
    for pair in c.get('recent',[]):
        v.fields(pair,'user billu')
        check(all(isinstance(s,str) for s in pair.values()))
    for k,b in x['device'].items():
        check(k in ('online','locked','in_call') and type(b)==bool)
    for k,options in [('polarity',['positive','negative','uncertain']),('risk',['low','medium','high']),('correction',['replace','cancel','clarify'])]:
        check(y[k] is None or y[k] in options)
    for k,value in y['entities'].items():
        check(k in y['arguments'] and y['arguments'][k]==value)
    if 'direction' in y['arguments']:check(y['direction']==y['arguments']['direction'])
    return r

def inputs(r):
    x=validate(r)['observed']
    return dict(text=x['normalized'],history=[(p['user'],p['billu']) for p in x['context'].get('recent',[])],device=dict(x['device']))
def batch(r,split):
    check(split==r['split'])
    return inputs(r),copy.deepcopy(r['labels'])

def masks(text):
    w=text.casefold().split()
    if len(w)>=4:
        for i in range(len(w)):
            yield (i,tuple(w[:i]+w[i+1:]))

def test():
    n=v.tests()
    a=dict(text='hello',id='a',context={},capability='chat',execute=False,family='f',group='g',label='greet',mode='reply',script='roman',slots={},source='test')
    r=upgrade(v.migrate(a))
    for field,key,value in [('observed','context',{'goal':'x'}),('observed','context',{'recent':[{'user':'a','billu':'b','answer':'x'}]}),('observed','device',{'locked':1}),('labels','risk','x'),('labels','polarity','x'),('labels','correction','x'),('labels','entities',{'person':'x'})]:
        q=copy.deepcopy(r);q[field][key]=value
        try: inputs(q)
        except ValueError:n+=1
        else:raise RuntimeError(key)
    try:batch(r,'evaluation')
    except ValueError:n+=1
    else:raise RuntimeError('split')
    q=copy.deepcopy(r);q['labels']['response']='hidden';q['observed']['context']['old']={'label':'hidden'}
    check(inputs(r)==inputs(q))
    check(set(masks('one two three four')) & set(masks('one two changed four')))
    return n

def run(root):
    out={'negative_tests':test()}
    tr=root/'14 Training data/CP03-v1.2/candidate.jsonl'
    ev=root/'02 Benchmarks/CP02-v0.4'
    g=ev/'gold.jsonl';i=ev/'inputs.jsonl'
    for p in (tr,g,i):check(hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(Path(__file__).with_name('baseline.json').read_text())[ 'sha256'][p.name])
    families=set();sessions={};exact=set();near=set();hits=[];unknown=collections.Counter()
    for split,pairs in [('candidate',((a,None) for a in v.rows(tr))),('evaluation',itertools.zip_longest(v.rows(i),v.rows(g)))]:
        ids=set();history=0
        for j,(a,b) in enumerate(pairs,1):
            try:
                check(a is not None and (b is not None or split=='candidate'))
                r=upgrade(v.migrate(a,b));x,y=batch(r,split)
                check(r['id'] not in ids);ids.add(r['id'])
                p=r['provenance'];s=p['session'];t=x['text']
                history+=bool(x['history'])
                unknown.update(k for k,val in y.items() if val is None)
                if s:
                    last,prior=sessions.get(s,(0,[]))
                    check(last+1==p['turn'] and prior==x['history'])
                    if y['response'] is not None:prior=(prior+[(a['text'],y['response'])])[-3:]
                    sessions[s]=(p['turn'],prior)
                if split=='candidate':
                    families.add(p['family']);exact.add(t);near.update(masks(t))
                else:
                    check(t not in exact)
                    flags=[k for k,bad in [('family',p['family'] in families),('one_token',any(m in near for m in masks(t)))] if bad]
                    if flags:hits.append([a['id'],*flags])
            except Exception as err:raise ValueError((split,j)) from err
        out[split]=[len(ids),history]
    out.update(sessions=len(sessions),null_labels=dict(unknown),review_counts=dict(collections.Counter(k for row in hits for k in row[1:])),review_rows=len(hits))
    check(out['candidate'][0]==116430 and out['evaluation'][0]==50000)
    Path(__file__).with_name('review.json').write_text(json.dumps(hits))
    Path(__file__).with_name('report.json').write_text(json.dumps(out,indent=2))
    return out
if __name__=='__main__':print(run(Path(sys.argv[1])) if len(sys.argv)>1 else test())