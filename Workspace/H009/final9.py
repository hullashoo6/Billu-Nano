from record9 import *
import tempfile,csv
old=h/'H008';new=h/'H009'
archive=h/'Billu-Transfer-H009.zip'
def textlog(name):
 s=P(name).read_bytes()
 return s.decode('utf16' if s.startswith(b'\xff\xfe') else 'utf-8-sig')
def devlog():
 assert 'BUILD SUCCESSFUL' in textlog('fix-build.log')
 assert 'OK (1 test)' in textlog('samsung-verify.log')
 assert 'healthy trial accepted' in textlog('samsung-after.log')
 assert sha(d/'review-candidate.jsonl')==json.loads(read(q/'audit9.json'))['sha256']
 tests=[ET.parse(p).getroot() for p in (a/'app/build/test-results/testDebugUnitTest').glob('TEST*.xml')]
 assert sum(int(x.get('tests')) for x in tests)==35 and all(x.get('errors')==x.get('failures')=='0' for x in tests)
 apk=a/'app/build/outputs/apk/debug/app-debug.apk'
 shutil.copy2(apk,dest/'Samsung-CP046b.apk')
 assert sha(apk)==sha(dest/'Samsung-CP046b.apk')
 put(dest/'APK-SHA256.txt','\n'.join(sha(p)+'  '+p.name for p in sorted(dest.glob('*.apk'))))
 second=P('second-verify.log').exists() and 'OK (1 test)' in textlog('second-verify.log')
 status='Freshly installed CP046 then updated in place to CP046b on Samsung SM-M055F. USB staging SHA256 matched. Automatic Samsung delivery failed before transfer. Network probe interrupted by QA, root cause unresolved. Verification interruption test on boot 26 to 27 exposed missing job. CP046b schedules unfinished checks at boot, package replacement and launch. Recovered existing full partial file offline after update and launch. Checked corrupt digest, injected incompatible load and stale marker with fallback to prior file, rejected repeats and verified SHA of both copies. QA fixture, not full crash or production model promotion. '
 status+=('Second Samsung reboot passed with scheduling deliberately removed, verification completed before opening UI. ' if second else 'No confirmed autonomous post-fix reboot pass. ')
 status+='Lava was rebooted after real network interruption at 204789753 bytes, boot 34. Disconnected before verification. Reconnect and inspect no_backup/recovery46/result before running Recovery46#verify. Distinguish full file finalization from resuming a partial HTTP transfer. No unqualified recovery claim.'
 put(dest/'RECOVERY.md',status+'\n'+textlog('samsung-after.log'))
 return status

if __name__=='__main__':
 status=devlog()
 put(q/'results.md',read(dest/'README.md')+'\n'+status+'\n'+read(f/'README.md'))
 append(a/'docs/HANDOFF.md','## H009 CP046b\n'+status+'\nKeep all owner closeout rules. Public source only at https://github.com/hullashoo6/Billu. H009 archive is private.')
 git(a,'add','--','app/build.gradle.kts','app/src/main/java/app/sahayak/ui/VaaniJob.kt','app/src/main/java/app/sahayak/platform/Scheduling.kt','app/src/androidTest/java/app/sahayak/ui/OfflineRecovery46.kt','docs/HANDOFF.md')
 git(a,'commit','-m','CP046b restore staged verification at boot, package change or launch')
 publish(a,'Billu-Android','main')
 for item in ['app/build.gradle.kts','app/src/main/java/app/sahayak/ui/VaaniJob.kt','app/src/main/java/app/sahayak/platform/Scheduling.kt','app/src/androidTest/java/app/sahayak/ui/OfflineRecovery46.kt']:
  assert not secret.search((a/item).read_bytes())
  shutil.copy2(a/item,public/item)
  git(public,'add','--',item)
 append(public/'STATUS.md',"""## CP046b · 14 December 2026

A scheduled verification job disappeared on a Samsung reboot. Billu now checks staged files on boot, package replacement and launch. The update and launch recovered the existing fully downloaded test file. Partial download recovery over a real network after reboot requires separate verification. OfflineRecovery46 is a disposable fixture requiring device-owner authorization for any reboot.

On four generated Hindi questions repeated twice in alternating order, the accelerated ARM64 decoder reduced median recognition time from 6.259 to 4.790 seconds on Samsung and 4.925 to 3.457 seconds on Lava. Both modes completed 6 of 8 attempts on Samsung and 8 of 8 on Lava. The first date on Samsung was held. These measurements are for the decoder comparison, not end-to-end human acceptance. Test further with independent speakers. No production release.""")
 git(public,'add','--','STATUS.md')
 git(public,'commit','-m','Recover incomplete verification and document synthetic device measurements')
 assert git(public,'remote','get-url','origin')=='https://github.com/hullashoo6/Billu.git'
 git(public,'-c','credential.helper=','-c','credential.helper=!gh auth git-credential','push','origin','main')
 assert git(public,'-c','credential.helper=','ls-remote','origin','refs/heads/main').split()[0]==git(public,'rev-parse','HEAD')
 print('public verified',git(public,'rev-parse','HEAD'),flush=True)
 files='results.md everyday.txt additions.jsonl quarantine.jsonl data9.py qa9.py audit9.json verification.json metrics9.json lava-speed.tsv samsung-speed.tsv CMakeLists.txt bridge.cpp fast.py backup.py record9.py androidgit.py samtest.py final9.py'.split()
 git(q,'add','-f','--',*files)
 git(q,'commit','-m','Record H009 Hindi review delta, verified audit and Samsung/Lava comparison')
 publish(n,'Billu-Nano','master')
