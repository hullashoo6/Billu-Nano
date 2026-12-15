from final9 import *
import subprocess as sp, time
adb=str(P(os.environ['LOCALAPPDATA'])/'Android/Sdk/platform-tools/adb.exe')
os.environ['ANDROID_SERIAL']='BL1XBV23FB039700'
def call(*args):return sp.check_output([adb,*args]).decode().strip()
def sh(*args):return call('shell',*args)
def shot(name):
 assert 'app.sahayak/' in sh('dumpsys','window','windows') or 'app.sahayak/' in sh('dumpsys','window')
 P(name+'.png').write_bytes(sp.check_output([adb,'exec-out','screencap','-p']))
def priv(*args):return sh('run-as','app.sahayak',*args)
def execute(log):
 assert sh('getprop','ro.product.model')=='LAVA LXX503'
 assert 'BUILD SUCCESSFUL' in textlog(log)
 root=a/'app/build/outputs/apk'
 for file in ['debug/app-debug.apk','androidTest/debug/app-debug-androidTest.apk']:
  print(call('install','-r',str(root/file)),flush=True)
 assert 'cp048' in sh('dumpsys','package','app.sahayak')
 assert sh('sha256sum',sh('pm','path','app.sahayak').split(':')[1]).split()[0]==sha(root/'debug/app-debug.apk')
 assert 'vaani-q6-0c177e83f592.bin' in priv('ls','no_backup')
 print('apk verified',sha(root/'debug/app-debug.apk'),flush=True)
 out=sh('am','instrument','-w','-e','class','app.sahayak.ui.Companion48Device','app.sahayak.test/androidx.test.runner.AndroidJUnitRunner')
 put(q/'tests14.txt',out)
 print(out[-720:],flush=True)
 for name in ['levels48.txt','voice48.tsv']:
  data=priv('cat','cache/'+name)
  put(q/name,data)
  if name.endswith('tsv'):
   print([(r[0],r[2],r[-1]) for r in csv.reader(data.splitlines(),delimiter='\t')])
  else:print(data)
 print(sh('am','start','-W','-n','app.sahayak/.ui.MainActivity'))
 time.sleep(3);shot('after14')
if __name__=='__main__':execute(sys.argv[1])
