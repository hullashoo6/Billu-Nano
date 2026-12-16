import paired as p,sys,runpy
from paired import *
p.pilot=work/'generated37'
p.sample=json.loads((p.pilot/'manifest.json').read_text())
assert len(set(x['pcm_sha256'] for x in p.sample))==30
for x in p.sample:wav(x)
if sys.argv[1]=='phone':
 s=(here/'phone.py').read_text().replace('run37_', 'cmd37_').replace("here/'phone.json'","here/'commands.json'").replace("['vosk','platform','vaani']","['platform','vosk']")
 s='\n'.join(l for l in s.splitlines() if 'vaani.bin' not in l)
 exec(s)
elif sys.argv[1]=='vaani':
 src=(here/'paired.py').read_text().split("if __name__=='__main__':")[1]
 sample=p.sample
 exec('if True:'+src)
else:
 for f in ['sra_eval.py','sherpa.py']:
  sys.argv=[f,'indic','stream']
  runpy.run_path(str(here/f),run_name='__main__')
