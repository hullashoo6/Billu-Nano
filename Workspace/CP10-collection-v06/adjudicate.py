from screen import *
import difflib
def score(a,b):
 return difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
def run():
 original=list(rows(root/'pilot-1000/manifest.jsonl'))
 assert len(original)==1000
 outcomes=collections.Counter()
 labels=collections.Counter()
 issues=collections.Counter()
 data=[]
 for i in original:
  k=i['pcm_sha256']
  ref=normal(i['transcript'])
  vals=[]
  for system in ['blind-asr-v05','blind-vosk-v05']:
   p=root/system/(k+'.txt')
   if not p.exists():raise RuntimeError('incomplete decode '+system)
   try:t=normal(p.read_text(encoding='utf-8-sig'))
   except UnicodeError:
    issues[system+'_encoding']+=1;t=None
    retry=review/'whisper_retry'/p.name
    if system=='blind-asr-v05' and retry.exists():
     try:t=normal(retry.read_text(encoding='utf-8-sig'))
     except UnicodeError:pass
     if t:issues['whisper_recovered']+=1
   if not t and system=='blind-asr-v05':
    last=review/'whisper_final'/p.name
    if last.exists():
     try:t=normal(last.read_text(encoding='utf-8-sig'))
     except UnicodeError:pass
     if t:issues['last_retry_recovered']+=1
   if not t and system=='blind-asr-v05':
    padded=review/'whisper_padded'/p.name
    if padded.exists():
     try:t=normal(padded.read_text(encoding='utf-8-sig'))
     except UnicodeError:pass
     if t:issues['padded_recovered']+=1
   if t=='':issues[system+'_empty']+=1
   vals.append(t or '')
  a,b=vals
  if a and b:issues['both_usable']+=1
  if a or b:issues['at_least_one_usable']+=1
  s,t=score(ref,a),score(ref,b)
  if not any(vals):result='no_usable_decode'
  elif ref in vals:result='exact_match_one_or_more'
  elif max(s,t)>=.8:result='high_similarity'
  elif max(s,t)<.35:result='low_similarity'
  else:result='intermediate_similarity'
  outcomes[result]+=1
  labels[i['bucket']]+=1
  data.append(dict(pcm=k,whisper_sim=round(s,4),vosk_sim=round(t,4),inter_model=round(score(a,b),4) if a and b else None,classification=result,native_approved=False))
 assert sum(outcomes.values())==1000
 summary=dict(original=1000,whisper_files=1000,vosk_files=1000,buckets=labels,classifications=outcomes,issues=issues,human_reviewed=0)
 (review/'independent-transcription.json').write_text(json.dumps(data))
 (here/'transcription-summary.json').write_text(json.dumps(summary,indent=2))
 active={i['pcm_sha256'] for i in rows(root/'collection-10000/manifest.jsonl')}
 summary['low_in_collection']=sum(i['classification']=='low_similarity' and i['pcm'] in active for i in data)
 (here/'transcription-summary.json').write_text(json.dumps(summary,indent=2))
 with (review/'listen-first.csv').open('w',newline='') as fd:
  w=csv.writer(fd);w.writerow(['wav','heard_words','reviewer','decision'])
  for i in sorted(data,key=lambda x:max(x['whisper_sim'],x['vosk_sim'])):w.writerow([i['pcm']+'.wav','','',''])
 print(summary)
if __name__=='__main__':run()