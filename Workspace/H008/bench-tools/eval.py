from pathlib import Path as P
import sys,csv,json,collections
sys.path.insert(0,'../V6')
import model,infer,old
gold=list(map(json.loads,open('gold.jsonl',encoding='utf8')))
risk=set('candidate resolve_contact confirm_draft ordered_candidates confirm_pending confirm_contact host_check'.split())
mapid={x['ID']:x['Native enum if present'] for x in csv.DictReader(open('../cp2/CP01-Access.csv',encoding='utf-8-sig'))}
mapid.update({'problem.quiet':'QUIET_COMPLAINT','problem.loud':'LOUD_COMPLAINT'})
with open('diagnostic.csv','w',newline='') as o:
 w=csv.writer(o);w.writerow(['model','family','n','action_mode_flags','comparable_intents','correct_intents'])
 for ver,n in [(5,10),(5,20),(5,28),(6,20),(6,30),(6,40)]:
  infer.feats=old.feats if ver==5 else model.feats
  b=infer.Billu(f'../V{ver}/m{n}.bin');d=collections.defaultdict(collections.Counter)
  for x in gold:
   if x['section'] in ('dynamic','multi'):continue
   a=d[x['family']];a['n']+=1
   y=b.score(x['text']);a['flag']+=int(y.get('mode') in risk)
   k=mapid.get(x['expected']['goal'])
   if k and k in b.labels[0]:
    a['valid']+=1;a['ok']+=int(y['intent']==k)
  for f,a in d.items():w.writerow([f'V{ver}-{n}',f,a['n'],a['flag'],a['valid'],a['ok']])
  o.flush();print(ver,n,flush=True)
