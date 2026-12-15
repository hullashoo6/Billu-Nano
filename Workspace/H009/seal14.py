from git14 import *
assert 'VERIFIED Billu-Android' in textlog('git14.log')
for path in changes:assert read(a/path)==read(public/path)
spot=b/'15 Diagnostics/CP048'
spot.mkdir(exist_ok=True,parents=True)
for filename,file in [('Billu-CP048.apk',apk),('Billu-CP048-test.apk',a/'app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk')]:
 shutil.copy2(file,spot/filename)
 assert sha(spot/filename)==sha(file)
put(spot/'SHA256SUMS',''.join(sha(f)+'  '+f.name+'\n' for f in sorted(spot.glob('*.apk'))))
for name in ['voice48.tsv','first-voice48.tsv','second-voice48.tsv','levels48.txt','tests14.txt','test14.py']:
 shutil.copy2(q/name,src/name)
for name in ['before14.png','after14.png','show140.png','show141.png','show142.png','show140b.png','show141b.png','show142b.png']:
 if (q/name).exists():shutil.copy2(q/name,spot/name)
policy=read(src/'COMPANION.md')
uiResult=read(q/'review14.txt')
report=note+"""

"""+uiResult+"""
Owner-requested volume forms passed the text checks. Result order for the Lava device was media, ringtone, voice call, alarm, system and notifications:
"""+lv+"""
APK SHA256 """+sha(apk)+""". APKs and internal visual checks in Desktop Billu/15 Diagnostics/CP048. Keep prior CP047. No uninstall. No new permissions. No sit behavior added. A test rejected a change to the listening angle, which was reverted. Before direct character routing a low-confidence V5 decision could prevent existing animation from running. Spoken failures included a short dance word recognized as a different word, incorrect phone noun and plural agreement. Keep first, intermediate and final synthetic predictions. The four controls check route tags only. No real user fallback-rate improvement measured. Speaker IDs still missing on regional benchmark.

Added 416 review conversations, 1368 user-assistant exchanges separate from H013 by index and content. See dialogue14.json. Regenerate with more14.py from Workspace/H009 using the original CP06-v03 manifest and private 100-row subset. Desktop 17 External resources/CP06-v04-local has the local material. Tensoic/gooftagoo Apache 2.0, underlying content, permissions and privacy still need review. No imported text drives actions. Original authored.jsonl is a diagnostic export, never train on acceptance fixtures. A story and riddle can continue within 45 seconds. Local authored rules are finite. No unrestricted dialogue claim.

Reproduce on the authorized Lava test device from the private Android commit using Android Studio JBR, gradlew --offline --console=plain --max-workers=2 -PlavaCompact=true :app:testDebugUnitTest :app:assembleDebug :app:assembleDebugAndroidTest. Install matching APK and test APK with -r. Instrument app.sahayak.ui.Companion48Device via app.sahayak.test/androidx.test.runner.AndroidJUnitRunner on an idle test device only. It temporarily changes volume, restores levels and uses generated audio. Read app-private cache levels48.txt and voice48.tsv. Never use personal audio or contacts. Preserve the CP05 and CP06 holds and all H013 evidence. Next assess spontaneous Hindi with independent speakers, measure actual generic fallback rate and protect against false loudness changes. No other device or Bluetooth claims.
"""
put(src/'README.md',report)
put(spot/'RESULTS.md',report)
for sub in ['01 Requirements','02 Benchmarks','04 Release rules','16 Audit']:
 f=b/sub/'CP048-Companion.md'
 assert not f.exists() or read(f)==policy
 put(f,policy)
for file in src.iterdir():assert file.is_file() and not secret.search(file.read_bytes()),file
target=b/'17 External resources/CP06-v04'
target.mkdir(parents=True,exist_ok=True)
for file in src.iterdir():
 shutil.copy2(file,target/file.name)
 assert sha(file)==sha(target/file.name)
