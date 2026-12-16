import unittest,json
from audit import Links,norm,canon,validate,base,here,rows,text
class Checks(unittest.TestCase):
 def test_transitive(self):
  g=Links()
  for a,b in [('c','d'),('b','a'),('d','b')]:g.join(a,b)
  self.assertEqual({g.root(x) for x in 'abcd'},{'a'})
  self.assertEqual(g.root('e'),'e')
 def test_case(self):
  self.assertEqual(norm('BiLLu,   Suno!'),norm('billu suno'))
  self.assertNotEqual(canon('कल'),canon('काल'))
 def test_false(self):
  x=next(rows(text));x['execute']='false'
  self.assertIn('unsafe_flags',validate(x))
 def test_arguments(self):
  x=next(rows(text));x['task']='routing';x['labels']={'arguments':[]}
  self.assertIn('arguments',validate(x))
 def test_quiet(self):
  x=next(rows(text));x['labels'].update(act='quiet',gesture='quiet',reply='')
  self.assertNotIn('dialogue',validate(x))
  x['labels']['act']='listen'
  self.assertIn('dialogue',validate(x))
 def test_mapping(self):
  folder=base/'cp11-v02';by={};orig={};alt={}
  for x,row in zip(rows(text),rows(folder/'family-map.jsonl'),strict=True):
   self.assertEqual(x['id'],row['id'])
   if row['alternative_group'] is not None:
    self.assertEqual(alt.setdefault(norm(x['inputs']['text']),x['split_group']),row['alternative_group'])
   for table,key in [(by,norm(x['inputs']['text'])),(orig,x['split_group'])]:
    self.assertEqual(table.setdefault(key,row['component']),row['component'])
 def test_blind(self):
  x=list(rows(base/'cp11-v02/blind-text.jsonl'))
  self.assertEqual(len({r['id'] for r in x}),len(x))
  self.assertTrue(all(set(r)=={'id','inputs'} for r in x))
if __name__=='__main__':unittest.main()