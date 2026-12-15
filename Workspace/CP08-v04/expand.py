from pathlib import Path as P
import csv,json,sys,collections,hashlib,random
D=P(__file__).parent
b=P('14 Training data');out=b/'CP08-review-v04'
sys.path.insert(0,str(b/'CP08-v03'))
from recover import held,root,recovered,norm,digest,matrix,masks,canon
def table(n):return list(csv.reader((D/n).open(encoding='utf8'),delimiter='|'))
def js(x):return json.dumps(x,sort_keys=True,ensure_ascii=False)
def write(p,rows):
 with p.open('w',encoding='utf8',newline='\n') as f:
  for x in rows:print(js(x),file=f)
stories=table('stories.psv');moves=table('moves.psv');locales=table('regions.psv');prefs=table('preferences.psv')
raw=[]
def emit(group,region,script,history,t,reply,act,gesture='attend',state=None):
 x=dict(history=history,text=t)
 y=dict(act=act,reply=reply,gesture=gesture,session_state=state or {},persist=False,execute=False)
 raw.append(dict(id=digest(js(x))[:24],inputs=x,labels=y,source='original_cp08_synthetic_v04',rights='review_only',speaker=None,script=['Devanagari','Roman'][script],regional_cue=region,split_group=group))
 return dict(user=t,billu=reply)
for n,(mood,hi,roman,topic,reply,question,joke) in enumerate(stories):
 for i,t in enumerate([hi,roman]):
  group='event_'+str(n)
  region,u,v,ans=locales[(n+4*i)%len(locales)]
  intro=[dict(user=[u,v][i],billu=ans)]
  event=emit(group,region,i,intro,t,reply,'acknowledge','listen',dict(theme=topic,tone_hint=mood))
  fh,fr,answer=table('follow.psv')[n]
  detail=emit(group,region,i,intro+[event],[fh,fr][i],answer,'follow_detail','listen')
  for act,a,c,resp,gesture in moves:
   if act in ('listen','privacy','silence','no_joke','joke'):
    emit(group,region,i,intro+[event,detail],[a,c][i],resp.format(question=question,joke=joke,topic=topic),act,gesture)
   emit(group,region,i,intro+[event],[a,c][i],resp.format(question=question,joke=joke,topic=topic),act,gesture)
for n,(dh,dr,*items) in enumerate(prefs):
 for i,domain in enumerate([dh,dr]):
  for j,old in enumerate(items):
   orig=old.split('/')[i];group='preference_'+str(n)
   t=[f'{domain} मेरी पहली पसंद है {orig}।',f'{domain} meri pehli pasand hai {orig}'][i]
   reply=['अच्छा, तो आपकी पसंद है ','समझ गया, आपने चुना ','अच्छा जी, आपकी पहली पसंद है '][j%3]+old.split('/')[0]+'।'
   first=emit(group,'hi',i,[],t,reply,'share_preference','attend',dict(preference=old.split('/')[0]))
   for z,new in enumerate(items):
    if old==new:continue
    newhi=new.split('/')[0];newword=new.split('/')[i];oldhi=old.split('/')[0]
    k=(n+j+z)%4
    turn=[(f'रुको, {orig} नहीं, {newword} कहना था।',f'ruko {orig} nahi {newword} kehna tha'),(f'मेरी बात सुधार लो, पहली पसंद {newword} है।',f'meri baat sudhar lo pehli pasand {newword} hai'),(f'गलती से {orig} बोल दिया, असल में {newword}।',f'galti se {orig} bol diya asal mein {newword}'),(f'चलो, जवाब बदलता हूँ। {newword} रखो पहले नंबर पर।',f'chalo jawab badalta hu {newword} rakho pehle number par')][k][i]
    response=[f'अच्छा, {newhi}।',f'ठीक है, पहली पसंद {newhi}।',f'समझ गया, {oldhi} नहीं, {newhi}।',f'तो अब पहले नंबर पर {newhi}।'][k]
    second=emit(group,'hi',i,[first],turn,response,'replace_preference','tilt',dict(preference=newhi))
    choices=[
     ('recall_new','तो अब मेरी पहली पसंद क्या है?','to ab meri pehli pasand kya hai',f'आपकी पहली पसंद है {newhi}।'),
     ('recall_old','बदलने से पहले क्या बताया था मैंने?','badalne se pehle kya bataya tha maine',f'पहले आपने {oldhi} कहा था।'),
     ('distinguish','दोनों नाम उसी क्रम में बोलो जिसमें मैंने बताए।','dono naam usi order mein bolo jisme maine bataye',f'पहले {oldhi}, फिर {newhi}।'),
     ('undo','नहीं, पहले वाला जवाब ही ठीक था।','nahi pehle wala jawab hi theek tha',f'ठीक है, फिर {oldhi} ही।'),
     ('clarify','वो वाली बात फिर से बताओ।','wo wali baat fir se batao','पहली वाली पसंद पूछ रहे हैं या बाद वाली?'),
     ('play','तुम्हारी बिल्ली वाली कमेंट्री में मेरा आखिरी जवाब सुनाओ।','apni billi wali commentary mein mera aakhri jawab sunao',f'म्याऊँ! आज का आखिरी जवाब है {newhi}।')]
    for act,hh,rr,answer in choices:
     if (n+z+j)%3==1:
      hh,rr={'recall_new':('अब सबसे ऊपर किसे रखा है मैंने?','ab top pe kya rakha hai maine'),'recall_old':('शुरू में क्या पसंद बताई थी?','shuru mein kya pasand batayi thi'),'distinguish':('पहले क्या था, फिर क्या कहा मैंने?','pehle kya tha phir kya kaha maine'),'undo':('बदलना नहीं है, शुरू वाली पसंद रहने दो।','badalna nahi hai shuru wali pasand rehne do'),'clarify':('अरे वही वाला, समझे?','are wahi wala samjhe'),'play':('अपनी म्याऊँ के साथ मेरी नई पसंद दोहराओ।','apni meow ke saath meri nayi pasand dohrao')}[act]
     elif (n+z+j)%3==2:
      hh,rr={'recall_new':(f'{dh} आखिर मैंने क्या चुना?',f'{dr} aakhir maine kya chuna'),'recall_old':(f'{dh} शुरू में मेरा क्या जवाब था?',f'{dr} shuru mein mera kya jawab tha'),'distinguish':(f'{dh} मेरे दोनों जवाब क्रम से बताओ।',f'{dr} mere dono jawab order mein batao'),'undo':(f'{dh} मेरी पहली बात ही मानो, दूसरी भूल जाओ।',f'{dr} meri pehli baat hi maano doosri bhool jao'),'clarify':(f'{dh} वही वाली चीज़ बताओ ना।',f'{dr} wahi wali cheez batao na'),'play':('बिल्लू महाराज, ज़रा म्याऊँ करके आखिरी चुनाव सुनाइए।','billu maharaj meow karke aakhri chunav sunaiye')}[act]
     emit(group,'hi',i,[first,second],[hh,rr][i],answer,act,'play' if act=='play' else 'attend',dict(preference=oldhi if act=='undo' else newhi))