assert not git(n,'diff','--cached','--name-only')
git(q,'add','-f','--','CP06-v04','git14.py','seal14.py')
git(q,'commit','-m','Record companion requirements, dialogue examples and CP048 Lava tests')
publish(n,'Billu-Nano','master')
base=old
old=h/'H013'
new=h/'H014'
archive=h/'Billu-Transfer-H014.zip'
assert not new.exists() and not archive.exists()
print(run(old,sys.executable,'pack.py'))
state=[]
for repo in [a,n,public,P.home()/'Billu-Character-Engine',P.home()/'Billu-Voice-Assets']:
 branch=git(repo,'branch','--show-current')
 head=git(repo,'rev-parse','HEAD')
 assert head==git(repo,'rev-parse','origin/'+branch)
 state.append(repo.name+' '+branch+' '+head+' tracked changes '+str(len(git(repo,'status','--porcelain','-uno').splitlines()))+' untracked '+str(len(git(repo,'ls-files','--others','--exclude-standard').splitlines())))
summary='# H014 | 15 December 2026 | companion-first requirements | CP06 partial\n'+report+'\n'+'\n'.join(state)
shutil.copytree(old,new)
shutil.copytree(src,new/'06/v04')
put(new/'01/COMPANION.md',policy)
for name in ['RESUME.txt','STANDING-RULES.md']:append(new/name,'Read 01/COMPANION.md at each session. Evaluate Billu as a conversational tomcat with phone abilities. Retest previously completed work against these requirements. Preserve user instructions and report improvement opportunities.')
put(new/'STATUS.txt','\n'.join(state))
for p in [new/'CURRENT.md',new/'Billu-Handoff.md']:put(p,summary+'\n\n'+read(p))
append(new/'SESSION-LOG.md',summary)
rows=list(csv.reader(read(new/'TRACKER.csv').splitlines()))
for r in rows[1:]:
 if r[0].endswith('.1') or r[0].startswith(('01.','02.','03.','04.','05.','06.','09.','18.','24.','29.')):
  r[-1]+=' | H014 01/COMPANION.md applies. Retest social dialogue, character and device outcomes separately. CP048 06/v04. Real speech acceptance open.'
assert len({r[0][:2] for r in rows[1:]})==32
with (new/'TRACKER.csv').open('w',encoding='utf-8-sig',newline='') as fp:csv.writer(fp).writerows(rows)
print(run(new,sys.executable,'pack.py','H014'))
with tempfile.TemporaryDirectory() as tmp:
 zipfile.ZipFile(archive).extractall(tmp)
 verify=run(tmp,sys.executable,'pack.py')
 for name in ['CURRENT.md','TRACKER.csv','06/v04/authored.jsonl','01/COMPANION.md','RESUME.txt','STANDING-RULES.md']:assert sha(P(tmp)/name)==sha(new/name)
receipt='H014 Billu-Transfer-H014.zip '+verify+' SHA256 '+sha(archive)
put(h/'H014-verification.txt',receipt)
put(h/'CURRENT.md',receipt+'\n'+summary+'\n'+read(h/'CURRENT.md'))
append(b/'05 Decisions/LOG.md',summary)
reg=b/'06 Experiments/REGISTER.csv'
prev=reg.read_bytes()
assert prev==(q/'REGISTER-H013.csv').read_bytes()
shutil.copy2(reg,h/'REGISTER-before-H014.csv')
experiments=[('Android JVM',passed,passed),('instrumented',2,2),('volume readbacks plus notification',6,6)]+list(zip(['generated volume','generated tricks','generated small talk','generated controls route only'],second,[6,4,4,4]))
with reg.open('a',encoding='utf8',newline='') as fp:
 for task,x,y in experiments:csv.writer(fp).writerow(['2026-12-15','CP048','H014',task,x,y,'H014/06/v04'])
assert reg.read_bytes().startswith(prev) and read(reg).count('H014/06/v04')==len(experiments)
shutil.copy2(reg,q/'REGISTER-H014.csv')
git(q,'add','-f','--','REGISTER-H014.csv')
s=read(q/'close12.py')
s=s[s.index("start=b/'00 START"):].replace('H012','H014').replace('06/v02','06/v04 and 01/COMPANION.md').replace('close12.py','seal14.py')
exec(s)
