import unittest, tempfile, json
from pathlib import Path
from test_consented_enrollment import record
from screen import screen, run, FLAGS


def sample(i='A'):
    return dict(record(i), pcm_sha256=i*64, augmented=False, bystander_present=False,
                contains_sensitive_data=False, transcript='test', transcriber_code='T1', topic='correction')


class Screening(unittest.TestCase):
    def check(self,*rows):
        return screen(rows,{'P0'},{'H0'},{'revoked'})[1]

    def test_flags(self):
        for key in FLAGS:
            for value in ('false',1,None,False):
                self.assertEqual(self.check(dict(sample(),**{key:value}))['blocked'],1)

    def test_identity_conflict(self):
        self.assertEqual(self.check(sample(),dict(sample('B'),speaker_code=' s1 ',household_code='H2'))['blocked'],2)

    def test_duplicate_audio(self):
        self.assertEqual(self.check(sample(),dict(sample('B'),pcm_sha256='a'*64))['blocked'],2)

    def test_controls(self):
        for key,value in [('speaker_code',' p0 '),('household_code','h0'),('training_consent_id','Revoked'),
            ('transcript_auditor_identity',' t1 '),('augmented',True),('transcript',' '),
            ('bystander_present',None),('contains_sensitive_data',True),('consent_expiry','2001-01-01')]:
            self.assertEqual(self.check(dict(sample(),**{key:value}))['blocked'],1)

    def test_positive(self):
        report=self.check(sample(),dict(sample('B'),speaker_code='s2'))
        self.assertEqual(report['review_only'],2)
        self.assertEqual(len(report['splits']),1)
        self.assertEqual(report['training_cleared'],0)
        self.assertEqual(report['coverage']['topic']['correction'],2)

    def test_missing_ledgers(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            (p/'full.jsonl').write_text(json.dumps(sample()))
            for name in ['cp02-speakers','cp02-homes','revoked']:
                with self.assertRaises(FileNotFoundError): run(p,p/'out')
                (p/(name+'.txt')).write_text('P0' if name!='revoked' else '')
            (p/'cp02-homes.txt').write_text('')
            with self.assertRaises(ValueError): run(p,p/'out')
            self.assertFalse((p/'out').exists())
            (p/'cp02-homes.txt').write_text('H0')
            run(p,p/'out')
            self.assertEqual(json.loads((p/'out/summary.json').read_text())['review_only'],1)
