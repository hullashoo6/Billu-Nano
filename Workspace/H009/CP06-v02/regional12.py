from guard12 import proposal,rels
import csv,json,unicodedata,re,shutil,collections
from pathlib import Path
aliases={**rels,'भइया':'brother','बिटिया':'daughter','बेटवा':'son','बापू':'father','बहण':'sister','behen':'sister','beti':'daughter','bete':'son'}
def route(s):
 t=' '.join(unicodedata.normalize('NFC',s.lower()).split())
 def hold(x):return dict(result=x,execute=False,requires_confirmation=x in aliases.values())
 if t.startswith(('अगर ','जब ','if ')) or any(w in t.split() for w in ['बोला','कहा','बोली','या','और','or','and']):return hold('ask')
 if any(w in t for w in ['नहीं लग रही','नहीं हो रही','नहीं लगता','नहीं उठा रहे']):return hold('help')
 if re.search(r'(?:फोन|call|कॉल) (?:ना|न|मत) (?:लगाईं|करना|करियो|लगाना|लगाइयो)$',t):return hold('stop')
 for pat in [r'(\S+) (?:को नहीं|के ना|नै नहीं|ko nahi) (\S+) (?:को|के|नै|ko) (?:फोन |call )?(?:लगाईं|लगाना|मिला दे|milana|मिलाओ|करो|karo)',r'(?:मन्ने )?(\S+) (?:से|se) (?:बात|बतिया|baat) (?:करवा दे|करवा दीं|kara doge)',r'(\S+) को (?:ज़रा )?call लगा देना']:
  m=re.fullmatch(pat,t)
  if m:
   rr=[aliases.get(x) for x in m.groups()]
   if None in rr or len(set(rr))!=len(rr):return hold('ask')
   return hold(rr[-1])
 if set(t.split())&{'न','ना','na'}:return hold('ask')
 return proposal(t)
if __name__=='__main__':
 p=Path('CP06-v02');shutil.copy2('regional12.py',p/'regional12.py')
 def read(n):return list(csv.DictReader((p/n).open(encoding='utf-8-sig')))
 for rows in [[r for r in read('results.csv') if r['set']=='edge'],read('transfer.csv')]:
  hits=collections.Counter()
  for r in rows:
   g=route(r['text']);assert not g['execute']
   hits['correct' if g['result']==r['expected'] else 'ask' if g['result']=='ask' else 'wrong']+=1
  print(hits)