assert len({r['id'] for r in raw})==len(raw)
heldset={norm(x) for x in held(root) if x}
for _,texts in recovered():heldset.update(norm(t) for t in texts if t)
assert digest('\n'.join(sorted(heldset)))==json.loads((b/'CP08-v03/report.json').read_text())['set_hash']
for c in csv.DictReader((b/'CP08-v03/companion.psv').open(encoding='utf8'),delimiter='|'):
 heldset.update(norm(c[key]) for key in ['prior','user'] if c[key])
assert {digest(t) for t in heldset}==set((b/'CP08-review-v03/exclude.sha256').read_text().splitlines())
idx={k for t in heldset for k in masks(t)}
blocked=set()
for file in ['excluded.json','hold.json']:
 blocked.update(json.loads((b/'CP08-v01'/file).read_text()))
blocked.update(r['id'] for r in map(json.loads,(b/'CP05-H009-review/quarantine.jsonl').open(encoding='utf8')))
for version in ('v01','v02'):blocked.update(json.loads((b/'CP08-v03'/(version+'-hold.json')).read_text()))
for file in ['CP03-v1.2/candidate.jsonl','CP05-H009-review/additions.jsonl','CP08-review-v02/candidates.jsonl']:
 for r in map(json.loads,(b/file).open(encoding='utf8')):
  if r['id'] in blocked:
   t=norm(r['text'] if 'text' in r else r['inputs']['text']);heldset.add(t);idx.update(masks(t))
def phrases(r):return [norm(r['inputs']['text'])]+[norm(h['user']) for h in r['inputs']['history']]
forms=sorted({s for r in raw for s in phrases(r)})
ids={};X,w=matrix(sorted(heldset),ids);T=X.T.tocsr()
bad=set()
for start in range(0,len(forms),128):
 batch=forms[start:start+128];Q,_=matrix(batch,ids,w)
 for s,score in zip(batch,(Q@T).max(axis=1).toarray().ravel()):
  if s in heldset or score>=.85 or any(m in idx for m in masks(s)):bad.add(s)
good=[r for r in raw if not bad.intersection(phrases(r))]
print('blocked forms',bad)
random.Random(22).shuffle(good)
write(out/'companion.jsonl',good)
with (out/'companion-blind.csv').open('w',encoding='utf-8-sig',newline='') as f:
 wr=csv.writer(f);wr.writerow(['id','prior_dialogue','user','expected_handling','natural','comment','reviewer_code'])
 for r in good:
  x=r['inputs'];wr.writerow([r['id'],js(x['history']),x['text'],'','','',''])
report=dict(generated=len(raw),retained=len(good),distinct_prompts=len({norm(r['inputs']['text']) for r in good}),distinct_replies=len({r['labels']['reply'] for r in good}),families=len({r['split_group'] for r in good}),acts=dict(collections.Counter(r['labels']['act'] for r in good)),scripts=dict(collections.Counter(r['script'] for r in good)),regions=dict(collections.Counter(r['regional_cue'] for r in good)),sha256=hashlib.sha256((out/'companion.jsonl').read_bytes()).hexdigest())
print(report);(D/'expansion.json').write_text(json.dumps(report,indent=2))
