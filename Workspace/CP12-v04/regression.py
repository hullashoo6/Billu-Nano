import unittest
from paired import *
from score import *
class Audit(unittest.TestCase):
 def test_sample(self):
  self.assertEqual(len({x['pcm_sha256'] for x in sample}),30)
  self.assertEqual(list(collections.Counter(x['bucket'] for x in sample).values()),[10]*3)
 def test_equal_inputs(self):
  report=json.loads((here/'paired-results.json').read_text())['models']
  self.assertEqual(len(report),8)
  for model in report.values():
   self.assertEqual(model['scores']['all']['clips'],30)
   self.assertEqual(model['scores']['all']['ref_words'],556)
   self.assertEqual(sum(model['scores'][g]['word_edits'] for g in groups),model['scores']['all']['word_edits'])
 def test_bilingual(self):
  self.assertEqual(words('मुझे {Coffee} <noise> चाहिए।'),['मुझे','coffee','चाहिए'])
 def test_files(self):
  for name in ['sra','front','indic','stream']:
   for f,h in json.loads((here/(name+'.json')).read_text())['files'].items():
    self.assertEqual(sha(work/name/f),h)
 def test_vocabulary_guard(self):
  self.assertGreater(json.loads((here/'bias.json').read_text())['grammar_output_nonempty'],0)
if __name__=='__main__':unittest.main()