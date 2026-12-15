"""Fail-closed consent ledger and speaker/household split assignment for CP10 private candidates.
No recording, audio copying, external upload, human consent invention or training approval.
"""
from __future__ import annotations
import collections,datetime,hashlib,json,sys
from pathlib import Path
from typing import Iterable

ALLOWED={'train','dev','heldout'}
REQUIRED=('id','speaker_code','household_code','training_consent_id','training_consent_verified','training_rights_verified','consent_for_audio_retention','speaker_identity_verified','household_identity_verified','independent_transcript_reviewed','language_verified','source_license_url')

def eligibility(rows:Iterable[dict],cp02_speakers=(),cp02_homes=(),revoked_consents=(),existing_assignments=None):
 assignments=dict(existing_assignments or {});summary=collections.Counter();issues=collections.defaultdict(list);by_house=collections.defaultdict(list);cp02_speakers=set(cp02_speakers);cp02_homes=set(cp02_homes);revoked=set(revoked_consents);seen=set()
 rows=list(rows)
 for row in rows:
  id=row.get('id','');speaker=row.get('speaker_code');home=row.get('household_code');cid=row.get('training_consent_id')
  if not id or id in seen:issues[id].append('missing_or_duplicate_id')
  seen.add(id)
  if not home or not speaker:issues[id].append('speaker_household_missing')
  if speaker in cp02_speakers or home in cp02_homes:issues[id].append('cp02_speaker_or_household_conflict')
  for k in REQUIRED:
   if not row.get(k):issues[id].append('required_'+k)
  if cid in revoked:issues[id].append('consent_revoked')
  if row.get('bystander_present') or row.get('contains_sensitive_data'):issues[id].append('bystander_or_sensitive_clip')
  if row.get('speaker_identity_verified') and row.get('household_identity_verified') and home and speaker:by_house[home].append(row)
  if row.get('consent_expiry'):
   try:
    if datetime.date.fromisoformat(row['consent_expiry']) < datetime.date.today():issues[id].append('expired')
   except ValueError:issues[id].append('invalid_expiry')
  if row.get('split') in ('train','dev','heldout') and home in assignments and assignments[home]!=row['split']:
   issues[id].append('household_split_conflict')
 # Pseudonymized household-stable splits. Family members ALWAYS stay in the same split.
 for home,items in by_house.items():
  split=assignments.get(home)
  if split not in ALLOWED:
   code=int(hashlib.sha256(('Billu-CP10-split-v02|'+home).encode()).hexdigest()[:8],16)%100
   split='train' if code<80 else 'dev' if code<90 else 'heldout'
  assignments[home]=split
 for row in rows:
  id=row.get('id','');home=row.get('household_code');proposed=assignments.get(home)
  if row.get('split') in ALLOWED and proposed!=row['split']:issues[id].append('requested_split_not_household_stable')
  if not row.get('directed_to_assistant',False):issues[id].append('not_addressed_speech')
  if row.get('transcript_auditor_identity') is None:issues[id].append('independent_transcript_reviewer_unidentified')
  decision='BLOCKED' if issues[id] else 'eligible_after_independent_source_and_rights_audit'
  summary[decision]+=1
  yield {'id':id,'household_code':home,'speaker_code':row.get('speaker_code'),'provisional_split':proposed,'eligibility':decision,'reason_codes':sorted(set(issues[id]))}


def revoke(index:Path,consent_id:str):
 """The caller must delete local WAVs separately with verified identifiers after explicit action.
 This function does not pretend a user's audio was destroyed or update training weights.
 """
 assert consent_id and '/' not in consent_id and '\\' not in consent_id
 index.parent.mkdir(parents=True,exist_ok=True)
 previous=set(index.read_text(encoding='utf8').splitlines()) if index.exists() else set()
 previous.add(consent_id)
 index.write_text('\n'.join(sorted(previous))+'\n',encoding='utf8')
 return {'revoked_consent_id':consent_id,'recording_file_deletion_verified':False,'model_retraining_required_if_used':True}

