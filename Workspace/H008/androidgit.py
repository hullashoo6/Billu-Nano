from backup import *
import shutil,datetime
b=P.home()/'OneDrive/Desktop/Billu'
def sha(f):
 with f.open('rb') as s:return hashlib.file_digest(s,'sha256').hexdigest()
def publish(repo,name,branch):
 assert git(repo,'remote','get-url','origin')=='https://github.com/hullashoo6/'+name+'.git'
 assert run(repo,'gh','api','repos/hullashoo6/'+name,'--jq','.private')=='true'
 def remote(*args):return git(repo,'-c','credential.helper=','-c','credential.helper=!gh auth git-credential',*args)
 remote('push','origin',branch)
 assert remote('ls-remote','origin','refs/heads/'+branch).split()[0]==git(repo,'rev-parse','HEAD')
 print('VERIFIED',name,git(repo,'rev-parse','HEAD'),flush=True)
if __name__=='__main__':
 report=run(a,str(P(os.environ['LOCALAPPDATA'])/'Android/Sdk/platform-tools/adb.exe'),'shell','run-as','app.sahayak','cat','cache/v45.txt')
 assert report.count('Vaani ')==4 and report.count('Vosk ')==4
 P('paired.txt').write_text(report,encoding='utf8')
 assert 'BUILD SUCCESSFUL' in P('build.log').read_text(encoding='utf16')
 assert 'OK (1 test)' in P('pair-result.log').read_text(encoding='utf16')
 apk=a/'app/build/outputs/apk/debug/app-debug.apk'
 dest=b/'15 Diagnostics/CP04-v0.5'
 dest.mkdir(exist_ok=True)
 shutil.copy2(apk,dest/'CP045b.apk')
 assert sha(apk)==sha(dest/'CP045b.apk')
 native=a/'tools/vaani'
 native.mkdir(exist_ok=True)
 for x in ['CMakeLists.txt','bridge.cpp','native.py','restart.py','paired.txt']:
  shutil.copy2(x,native/x)
 (native/'README.md').write_text("""CP045b Lava QA, 14 Dec 2026. Debug arm64 only. Android SHA256 """+sha(apk)+"""
Vosk captures the live command, still provides endpoint detection and fallback. On the built-in recognizer path nonempty free text allows local Vaani decoding of the same PCM. Only fresh battery, weekday and bounded addition questions may substitute a hypothesis. System recognition paths may bypass both. No evidence for general replacement. High latency and persistent native model memory remain issues.
Build from Android Studio JBR with gradlew.bat --offline --console=plain -PlavaCompact=true -PvoicePack=true :app:assembleDebug :app:assembleDebugAndroidTest :app:testDebugUnitTest. Split APK needs existing voice43 pack. Never clear data. Use CP044 saved APK to roll back on the same QA installation if needed.
Native rebuild: clone ggml-org/whisper.cpp at 4979e04f5dcaccb36057e059bbaed8a2f5288315 into Billu-Nano/Workspace/whisper-android, install Android SDK ndk;27.2.12479018 and cmake;3.22.1. Copy native.py and backup.py (from Billu-Nano/Workspace/H008) to Workspace/H008, run python -B native.py. Copy native/libbilluvaani.so to app/src/main/jniLibs/arm64-v8a. MIT license in assets. Offline inference, no upload. Run python -B restart.py there with JBR on PATH or set ProgramFiles. Requires local CP04v3/vaani.bin plus a real HTTPS tail fetch. Do not run deployment helpers blindly.
Run adb shell am instrument -w -e class app.sahayak.ui.VaaniProbe app.sahayak.test/androidx.test.runner.AndroidJUnitRunner after installing matching APKs on authorized QA device. Read adb shell run-as app.sahayak cat cache/v45.txt. Test synthesizes four fixed questions. Same 16 kHz PCM to both, raw Vosk final vs Vaani with eligibility filtering. Engine and allowlisted read-only Android executor only. Excludes wake, real mic, V5 and live fallback. No claims of field acceptance. 3/4 vs 2/4. Latencies include model setup unevenly. Missing native file forces fallback and persisted failure marker blocks another try. Real OS process crash, reboot, corruption and binary upgrade rollback not proven.
""",encoding='utf8')
 with (a/'docs/HANDOFF.md').open('a',encoding='utf8') as f:f.write('\n## H008 | CP045b | 14 December 2026\n'+(native/'README.md').read_text(encoding='utf8')+'\nSee Desktop Billu H008 for tracker and current status. Carry forward all permanent instructions.\n')
 paths=['app/build.gradle.kts','app/src/main/java/app/sahayak/speech/SpeechInput.kt','app/src/main/java/app/sahayak/speech/VoskHindi.kt','app/src/main/java/app/sahayak/ui/AssistantViewModel.kt','app/src/main/java/app/sahayak/ui/Guard.kt','app/src/main/java/app/sahayak/ui/Vaani.kt','app/src/main/assets/WHISPER_LICENSE.txt','app/src/main/jniLibs/arm64-v8a/libbilluvaani.so','app/src/androidTest/java/app/sahayak/ui/VaaniProbe.kt','app/src/test/java/app/sahayak/ui/ActivationTest.kt','docs/HANDOFF.md','tools/vaani']
 git(a,'add','--',*paths)
 git(a,'commit','-m','CP045b run offline Vaani for limited questions, recover on load failure and test both engines on Lava')
 print(git(a,'rev-parse','HEAD'),flush=True)
 publish(a,'Billu-Android','main')
