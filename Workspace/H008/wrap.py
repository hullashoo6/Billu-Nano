from androidgit import *
import zipfile,csv,tempfile
q=P.cwd()
h=b/'03 Handoffs'
dest=b/'15 Diagnostics/CP04-v0.5'
adb=str(P(os.environ['LOCALAPPDATA'])/'Android/Sdk/platform-tools/adb.exe')
def put(p,s):p.write_text(s,encoding='utf8')
def read(p):return p.read_text(encoding='utf-8-sig')
def append(p,s):
 with p.open('a',encoding='utf8') as f:f.write('\n'+s+'\n')
def state():
 return run(a,adb,'shell','run-as','app.sahayak','cat','cache/v45.txt')
if __name__=='__main__':
 assert 'cp045c' in run(a,adb,'shell','dumpsys','package','app.sahayak')
 report=state()
 assert report.count('selective second=')==4 and 'OK (1 test)' in P('select-result.log').read_text(encoding='utf16')
 put(P('selective.txt'),report)
 apk=a/'app/build/outputs/apk/debug/app-debug.apk'
 shutil.copy2(apk,dest/'CP045c.apk')
 assert sha(apk)==sha(dest/'CP045c.apk')
 note="""CP045c supersedes CP045b. New SHA256 """+sha(apk)+""". CP045b owner reported 20 December Sunday, addition 12 and 100% charging, all correct. Two live Vaani selections logged (6609 and 4678 ms), not enough evidence to assign engines per turn. CP044 user had today's weekday rather than an unambiguous date, missed arithmetic, correct battery. Different dates and parser changes preclude controlled comparison. User found CP045b slow. CP045c now skips the second pass on clear supported questions and unrelated text. Ambiguous question fragments can still trigger a slow pass or be missed. This is a limited QA experiment, not general ASR replacement. Live CP045c timings require retest. The current VaaniProbe measures selective routing. Use commit 74e6e23 for forced comparison. Excludes live V5 gating and final spoken playback."""
 put(P('change.md'),note)
 append(a/'tools/vaani/README.md',note)
 append(a/'docs/HANDOFF.md',note)
 shutil.copy2('selective.txt',a/'tools/vaani/selective.txt')
 git(a,'add','--','app/build.gradle.kts','app/src/main/java/app/sahayak/ui/Guard.kt','app/src/main/java/app/sahayak/ui/AssistantViewModel.kt','app/src/main/java/app/sahayak/speech/VoskHindi.kt','app/src/test/java/app/sahayak/ui/ActivationTest.kt','app/src/androidTest/java/app/sahayak/ui/VaaniProbe.kt','docs/HANDOFF.md','tools/vaani')
 git(a,'commit','-m','CP045c avoid unnecessary second recognition on clear read-only goals and unrelated speech')
 print(git(a,'rev-parse','HEAD'),flush=True)
 publish(a,'Billu-Android','main')
