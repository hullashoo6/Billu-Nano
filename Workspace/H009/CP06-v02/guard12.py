import re,unicodedata
groups={'mother':'माँ मां अम्मा मम्मी mummy maa','father':'पापा पिताजी बाबूजी papa','brother':'भाई भैया bhai','sister':'बहन दीदी didi','daughter':'बेटी','son':'बेटे बेटा'}
rels={unicodedata.normalize('NFC',x):k for k,v in groups.items() for x in v.split()}
def resolve(t):
 s=unicodedata.normalize('NFC',' '.join(re.sub('[,?!।]',' ',t.lower()).split()))
 words=s.split()
 if not words:return 'ask'
 neg={'नहीं','नही','nahi','nahin'}
 if any(x in s for x in ['नहीं लग रहा','नहीं आ रही','नहीं जल रही','nahi lag raha']):return 'help'
 if set(words)&{'मत','mat','रहने','छोड़ो','cancel'} or words[-1] in neg:return 'stop'
 if not set(words)&{'फोन','कॉल','call','मिलाओ','लगाओ','मिलाना'}:return 'ask'
 rr=[(i,rels[w]) for i,w in enumerate(words) if w in rels]
 ix=[i for i,w in enumerate(words) if w in neg]
 if set(words)&{'और','के','की','का','बड़े','छोटे','करके','या','दोनों','and','or'}:return 'ask'
 if ix:
  if len(ix)==1 and len(rr)==2 and rr[0][0]<ix[0]<rr[1][0] and rr[0][1]!=rr[1][1] and rr[1][0]==ix[0]+1:return rr[1][1]
  return 'ask'
 if len(rr)==1 and rr[0][0]==0 and set(words)&{'करो','लगाओ','मिलाओ','laga','karo'}:return rr[0][1]
 return 'ask'
def proposal(t):
 result=resolve(t)
 return dict(result=result,execute=False,requires_confirmation=result in groups)
