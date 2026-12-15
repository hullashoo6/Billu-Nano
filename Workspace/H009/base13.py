from final9 import *
src=q/'CP06-v03'
def loadj(name):return json.loads(read(src/(name+'.json')))
tests=[ET.parse(p).getroot() for p in (a/'app/build/test-results/testDebugUnitTest').glob('TEST*.xml')]
passed=sum(int(x.get('tests')) for x in tests)
assert passed>=37 and all(x.get('errors')==x.get('failures')==x.get('skipped')=='0' for x in tests)
assert 'BUILD SUCCESSFUL' in textlog('build13.log')
assert 'OK (1 test)' in textlog('test13.log')
assert 'OK (1 test)' in textlog('region13.log')
def accuracy(name):
 rows=loadj(name+'-results')
 assert len(rows)==45
 return sum(r['correct'] for r in rows)
mu=accuracy('muril-base-cased');teacher=accuracy('Qwen2.5-1.5B-Instruct')
assert 'verified boot=35 digest=0c177e83f592' in textlog('lava13after.log')
assert 'OK (1 test)' in textlog('lava13verify.log')
assert 'cp047' in textlog('lava13install.log')
changes=['app/src/main/java/app/sahayak/ui/AssistantViewModel.kt','app/src/main/java/app/sahayak/ui/FamilyRepair.kt','app/src/test/java/app/sahayak/ui/FamilyRepairTest.kt','app/src/androidTest/java/app/sahayak/ui/Names47.kt','app/build.gradle.kts']
for path in changes:
 assert not secret.search((a/path).read_bytes())
 assert read(a/path)==read(public/path)
apk=a/'app/build/outputs/apk/debug/app-debug.apk'
assert sha(apk)=='6215fdce6b81f96f55c154dbd8793a47e73293cf1ecaf66d2dbe30d335e0ef59'
spot=b/'15 Diagnostics/CP06-v03'
spot.mkdir(exist_ok=True,parents=True)
for name,file in [('Billu-CP047.apk',apk),('Billu-CP047-test.apk',a/'app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk')]:
 shutil.copy2(file,spot/name)
 assert sha(spot/name)==sha(file)
put(spot/'SHA256SUMS',''.join(sha(f)+'  '+f.name+'\n' for f in sorted(spot.glob('*.apk'))))
proof='CP047 automatic recovery evidence\n'+textlog('lava13after.log')+'\nFresh install\n'+textlog('lava13install.log')
put(src/'Lava-recovery.txt',proof)
print(passed,mu,teacher)
