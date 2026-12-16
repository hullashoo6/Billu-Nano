import unittest
from desk38 import *
from preflight38 import reasons,today
from field38 import validate
class Audit(unittest.TestCase):
 def setUp(self):
  self.db=connect(':memory:')
  self.slots={'S1':dict(speaker_slot='P001',goal_only='time'),'S2':dict(speaker_slot='P002',goal_only='time')}
  self.x=dict(slot='S1',speaker_code='SP01',household_code='HH01',consent_id='C01',consent_verified=True,withdrawn=False,first_attempt=True,outcome='missed_wake',goal='time',pcm_sha256='a'*64)
 def tearDown(self):self.db.close()
 def test_listener(self):
  save(self.db,'audio','a','REV1','clear','hello')
  with self.assertRaises(sqlite3.IntegrityError):save(self.db,'audio','a','REV1','clear','hello')
  save(self.db,'audio','a','REV2','reject','sensitive')
  self.assertEqual(summarize(self.db)['audio','adjudicate'],1)
  with self.assertRaises(ValueError):save(self.db,'audio','a','REV3','clear','hello')
 def test_real_queues_no_audio(self):
  w=tk.Tk();w.withdraw()
  d=Desk(w,self.db);d.code.insert(0,'REV01')
  for k,n in [('audio',10000),('device',500),('text',338)]:
   d.kind.set(k);d.start();w.update();self.assertEqual(len(d.rows)+1,n)
  w.destroy()
 def test_revocation(self):
  r=reasons({'training_consent_id':'C01','training_rights_verified':'false'},dict(id='d',source='s',revision='r',transcript='t'),[],[],[],['C01'],[],today)
  self.assertTrue({'withdrawn','training_rights_verified','blind_review_or_adjudication','expiry_unverified'}<=set(r))
 def test_shape(self):
  self.assertEqual(shape('बिल्लू फोन १२'),shape('phone 12'))
  self.assertNotEqual(shape('बत्ती जलाओ'),shape('बत्ती मत जलाओ'))
 def test_separation(self):
  r=validate([self.x],self.slots,[],['HH01'])
  self.assertEqual(r['flags']['seen_in_development'],1)
  self.assertFalse(r['certified'])
 def test_identity(self):
  r=validate([self.x,dict(self.x,slot='S2')],self.slots,[],[])
  self.assertEqual(r['flags']['identity_conflict'],1)
  self.assertEqual(r['flags']['audio_id'],1)
 def test_missed_wake(self):
  r=validate([self.x],self.slots,[],[])
  self.assertEqual(r['received'],1);self.assertFalse(r['flags'])
 def test_bad_consent(self):
  self.assertEqual(validate([dict(self.x,consent_verified='no')],self.slots,[],[])['flags']['consent'],1)
 def test_exposed_benchmark(self):
  rows=list(stream(out/'benchmark.jsonl'))
  self.assertEqual(len(rows),50000);self.assertFalse(any(x['release'] for x in rows))
  self.assertEqual(sum(x['family_hold'] for x in rows),28300)
 def test_all_decisions(self):
  for file,n in [('review-groups',250000),('audio-decisions',10000),('evidence-status',10000)]:
   ids=set()
   for x in stream(out/(file+'.jsonl')):
    self.assertIs(x['approved'],False);ids.add(x['id'])
   self.assertEqual(len(ids),n)
 def test_paired(self):
  d=j(here/'paired180.json');s=j(here/'sra180.json')
  self.assertEqual(d['selection_sha'],s['selection_sha'])
  for m in [s,*d['models'].values()]:
   g=m['groups'];self.assertEqual(g['all']['ref_words'],4171)
   self.assertEqual(sum(x['word_edits'] for k,x in g.items() if k!='all'),g['all']['word_edits'])
   self.assertEqual([x['clips'] for k,x in g.items() if k!='all'],[30]*6)
 def test_authoring(self):
  self.assertEqual(len(table(out/'field/functional-authoring.csv')),3258)
  self.assertEqual(len(list((out/'field').glob('P*.csv'))),250)
if __name__=='__main__':unittest.main()
