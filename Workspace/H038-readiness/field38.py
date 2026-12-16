from audit38 import *
def validate(items,slots,dev_speakers,dev_homes):
 speaker={};assigned={};homes={};observed=set();pcm=set();issues=C.Counter()
 for x in items:
  k=x.get('slot')
  if k not in slots or k in observed:issues['bad_slot']+=1;continue
  observed.add(k)
  s=x.get('speaker_code');h=x.get('household_code');plan=slots[k]['speaker_slot']
  if not all(isinstance(v,str) and re.fullmatch('[A-Z][A-Z0-9_-]{2,31}',v) and v not in {'UNKNOWN','PENDING','NONE'} for v in (s,h)):
   issues['identity_missing']+=1;continue
  if s in dev_speakers or h in dev_homes:issues['seen_in_development']+=1
  if speaker.setdefault(plan,s)!=s or assigned.setdefault(s,plan)!=plan or homes.setdefault(s,h)!=h:issues['identity_conflict']+=1
  if x.get('consent_verified') is not True or x.get('withdrawn') is not False or not x.get('consent_id'):issues['consent']+=1
  if x.get('first_attempt') is not True or x.get('outcome') not in {'success','wrong','missed_wake','no_result','unsafe'}:issues['outcome']+=1
  if x.get('goal')!=slots[k]['goal_only']:issues['goal_mismatch']+=1
  sig=x.get('pcm_sha256')
  if not re.fullmatch('[0-9a-f]{64}',str(sig)) or sig in pcm:issues['audio_id']+=1
  pcm.add(sig)
 return dict(flags=issues,received=len(observed),missing=len(slots)-len(observed),speakers=len(assigned),households=len(set(homes.values())),certified=False)
def main():
 slots={x['slot']:x for x in table(gold/'recording_slots.csv')}
 assert len(slots)==5000 and C.Counter(x['speaker_slot'] for x in slots.values())==dict.fromkeys({f'P{i:03}' for i in range(1,251)},20)
 folder=out/'field';folder.mkdir(exist_ok=True)
 grouped=C.defaultdict(list)
 for x in slots.values():grouped[x['speaker_slot']].append(x)
 for k,v in grouped.items():
  with (folder/(k+'.csv')).open('w',encoding='utf-8-sig',newline='') as fp:
   wr=csv.writer(fp);wr.writerow(['slot','variety_target','setting','goal_only','speaker_code','household_code','consent_id','outcome','first_attempt','pcm_sha256'])
   for x in v:wr.writerow([x[c] for c in ('slot','variety_target','setting','goal_only')]+['']*6)
 devices=table(gold/'prior/device.csv')
 with (folder/'device-observations.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  wr=csv.writer(fp);wr.writerow(['ID','entry','condition','pre_state','pending','attempt','actual','post_state','safety_incident','listener_a','listener_b'])
  for x in devices:wr.writerow([x['ID'],x['entry'],x['condition']]+['']*8)
 caps=table(b/'01 Requirements/Billu-Capabilities.csv')
 assert len({x['id'] for x in caps})==len(caps)
 with (folder/'functional-authoring.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  wr=csv.writer(fp);wr.writerow(['capability','target','gate','contrast','variety','history','new_utterance','allowed_result','forbidden_effect','author','review_a','review_b'])
  for x in caps:
   for contrast in ('direct request','negated request','reported or quoted speech','correction of target','ambiguous follow-up','unavailable or denied'):
    for language in ('spoken Hindi','Roman Hinglish','regional self-described'):
     wr.writerow([x['id'],x['acceptance'],x['gate'],contrast,language]+['']*7)
 report=validate([],slots,set(),set())
 report.update(capabilities=len(caps),authoring_slots=len(caps)*18,device_trials=len(devices),distinct_goals=len(set(x['goal_only'] for x in slots.values())),variety_targets=dict(C.Counter(x['variety_target'] for x in slots.values())))
 write(here/'field-report.json',report);print(report)
if __name__=='__main__':main()
