from measure37 import *
import unittest
def analyze():
 result={}
 for tag,rows,prefix in [('archive',sample,'run37_'),('generated',generated,'cmd37_')]:
  models=[name for name in ['sra','indic','stream','vaani',prefix+'vosk',prefix+'vaani',prefix+'pipe',prefix+'platform'] if evaluate(rows,name)]
  votes=[];partial=0
  for j,x in enumerate(rows):
   seq={n:words(json.loads((work/n/(x['pcm_sha256']+'.json')).read_text(encoding='utf8'))['text']) for n in models}
   ref=words(x['transcript'])
   counts=collections.Counter(tuple(h) for h in seq.values() if h)
   best=counts.most_common(1)
   unique=best and sum(v==best[0][1] for v in counts.values())==1
   neg={any(t in h for t in ['मत','नहीं','नही']) for h in seq.values() if h}
   if best and unique and best[0][1]>=2 and len(neg)==1:
    vote=best[0][0]
    votes.append(dict(exact=int(vote==tuple(ref)),missing_mat=int('मत' in ref and 'मत' not in vote)))
   else:partial+=1
  result[tag]=dict(models=models,agreed=len(votes),withheld=partial,exact=sum(x['exact'] for x in votes),missing_mat=sum(x['missing_mat'] for x in votes))
 (here/'agreement.json').write_text(json.dumps(result,indent=2))
 return result
class Checks(unittest.TestCase):
 def test_totals(self):
  d=json.loads((here/'outcomes.json').read_text())
  for tag in ['archive','generated']:
   for name,v in d[tag].items():
    self.assertEqual(v['n'],30)
    self.assertEqual(v['words'],556 if tag=='archive' else 107)
    self.assertEqual(round(100*v['edits']/v['words'],2),v['wer'])
 def test_pauses(self):
  self.assertEqual(len(generated),30)
  self.assertEqual(len(set(x['pcm_sha256'] for x in generated+sample)),60)
  for i in [20,25]:
   for j in range(5):
    self.assertAlmostEqual(generated[i+j]['seconds']-generated[i]['seconds'],j*.3)
 def test_controls(self):
  self.assertEqual(sum('मत' in words(x['transcript']) for x in generated),3)
  for vals in json.loads((here/'outcomes.json').read_text())['generated'].values():
   self.assertEqual(len(vals['suffix']),10)
   self.assertEqual(vals['singles']['edits']+vals['pauses']['edits'],vals['edits'])
 def test_agree(self):
  for r in analyze().values():self.assertEqual(r['agreed']+r['withheld'],30)
 def test_reject_incomplete(self):
  self.assertIsNone(evaluate(generated,'missing_folder_37'))
 def test_fixed_audio(self):
  for x in generated:
   with wave.open(str(work/'generated37'/(x['pcm_sha256']+'.wav')),'rb') as w:
    self.assertEqual(w.getframerate(),16000)
    self.assertEqual(hashlib.sha256(w.readframes(w.getnframes())).hexdigest(),x['pcm_sha256'])
if __name__=='__main__':unittest.main()
