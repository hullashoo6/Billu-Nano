from backup import *
import time,statistics
adb=str(P(os.environ['LOCALAPPDATA'])/'Android/Sdk/platform-tools/adb.exe')
def sh(*args):return run(a,adb,'shell',*args)
def device():
 assert sh('getprop','ro.product.model')=='SM-M055F'
 assert 'cp046' in sh('dumpsys','package','app.sahayak')
def private(*args):return sh('run-as','app.sahayak',*args)
def test(case,log):
 device()
 output=sh('am','instrument','-w','-e','class','app.sahayak.ui.'+case,'app.sahayak.test/androidx.test.runner.AndroidJUnitRunner')
 P(log).write_text(output,encoding='utf8')
 print(output[-360:],flush=True)
 assert 'OK (1 test)' in output
def validate():
 device()
 for i in range(90):
  files=private('ls','-l','no_backup')
  if 'vaani-q6-0c177e83f592.bin' in files:break
  if i%6==0:print([s.split()[4] for s in files.splitlines() if '.part' in s],flush=True)
  time.sleep(5)
 digest=private('sha256sum','no_backup/vaani-q6-0c177e83f592.bin').split()[0]
 assert digest=='0c177e83f5924fcf9e94e729038314e1ba80e3e750ada5d379e977d79cd1ba74'
 P('samsung-sha.txt').write_text(digest)
if __name__=='__main__':
 validate()
 test('Speed46','samsung-probe.txt')
 text=private('cat','cache/speed46.txt')
 P('samsung-speed.tsv').write_text(text,encoding='utf8')
 print(text,flush=True)
 assert len(text.splitlines())==17
