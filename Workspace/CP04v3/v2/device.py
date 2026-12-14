from pathlib import Path as P
import sys,subprocess,json,zipfile,hashlib,statistics,collections
k=P(__file__).resolve().parent
def adb(*cmd):
 s=subprocess.check_output([sys.argv[1],'-s',sys.argv[2],*cmd],timeout=240).decode(errors='replace').strip()
 return s
assert adb('shell','getprop','ro.product.manufacturer').upper()=='LAVA'
assert adb('shell','getprop','ro.product.cpu.abi')=='arm64-v8a'
apk=P('app/build/outputs/apk/debug/app-debug.apk')
test=P('app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk')
with zipfile.ZipFile(apk) as z:
 assert {x.split('/')[1] for x in z.namelist() if x.startswith('lib/')}=={'arm64-v8a'}
 b=z.read('assets/billu_v5.bin')
 assert json.loads(b.split(b'\n',1)[0])['params']==19670977
 assert b==P('app/src/main/assets/billu_v5.bin').read_bytes()
 assert 'assets/tts-hi/model.onnx' not in z.namelist() and 'assets/model-hi/am/final.mdl' in z.namelist()
 assert apk.stat().st_size<150000000
assert zipfile.ZipFile(test).read('assets/cases.tsv').decode().splitlines()==(k/'cases.tsv').read_text(encoding='utf8').splitlines()
sha=lambda x:hashlib.sha256(x).hexdigest()
print(apk.stat().st_size,sha(apk.read_bytes()),sha(b))
voice=P('app/src/main/assets/tts-hi/model.onnx')
assert voice.stat().st_size==63145178
old=P(sys.argv[3])/'15 Diagnostics/CP04-v0.2/Billu-Lava-20M-CP042.apk'
assert sha(voice.read_bytes())==sha(zipfile.ZipFile(old).read('assets/tts-hi/model.onnx'))
adb('shell','run-as','app.sahayak','mkdir','-p','files/voice43')
tmp='/data/local/tmp/billu-'+sha(voice.read_bytes())[:16]+'.onnx'
adb('push',voice,tmp)
try:adb('shell','cat '+tmp+' | run-as app.sahayak sh -c "cat > files/voice43/pack.tmp"')
finally:adb('shell','rm',tmp)
vsha=sha(voice.read_bytes())
assert adb('shell','run-as','app.sahayak','sha256sum','files/voice43/pack.tmp').split()[0]==vsha
adb('shell','run-as','app.sahayak','mv','files/voice43/pack.tmp','files/voice43/model.onnx')
print('voice verified',vsha)
for f in [apk,test]:
 msg=adb('install','-r','-t',f);print(msg);assert 'Success' in msg
path=adb('shell','pm','path','app.sahayak').splitlines()[0].split(':',1)[1]
assert adb('shell','sha256sum',path).split()[0]==sha(apk.read_bytes())
print('installed hash verified')
r=adb('shell','am','instrument','-w','-e','class','app.sahayak.ui.Probe','app.sahayak.test/androidx.test.runner.AndroidJUnitRunner')
print(r[-1400:]);assert 'OK (1 test)' in r
rows=adb('exec-out','run-as','app.sahayak','cat','cache/cp43.tsv').splitlines()
assert len(rows)==400
(k/'lava.tsv').write_text('\n'.join(rows),encoding='utf8')
counts=collections.Counter();hit=collections.Counter();times=[]
for row,case in zip(rows,(k/'cases.tsv').read_text(encoding='utf8').splitlines()):
 i,e,a,t,n,g=row.split('\t');assert case.startswith(i+'\t'+e+'\t')
 counts[e]+=1;hit[e]+=int(a.split('/')[0]==e);times.append(int(t))
print('results',sum(hit.values()),len(times),statistics.median(times),sorted(times)[379],{x:(hit[x],counts[x]) for x in counts})

for label,j in [('raw',2),('guard',5)]:
 v=[r.split('\t') for r in rows]
 print(label,collections.Counter(('match' if r[j].split('/')[0]==r[1] else 'held' if r[j]=='HOLD' else 'wrong') for r in v))
 print('wrong call proposals',sum(r[1]!='CALL_CONTACT' and r[j].startswith('CALL_') for r in v))
 print('calendar',collections.Counter(r[j].split('/')[0] for r in v if r[1]=='CALENDAR_DAY'))
print(adb('shell','am','start','-W','-n','app.sahayak/.ui.MainActivity'))
