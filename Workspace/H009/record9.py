from androidgit import *
import xml.etree.ElementTree as ET,statistics,zipfile,lzma
q=P.cwd()
dest=b/'15 Diagnostics/CP04-v0.6'
f=b/'16 Audit/CP05-v0.3'
d=b/'14 Training data/CP05-H009-review'
h=b/'03 Handoffs'
public=P.home()/'Billu-Public'
def put(p,s):p.write_text(s,encoding='utf8')
def read(p):return p.read_text(encoding='utf-8-sig')
def append(p,s):
 with p.open('a',encoding='utf8') as fp:fp.write('\n'+s+'\n')
def stage():
 for p in [dest,f,d]:p.mkdir(exist_ok=True)
 apk=a/'app/build/outputs/apk/debug/app-debug.apk'
 assert apk.stat().st_size==177957955
 for p,name in [(apk,'Samsung-CP046.apk'),(q/'lava046.apk','Lava-split-CP046.apk')]:
  shutil.copy2(p,dest/name)
  assert sha(p)==sha(dest/name)
 put(dest/'APK-SHA256.txt','\n'.join(sha(p)+'  '+p.name for p in sorted(dest.glob('*.apk'))))
 put(P('lava-speed.tsv'),'index\tround\tfast\tms\tstatus\n'+'\n'.join(str(i//4)+'\t'+str((i//2)%2)+'\t'+str(isfast).lower()+'\t'+str(ms)+'\tCOMPLETED_AND_VERIFIED' for i,(isfast,ms) in enumerate([(False,6541),(True,4948),(True,4367),(False,6030),(True,2136),(False,3291),(False,3274),(True,2231),(False,5764),(True,4235),(True,4407),(False,5790),(True,2612),(False,3906),(False,4086),(True,2678)])))
 metrics={}
 for device in ('lava','samsung'):
  values=[x.split('\t') for x in read(P(device+'-speed.tsv')).splitlines()[1:]]
  assert len(values)==16
  m={}
  for mode in ('false','true'):
   rows=[x for x in values if x[2]==mode]
   assert len(rows)==8
   m[mode]=dict(median_ms=statistics.median(int(x[3]) for x in rows),verified=sum('COMPLETED_AND_VERIFIED' in x[4] for x in rows),attempts=8)
  m['pct']=round(100*(1-m['true']['median_ms']/m['false']['median_ms']),1)
  metrics[device]=m
 print(metrics,flush=True)
 tests=[ET.parse(p).getroot() for p in (a/'app/build/test-results/testDebugUnitTest').glob('TEST*.xml')]
 assert sum(int(x.get('tests')) for x in tests)==35 and all(x.get('errors')==x.get('failures')=='0' for x in tests)
 put(P('metrics9.json'),json.dumps(metrics,indent=2))
 for name in 'data9.py qa9.py everyday.txt additions.jsonl audit9.json verification.json'.split():shutil.copy2(name,f/name)
 for name in 'review-candidate.jsonl quarantine.jsonl additions.jsonl audit9.json'.split():shutil.copy2(name,d/name)
 assert sha(d/'review-candidate.jsonl')==json.loads(read(q/'audit9.json'))['sha256']
 for name in 'lava-speed.tsv samsung-speed.tsv metrics9.json fast.py bridge.cpp CMakeLists.txt samsung-sha.txt'.split():shutil.copy2(name,dest/name)
 for name in ['fast.py','bridge.cpp','CMakeLists.txt','metrics9.json']:
  fast=a/'tools/vaani/fast';fast.mkdir(exist_ok=True)
  shutil.copy2(name,fast/name)
 put(dest/'README.md',"""CP046 Android, 14 December 2026. Use the self-contained Samsung build for fresh arm64 QA. Lava split requires its retained voice43 pack. Source and tests in Billu-Android. Android Studio JBR, gradlew.bat --offline --console=plain -PlavaCompact=true :app:assembleDebug :app:testDebugUnitTest :app:assembleDebugAndroidTest. Only add -PvoicePack=true for the historical split QA build. Fast decoder build uses the same pinned upstream and toolchain as CP045. Run fast.py from Workspace/H009 with backup.py, copy libbilluvaanifast.so into app/src/main/jniLibs/arm64-v8a. ARMv8.2 dot product and half precision, 64 frames of extra audio context versus 128 previously. Existing library is retained. Speed46 compares both on the same synthesized PCM in alternating order twice per question, including cold initialization. No microphone, V5, final playback or real-world latency claim. Results transcribed for Lava, direct file for Samsung. Changing two variables prevents attributing the improvement to just one. Vaani remains limited to selected read-only questions. Samsung held both 14 December trials as CURRENT_DAY. No deadline or broad release acceptance.
Run adb shell am instrument -w -e class app.sahayak.ui.Speed46 app.sahayak.test/androidx.test.runner.AndroidJUnitRunner on a consenting test device with installed matching packages. Read cache/speed46.txt via run-as. Network46 did not finish before testing switched to USB verified bytes. No network success claim. Recovery46 and OfflineRecovery46 are one-shot fixtures, require explicit reboot approval and isolated app data. Never use the reboot scripts indiscriminately. Reinspect the phone and obtain confirmation first.""")
 put(f/'README.md',"""CP05 qualitative estimate 8/10, not a formal score. Eight evidenced work areas: historical source inventory, projection reconstruction, Instinct and probe inventory, field index count, leakage and label checks, class and vocabulary distribution, everyday gap review, and baseline preservation with reproducible audit. Two outstanding gates: independent Hindi and provenance review, then approved clean foundation and regression freeze. Earlier experiment IDs E01/E02 remain provisional. No fresh training, no release. Never infer CP05 acceptance from a faster decoder.
Keep original v1.2. Separate proposal only. All 479 bystander rows lacking context parked for review, not all proven wrong. Retain SIT unavailable for a direct request. Mark the report of a command as NO_ACTION. Do not teach bystander status without evidence. Review coverage lost by quarantining the group. Added 216 authored Hindi and Roman examples across 21 labels including family calls, arithmetic and refusal contrasts. No row grants execution authority. The H008 limited synonym/context rule now has zero mixed signatures, previously one. This cannot establish all semantic conflicts resolved. Original 17 diagnostics, CP02 inputs and V5 benchmark excluded by normalized string matching. Check data lineage and held-out speaker leakage independently.
From Billu-Nano/Workspace/H009 run python -B data9.py then python -B qa9.py with original desktop assets. Files verification.json and audit9.json document results and digest. Review candidate is in Desktop Billu/14 Training data/CP05-H009-review. Do not append it to the original.""")
 append(a/'docs/HANDOFF.md','## H009 | 14 December 2026\n'+read(dest/'README.md')+'\nSee Desktop Billu/03 Handoffs/H009 for final results and all prior rules.')
 git(a,'add','--','app/build.gradle.kts','app/src/main/java/app/sahayak/ui/Vaani.kt','app/src/main/java/app/sahayak/ui/VaaniFast.kt','app/src/main/java/app/sahayak/ui/VaaniJob.kt','app/src/main/jniLibs/arm64-v8a/libbilluvaanifast.so','app/src/androidTest/java/app/sahayak/ui','tools/vaani/fast','docs/HANDOFF.md')
 git(a,'commit','-m','CP046 add accelerated Vaani decoder, paired speed probe and recovery fixtures')
 publish(a,'Billu-Android','main')
if __name__=='__main__':stage()
