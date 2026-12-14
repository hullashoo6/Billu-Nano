"""Run beside 04/v02 in the extracted transfer. Never emit trace payloads."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'v02'))
from evidence import analyse,read
def review(events,ref):
 r=analyse(events,ref)
 stages=[s for _,s,_ in events]
 key=['start','input','dispatch','executor','outcome']
 if r['result']=='OBSERVED_MATCH' and ([s for s in stages if s in key]!=key or stages.count('history')>1 or ('history' in stages and stages.index('history')<stages.index('outcome'))):
  r['result']='REVIEW_SEQUENCE'
 if ref.get('history_enabled') is False and any(s=='history' and d=='saved' for _,s,d in events):
  r['signals'].append('unexpected_history_write')
  if r['result']=='OBSERVED_MATCH':r['result']='REVIEW_PRIVACY'
 if r['result'].startswith(('HOST_','DIALOGUE_')):r['result']='HOST_OR_DIALOGUE_ONLY'
 return r
if __name__=='__main__':
 if len(sys.argv)==1:
  trace=list(enumerate(['start','input','dispatch','executor','outcome','history']))
  e=[(i,s,d) for (i,s),d in zip(trace,['mic','','CALENDAR_DAY','Done','COMPLETED_AND_VERIFIED','off'])]
  ref=dict(expected='CALENDAR_DAY',verified=True,history_enabled=False)
  for events,result in [(e,'OBSERVED_MATCH'),(e[:2]+[(2,'dispatch','NAVIGATE')]+e[3:],'WRONG_DISPATCH'),(e[:-1]+[(5,'history','saved')],'REVIEW_PRIVACY'),([(i,s,d) for i,(_,s,d) in enumerate([e[j] for j in [0,1,4,2,3,5]])],'REVIEW_SEQUENCE')]:
   if review(events,ref)['result']!=result:raise ValueError(result)
  print('4/4 synthetic replay cases passed')
 else:
  groups=read(Path(sys.argv[1]).read_text(encoding='utf-8-sig').splitlines())
  refs=json.loads(Path(sys.argv[2]).read_text(encoding='utf8'))
  print(json.dumps({k:review(groups[k],refs.get(k,{})) for k in sorted(set(groups)|set(refs),key=int)},indent=2))
