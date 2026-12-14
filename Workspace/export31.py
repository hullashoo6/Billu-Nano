from pathlib import Path
import sys,zipfile,base64
p=Path(sys.argv[1])/'speech'
with zipfile.ZipFile('transfer31.zip','w',8) as z:
 for name in ['audit.json','scores.csv','inventory.jsonl','regional.jsonl','asr_pairs.jsonl']:z.write(p/name,'speech/'+name)
s=base64.b64encode(Path('transfer31.zip').read_bytes()).decode()
for i in range(0,len(s),18000):Path('bridge31_'+str(i//18000)+'.txt').write_text(s[i:i+18000])
print(len(s))
