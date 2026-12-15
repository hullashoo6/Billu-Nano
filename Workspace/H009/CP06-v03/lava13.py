import os,sys,hashlib,subprocess as sp,time,shutil,json
from pathlib import Path as P
adb=str(P(os.environ['LOCALAPPDATA'])/'Android/Sdk/platform-tools/adb.exe')
def sh(*args):return sp.check_output([adb,'shell',*args]).decode().strip()
assert sh('getprop','ro.product.model')=='LAVA LXX503'
assert 'cp047' in sh('dumpsys','package','app.sahayak')
path=sh('pm','path','app.sahayak').split(':')[1].strip()
assert sh('sha256sum',path).split()[0]=='6215fdce6b81f96f55c154dbd8793a47e73293cf1ecaf66d2dbe30d335e0ef59'
print('Lava CP047 APK verified',flush=True)
def private(*args):return sh('run-as','app.sahayak',*args)
for i in range(90):
 files=private('ls','-l','no_backup')
 if 'vaani-q6-0c177e83f592.bin' in files:break
 if i%4==0:print('stage',i,[s.split()[4] for s in files.splitlines() if '.part' in s],flush=True)
 time.sleep(5)
digest=private('sha256sum','no_backup/vaani-q6-0c177e83f592.bin').split()[0]
assert digest=='0c177e83f5924fcf9e94e729038314e1ba80e3e750ada5d379e977d79cd1ba74'
print('model verified',digest,flush=True)
import score13
res=P('CP06-v03/Lava');res.mkdir(exist_ok=True)
score13.d=res
for tag,file in [('clips','phone13.py'),('regional','region13.py')]:
 if (res/(tag+'-metrics.json')).exists():continue
 src=P(file).read_text(encoding='utf-8-sig').replace('SM-M055F','LAVA LXX503').replace("d/'clips.json'","res/'clips.json'").replace("d/'regional.json'","res/'regional.json'").replace("for f in [] if P('phone13.log').exists() else","for f in [] if True else")
 exec(compile(src,file,'exec'),{'res':res})
 if tag=='clips':
  score13.score(tag)
  private('rm','cache/names47.tsv')
 print('finished',tag,flush=True)
