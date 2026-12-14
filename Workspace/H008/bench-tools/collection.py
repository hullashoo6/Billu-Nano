import itertools,csv,random,sys,hashlib,collections,wave
from pathlib import Path
rng=random.Random(941)
goals=['open familiar app','ask time or date','change brightness','torch request','adjust ring volume','exit mute','change media volume','call relative','draft message','ambiguous contact','correct name','alarm fraction','timer','correct time','cancel pending work','negated task','reported speech','ordinary conversation','complaint','switch from chat to a task']
if len(sys.argv)==1:
 with open('recording_slots.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(['slot','speaker_slot','variety_target','setting','goal_only','state'])
  for s in range(250):
   prompts=goals[:];rng.shuffle(prompts)
   for j,g in enumerate(prompts):w.writerow([f'R{s*20+j+1:04}',f'P{s+1:03}',['standard','urban mixed','Rajasthani influence','Haryanvi influence','Bhojpuri influence','Awadhi influence','Braj influence','Bundeli influence','Punjabi influence','Marathi influence'][s%10],['quiet','fan','distance','household'][j%4],g,'UNRECORDED'])
else:
 # Inventory from consent coordinator, never include real names or contact details.
 slots={x['slot']:x for x in csv.DictReader(open('recording_slots.csv'))}
 train=set(Path(sys.argv[2]).read_text().splitlines())
 used=set();seen=set();speakers={};owner={}
 for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')):
  k=r['slot'];p=r['speaker_code'];s=slots[k]['speaker_slot']
  if k in used or not p or p in train or r['consent']!='yes' or not r['transcript'].strip() or not r['goal'].strip():raise ValueError(k)
  if speakers.setdefault(s,p)!=p or owner.setdefault(p,s)!=s:raise ValueError('speaker collision '+k)
  with wave.open(r['file'],'rb') as a:
   assert (a.getnchannels(),a.getframerate(),a.getsampwidth())==(1,16000,2)
   raw=a.readframes(a.getnframes());h=hashlib.sha256(raw).hexdigest()
   assert len(raw)>3200 and h not in seen and len(set(raw))>2
   seen.add(h);used.add(k)
 print(len(used),'valid slots,',len(slots)-len(used),'missing')
