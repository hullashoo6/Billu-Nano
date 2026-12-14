from pathlib import Path
import csv,unicodedata
d=Path("CP06-v02")
items="""कमला|kamla kamala|schwa
विकास|vikas wikas|v-w
वंदना|vandana vandna wandana|schwa and v-w
शिवानी|shivani shivaani|vowel length
रीमा|reema rima|vowel length
रिमा|rima|collision
सीमा|seema sima|vowel length
सिमा|sima|collision
ज़ोया|zoya joya|nukta and ASR
जया|jaya joya|collision
फ़ैज़|faiz faij|nukta
कृष्ण|krishna krishn|final vowel
लक्ष्मी|laxmi lakshmi|consonant cluster
पूजा|pooja puja|vowel length
मुहम्मद|muhammad mohammad|vowel variation
मोहम्मद|mohammed mohammad|collision"""
# Hypotheses to test, no contact authority or measured speaker labels.
index={}
for row in items.splitlines():
 name,variants,kind=row.split('|')
 for v in variants.split():index.setdefault(v,[]).append(name)
def lookup(q):
 hits=index.get(unicodedata.normalize('NFC',q.strip().lower()),[])
 return ('ask' if len(hits)!=1 else 'confirm',hits,False)
assert {k for k in index if lookup(k)[0]=='ask'}=={'rima','sima','joya','mohammad'}
assert lookup('unknown')==('ask',[],False)
assert all(not lookup(v)[2] for v in index)
with (d/'name-hypotheses.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['fictional name','probe','hypothesis','decision'])
 for row in items.splitlines():
  name,variants,kind=row.split('|')
  for v in variants.split():w.writerow([name,v,kind,lookup(v)[0]])
print(len(index),'keys, four collisions')
