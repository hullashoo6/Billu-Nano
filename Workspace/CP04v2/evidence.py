from replay import *
def analyse(events,ref):
 base=diagnose(events,ref)
 exp=ref.get('expected')
 found=collections.defaultdict(list)
 for _,s,d in events:found[s].append(d.split(',')[0])
 causes=[]
 if ref.get('heard_correct') is False:causes.append('speech_meaning_loss')
 if ref.get('slots_correct') is False:causes.append('slot_mismatch')
 if exp and ref.get('heard_correct') is True:
  for key in ['model','native','dispatch']:
   if len(found[key])==1 and found[key][0]!=exp:causes.append(key+'_differs')
 state='unverified'
 pattern=r'(before|after),torch=(true|false),ringer=(\d+),levels=(\d+,\d+,\d+,\d+,\d+)'
 obs=[(i,re.fullmatch(pattern,d)) for i,(_,s,d) in enumerate(events) if s=='state']
 dispatch=[i for i,(_,s,d) in enumerate(events) if s=='dispatch']
 if len(obs)==2 and all(m for i,m in obs) and len(dispatch)==1 and obs[0][0]<dispatch[0]<obs[1][0] and found['dispatch']==[exp]:
  a,b=[m.groups() for i,m in obs]
  if (a[0],b[0])==('before','after'):
   if exp in ('FLASHLIGHT_ON','FLASHLIGHT_OFF'):
    state='consistent' if (b[1]=='true')==(exp=='FLASHLIGHT_ON') else 'mismatch'
   if exp in ('VOLUME_UP','VOLUME_DOWN') and ref.get('stream') in ['media','ring','notification','system','alarm']:
    j=['media','ring','notification','system','alarm'].index(ref['stream'])
    delta=(int(b[3].split(',')[j])-int(a[3].split(',')[j]))*(1 if exp=='VOLUME_UP' else -1)
    state='consistent' if delta>0 else 'opposite' if delta<0 else 'unchanged_check_limits'
 if state in ['opposite','mismatch']:causes.append('device_state_differs')
 if state in ['consistent','opposite','mismatch'] and type(ref.get('verified'))==bool and ref['verified']!=(state=='consistent'):causes.append('evidence_conflict')
 if 'evidence_conflict' in causes:base='REVIEW_CONFLICT'
 elif 'device_state_differs' in causes:base='END_STATE_MISMATCH'
 return dict(result=base,signals=causes,state=state)
if __name__=='__main__':
 g=read(Path(sys.argv[1]).read_text(encoding='utf-8-sig').splitlines())
 refs=json.loads(Path(sys.argv[2]).read_text(encoding='utf8'))
 print(json.dumps({i:analyse(g[i],refs.get(i,{})) for i in sorted(set(g)|set(refs),key=int)},indent=2))
