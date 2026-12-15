import unittest,tempfile
from pathlib import Path
from consented_enrollment import eligibility,revoke

def record(i,home='H1',speaker='S1'):
 return dict(id=i,household_code=home,speaker_code=speaker,training_consent_id='C'+i,training_consent_verified=True,training_rights_verified=True,consent_for_audio_retention=True,speaker_identity_verified=True,household_identity_verified=True,independent_transcript_reviewed=True,language_verified=True,source_license_url='owner_direct_signed',directed_to_assistant=True,transcript_auditor_identity='Auditor-X')
class Tests(unittest.TestCase):
 def test_same_household_stays_same_split(self):
  a=record('A');b=record('B',speaker='S2')
  x=list(eligibility([a,b]));self.assertEqual(x[0]['provisional_split'],x[1]['provisional_split'])
 def test_cp02_speaker_blocks(self):
  x=list(eligibility([record('A')],cp02_speakers={'S1'}));self.assertEqual(x[0]['eligibility'],'BLOCKED')
 def test_cp02_household_blocks(self):
  x=list(eligibility([record('A')],cp02_homes={'H1'}));self.assertEqual(x[0]['eligibility'],'BLOCKED')
 def test_explicit_retention_required(self):
  a=record('A');a['consent_for_audio_retention']=False;self.assertEqual(list(eligibility([a]))[0]['eligibility'],'BLOCKED')
 def test_denies_unindependently_reviewed(self):
  a=record('A');a.pop('transcript_auditor_identity');self.assertEqual(list(eligibility([a]))[0]['eligibility'],'BLOCKED')
 def test_revocation_blocks(self):
  a=record('A');self.assertEqual(list(eligibility([a],revoked_consents={'CA'}))[0]['eligibility'],'BLOCKED')
 def test_no_claim_of_deletion(self):
  with tempfile.TemporaryDirectory() as p:
   r=revoke(Path(p)/'revoked.txt','CA');self.assertFalse(r['recording_file_deletion_verified'])
 def test_split_conflict_blocks(self):
  a=record('A');a['split']='heldout';x=list(eligibility([a],existing_assignments={'H1':'train'}));self.assertEqual(x[0]['eligibility'],'BLOCKED')
 def test_duplicate_id_blocks(self):
  a=record('A');x=list(eligibility([a,a]));self.assertEqual(x[0]['eligibility'],'BLOCKED')
if __name__=='__main__':unittest.main()
