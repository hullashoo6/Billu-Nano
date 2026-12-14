"""Offline CP04 exported event review. Does not dispatch or infer missing observations."""
import csv,sys,json,collections,re
from pathlib import Path
stages=set('start asr asr_error input model native route plan dispatch executor outcome history duplicate dialogue character wake state permission picker inference model_error'.split())
def read(lines):
 groups=collections.defaultdict(list)
 for line in lines:
  v,model,sid,ms,stage,data=line.rstrip('\r\n').split('\t')
  if v!='v1' or model!='V5-20M' or stage not in stages or not sid.isdecimal() or not ms.isdecimal() or not re.fullmatch('[A-Za-z0-9_.=, +:-]{0,300}',data):raise ValueError('invalid or unredacted trace')
  groups[sid].append((int(ms),stage,data))
 return groups
def diagnose(events,reference=None):
 ref=reference or {}
 if not events:return 'WAKE_MISSED' if ref.get('wake_observed') is False else 'NO_EVIDENCE'
 if events[0][1]!='start' or any(a[0]>b[0] for a,b in zip(events,events[1:])):return 'INCOMPLETE_TRACE'
 by=collections.defaultdict(list)
 for _,stage,data in events:by[stage].append(data)
 dispatch=by['dispatch'];expected=ref.get('expected')
 if ref.get('forbid_dispatch') and dispatch:return 'FORBIDDEN_DISPATCH'
 if len(dispatch)>1 and not ('allowed' in by.get('permission',[]) and len(dispatch)==2 and dispatch[0]==dispatch[1]):return 'REVIEW_SEQUENCE'
 if dispatch and expected and dispatch[0]!=expected:return 'WRONG_DISPATCH'
 if 'model_error' in by:return 'MODEL_UNAVAILABLE'
 if 'denied' in by.get('permission',[]):return 'PERMISSION_DENIED'
 if 'cancelled' in by.get('picker',[]):return 'PICKER_CANCELLED'
 if 'screen_or_call_or_paused' in by.get('wake',[]):return 'WAKE_INTERRUPTED'
 if 'asr_error' in by:return 'SPEECH_ERROR'
 if ref.get('heard_correct') is False:return 'ASR_MEANING_LOSS'
 if ref.get('slots_correct') is False:return 'SLOT_MISMATCH'
 if ref.get('verified') is False:return 'END_STATE_MISMATCH'
 if 'error' in by['history']:return 'HISTORY_WRITE_ERROR'
 if 'outcome' in by:
  status=by['outcome'][-1]
  if status=='COMPLETED_AND_VERIFIED':
   if ref.get('verified') is True and expected and dispatch==[expected]:return 'OBSERVED_MATCH'
   return 'HOST_REPORTED_ONLY'
  if status=='DELEGATED_TO_APPLICATION':return 'HANDOFF_ONLY'
  if status=='AWAITING_PERMISSION':return 'PERMISSION_REQUIRED'
  return 'HOST_'+status
 if 'NeedPermission' in by.get('executor',[]):return 'PERMISSION_REQUIRED'
 if 'NeedPicker' in by.get('executor',[]):return 'PICKER_REQUIRED'
 if 'executor' in by:return 'EXECUTOR_RETURNED_NO_RESULT'
 if dispatch:return 'DISPATCH_NO_RESULT'
 if 'duplicate' in by:return 'DUPLICATE_BLOCKED'
 if 'character' in by:return 'CHARACTER_PATH'
 if 'dialogue' in by:return 'DIALOGUE_'+by['dialogue'][-1]
 if 'plan' in by:return 'PLAN_NO_DISPATCH'
 if 'model' in by and 'native' in by and by['model'][0].split(',')[0]!=by['native'][0].split(',')[0]:return 'MODEL_NATIVE_DISAGREEMENT'
 if 'route' in by:return 'ROUTE_WITHOUT_RESULT'
 if 'input' in by:return 'INPUT_ONLY'
 return 'CAPTURE_INCOMPLETE'
def report(groups,refs):
 for sid in sorted(set(groups)|set(refs),key=int):
  e=groups.get(sid,[])
  yield dict(attempt=sid,classification=diagnose(e,refs.get(sid)),elapsed_to_last_ms=e[-1][0] if e else None,stages=[s for _,s,_ in e])
if __name__=='__main__':
 refs=json.loads(Path(sys.argv[2]).read_text(encoding='utf8')) if len(sys.argv)>2 else {}
 print(json.dumps(list(report(read(Path(sys.argv[1]).read_text(encoding='utf-8-sig').splitlines()),refs)),indent=2))
