"""Evidence preflight only. Never releases a recording or edits source approval flags."""
from audit38 import *
import datetime as dt,sqlite3
today=dt.datetime.now(dt.timezone(dt.timedelta(hours=5,minutes=30))).date()
def validcode(x):
 return isinstance(x,str) and re.fullmatch('[A-Z][A-Z0-9_-]{2,63}',x) and x not in {'UNKNOWN','NONE','MISSING','PENDING'}
def reasons(e,ref,ratings,speakers,homes,revoked,registry,day):
 bad=set()
 for flag in ['training_consent_verified','training_rights_verified','consent_for_audio_retention','speaker_identity_verified','household_identity_verified','language_verified','directed_to_assistant','independent_transcript_reviewed']:
  if e.get(flag) is not True:bad.add(flag)
 for flag in ['bystander_present','contains_sensitive_data']:
  if e.get(flag) is not False:bad.add(flag)
 for field in ['speaker_code','household_code','training_consent_id','rights_evidence_id','auditor']:
  if not validcode(e.get(field)):bad.add(field)
 if e.get('speaker_code') in speakers or e.get('household_code') in homes:bad.add('evaluation_overlap')
 if e.get('training_consent_id') in revoked:bad.add('withdrawn')
 if not e.get('source_license_url') or e.get('source_license_url')!=ref['source']:bad.add('source_mismatch')
 if e.get('pcm_sha256')!=ref['id'] or e.get('source_revision')!=ref['revision']:bad.add('binding')
 if e.get('transcript_sha256')!=key(ref['transcript']):bad.add('transcript_binding')
 try:
  if dt.date.fromisoformat(e['consent_expiry'])<day:bad.add('expired')
 except (ValueError,TypeError,KeyError):bad.add('expiry_unverified')
 if len(ratings)!=2 or len({x[0] for x in ratings})!=2 or any(x[0] not in registry or x[0]==e.get('auditor') or x[1]!='clear' or norm(x[2])!=norm(ref['transcript']) for x in ratings):bad.add('blind_review_or_adjudication')
 return sorted(bad)
def main():
 private=out/'evidence';private.mkdir(exist_ok=True)
 def template(name,value):
  if not (private/name).exists():write(private/name,value)
 template('register.json',dict(verified=False,reviewers=[],excluded_speakers=[],excluded_households=[],revoked_consent_ids=[]))
 template('evidence.json',[])
 reg=j(private/'register.json');docs=j(private/'evidence.json')
 counts=C.Counter(d['pcm_sha256'] for d in docs)
 codes=C.defaultdict(set)
 for d in docs:codes[d.get('speaker_code')].add(d.get('household_code'))
 index={x['pcm_sha256']:x for x in docs}
 refs=j(audio/'report.json')['sources']
 ratings=C.defaultdict(list)
 if (out/'reviews.sqlite').exists():
  with sqlite3.connect((out/'reviews.sqlite').as_uri()+'?mode=ro',uri=True) as db:
   for h,r,s,t in db.execute("select item,reviewer,disposition,note from verdict where kind='audio'"):ratings[h].append((r,s,t))
 flags={x['id']:x['reasons'] for x in stream(out/'audio-decisions.jsonl')}
 if not set(index)<=set(flags):raise ValueError('Unknown PCM ID')
 report=C.Counter()
 with (out/'evidence-status.jsonl').open('w',encoding='utf8') as dest:
  for row in stream(audio/'manifest.jsonl'):
   h=row['pcm_sha256'];e=index.get(h,{})
   ref=dict(refs[row['source_key']],id=h,transcript=row['transcript'])
   bad=reasons(e,ref,ratings[h],reg['excluded_speakers'],reg['excluded_households'],reg['revoked_consent_ids'],reg['reviewers'],today)
   if reg['verified'] is not True:bad.append('registry_unverified')
   if counts[h]!=1:bad.append('missing_or_duplicate_evidence')
   if len(codes[e.get('speaker_code')])>1:bad.append('speaker_crosses_households')
   bad.extend(sorted(set(flags[h])&{'diagnostic_exposure','shared_second','pcm_failure','source_hash','low_similarity'}))
   report.update(bad);report['blocked' if bad else 'await_final_audit']+=1
   emit(dest,dict(id=h,reasons=bad,approved=False))
 write(here/'evidence-report.json',dict(report));print(report)
if __name__=='__main__':main()
