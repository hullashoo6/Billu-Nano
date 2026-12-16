import unittest,json
from score import *
class Test(unittest.TestCase):
 def test_markers(self):
  self.assertEqual(words('मुझे {Coffee} <noise> चाहिए।'),['मुझे','coffee','चाहिए'])
 def test_vowels(self):self.assertNotEqual(words('कल'),words('काल'))
 def test_empty(self):self.assertEqual(metrics(['a','b'],[])['word_edits'],2)
 def test_insertions(self):self.assertEqual(dist(['a'],['a','b','c','d']),3)
 def test_loop(self):
  self.assertTrue(repeated('abcabcabc'))
  self.assertFalse(repeated('abcabcabd'))
 def test_denominators(self):
  r=json.loads((here/'results.json').read_text())
  self.assertEqual(sum(r['lower_word_edits'].values()),1000)
  for bucket,n in [('all',1000),('hinglish_lecture',300),('hindi_noise_tag',300),('hindi_no_noise_tag',400)]:
   pairs=[r['results'][bucket+'/'+model] for model in ('vosk','whisper_initial','whisper_recovered')]
   self.assertEqual({x['clips'] for x in pairs},{n})
   self.assertEqual(len({(x['ref_words'],x['ref_chars']) for x in pairs}),1)
 def test_zero_distance(self):
  self.assertEqual(dist('घर','घर'),0)
if __name__=='__main__':unittest.main()