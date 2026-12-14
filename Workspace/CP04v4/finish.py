from prep import *
d=new/'04/v04';f=new/'05'
adb=str(P.home()/'AppData/Local/Android/Sdk/platform-tools/adb.exe')
digest=sha(w.parent/'CP04v3/vaani.bin')
assert digest.startswith('0c177e83f592')
assert run(w,adb,'shell','run-as','app.sahayak','sha256sum','no_backup/vaani-q6-0c177e83f592.bin').split()[0]==digest
case=b/'15 Diagnostics/CP04-v0.4'
apk=case/'CP044.apk'
assert run(w,adb,'shell','dumpsys','package','app.sahayak').find('versionName=0.1.0-v1-nano5-20m-cp044')>=0
assert '4/4' in run(d,sys.executable,'-B','review44.py')
title='# H007 | 14 December 2026 | CP04 partial, CP05 audit underway'
result=f"""Lava LXX503 updated in place with owner approval. CP044 cold launch 2037 ms. Split QA APK {apk.stat().st_size} bytes SHA256 {sha(apk)}. Existing 63145178 byte ONNX voice retained. Automatic JobScheduler download observed growing in private storage. Vaani Hindi small Q6 206820806 bytes verified by independent adb SHA256 {digest}. No manual staging on phone for Vaani. Network type not measured. Vosk remains active. No GGML inference, performance comparison on Android, automatic activation or rollback yet. No training or model release. H006 mobile-first delivery rules still apply.

CP043c owner report 0/1 weekday probe. Maps opened unexpectedly for 14 Dec 2026 (Monday). Exact ASR, wake and history unknown. CP044 now checks travel cues and date conflicts and adds limited normalization. May reject genuine dated travel and some indirect/pending requests. No claim of a live fix. Sample cancellation now wipes the shared PCM buffer and cancelled export discards the sample. 30/30 app JVM tests passed including 7 transfer and 6 CP44 tests. Four synthetic replay cases passed. Human consent decline, interruption, screen-off, history off/restart, true end-state and spoken retest still open."""
audit="""CP05 first audit. Candidate v1.2 only, 116430 rows, 109342 distinct normalized strings, 7088 repeat occurrences. 388 strings across 979 rows have multiple (label, mode, execute) plans. Zero conflicting groups with identical full context, but every text/context pair was unique. No contradiction clearance. Review context-review.csv by candidate ID before filtering. No normalized exact or digit-masked overlap with the 50000 exposed CP02 inputs. This does not test semantic or family leakage. V5 107497 rows, 20000 bench rows, six V5/V6 weight hashes. 102726 distinct V5 strings also in candidate. No private trials accessed.

Next continue original CP05. Reconcile V1–V4, Instinct and 132317 projection provenance with V5 revision. Audit template/semantic overlap, slots, consent and missing scenarios, index 66 private attempts separately without copying them. Keep CP02/03 acceptance open. Separately benchmark Android whisper.cpp compatibility, memory, latency, battery, names and goals before any activation. Retest CP044 date, navigation and privacy with consent."""
write(d/'README.md',title+'\n'+result+"""
Reproduce on Windows Android Studio JBR with the prior H006 working tree. Apply delta.patch then delivery.patch only to that base. Current live checkout already includes both. VaaniTransfer.java here includes a desktop-only main, Android source is in delivery.patch. Run gradlew.bat --offline --console=plain -PlavaCompact=true -PvoicePack=true :app:testDebugUnitTest :app:assembleDebug. Only update an approved existing QA install with matching signature and voice pack via adb install -r app/build/outputs/apk/debug/app-debug.apk. Launch app.sahayak/.ui.MainActivity. Check adb shell run-as app.sahayak sha256sum no_backup/vaani-q6-0c177e83f592.bin. CP043c retained in CP04-v0.3 for manual fallback. Never clear data or distribute the split QA APK by itself.
Desktop test used java VaaniTransfer.java EMPTY_TEST_DIR REFERENCE_BIN with local CP04v3/vaani.bin. Resumed at 1048576 and verified. Job 45026 uses any network, pinned HTTPS revision and digest, partial file, storage check, retry backoff and atomic file move. Test reboot, mobile-only, offline first run, low storage, corruption and Android scheduling separately. Transient errors can retry indefinitely. Repeated launches can rehash the file. No voice or contacts sent by downloader.
Run python -B review44.py for fixtures or append consented local TSV and references JSON per v02. Rejects premature observed-match results and flags writes when history disabled. Not a full trace validator. Keep actual traces private.
""")
write(f/'README.md',title+'\n'+audit+"""
Run python -B screen5.py "PATH_TO_DESKTOP_BILLU" in a local working copy with Billu-Nano under the Windows profile and Python 3.11+. Imports audit.py to regenerate both reports. NFKC, casefold, punctuation to spaces, whitespace collapse. Numeric screen replaces digit runs. Age screen buckets at 12 and 30 seconds. Matching inputs alone do not prove identical goals. The initial XZ reader assumed single JSON, corrected for line-delimited bench data. Files are unchanged at source.
""")
for p in [*d.iterdir(),*f.iterdir()]:
 if p.name=='README.md':continue
 assert p.suffix in ('.py','.patch','.kt','.java','.json','.csv')
shutil.copytree(d,case,dirs_exist_ok=True)
shutil.copytree(f,b/'16 Audit/CP05-v0.1')
files=[p.name for p in w.iterdir() if p.suffix in ('.kt','.java','.py','.csv','.patch','.json')]
git(w,'add','--',*files)
print(git(w,'commit','--only','-m','CP044 delivery QA and CP05 first inventory and context audit','--',*files))
commit=git(w,'rev-parse','--short','HEAD')
summary=title+'\n'+result+'\n\n'+audit+'\n\nAndroid main 361950e plus existing working changes including app/build.gradle.kts version suffix. Billu-Nano master '+commit+'. See 04/v04, 05 and STATUS.txt. Keep all rules and update all affected files and verify a new transfer before every checkpoint or session end. H006 and previous versions retained. No APK, private audio, weights or full Android repo in transfer.\n'
append(a/'docs/HANDOFF.md',summary)
write(new/'STATUS.txt','Android\n'+git(a,'status','-sb')+'\nBillu-Nano\n'+git(w,'status','-sb'))
for p in [new/'CURRENT.md',new/'Billu-Handoff.md',h/'CURRENT.md']:
 write(p,summary+'\nEarlier record follows\n'+read(p))
append(new/'SESSION-LOG.md',summary)
append(b/'05 Decisions/LOG.md',summary)
with (b/'06 Experiments/REGISTER.csv').open('a',newline='',encoding='utf8') as fp:
 if not (b/'06 Experiments/REGISTER.csv').read_bytes().endswith(b'\n'):fp.write('\n')
 for test,x,n in [('CP043c weekday owner',0,1),('CP044 app JVM',30,30),('Vaani staged digest Lava',1,1),('CP044 synthetic replay',4,4),('CP05 repeat occurrences',7088,116430)]:
  csv.writer(fp).writerow(['2026-12-14','V5','H007',test,x,n,'H007/05' if 'CP05' in test else 'H007/04/v04'])
tracker=new/'TRACKER.csv'
rows=list(csv.reader(read(tracker).splitlines()))
for row in rows[1:]:
 if row[0].startswith(('04.','05.')) or row[0]=='01.H006':
  row[-1]+=' | H007 '+('05 audit.json and screen.json. Context review and provenance open.' if row[0].startswith('05.') else '04/v04 CP044 staged Vaani on Lava. Inference, live date and privacy verification pending.')
with tracker.open('w',newline='',encoding='utf-8-sig') as fp:csv.writer(fp).writerows(rows)
start=b/'00 START HERE.txt'
shutil.copy2(start,h/'START-before-H007.txt')
write(start,'H007 | 14 December 2026 | CP05 audit active, CP04 partial. Read 03 Handoffs/H007/CURRENT.md, Billu-Handoff.md, TRACKER.csv, STANDING-RULES.md, 01/Automatic-model-delivery.md and 00 GPT PROMPT.txt. Vaani staged only. See 16 Audit/CP05-v0.1 and 15 Diagnostics/CP04-v0.4. Previous index follows.\n'+read(start))
for p in [start,h/'CURRENT.md',new/'CURRENT.md',tracker,new/'Billu-Handoff.md',new/'SESSION-LOG.md',a/'docs/HANDOFF.md',b/'05 Decisions/LOG.md',b/'06 Experiments/REGISTER.csv']:
 assert 'H007' in read(p),p
assert (new/'STANDING-RULES.md').read_bytes()==(old/'STANDING-RULES.md').read_bytes()
assert (new/'RESUME.txt').read_bytes()==(old/'RESUME.txt').read_bytes()
print(run(new,sys.executable,'pack.py','H007'))
z=h/'Billu-Transfer-H007.zip'
with tempfile.TemporaryDirectory() as t:
 zipfile.ZipFile(z).extractall(t)
 print(run(t,sys.executable,'pack.py'))
 for name in ['04/v04/delivery.patch','05/screen.json','STATUS.txt','01/Automatic-model-delivery.md','TRACKER.csv','RESUME.txt']:
  assert sha(P(t)/name)==sha(new/name)
receipt='Verified Billu-Transfer-H007.zip SHA256 '+sha(z)+' | clean extraction and hashes passed | Android 361950e | workspace '+commit
write(h/'H007-verification.txt',receipt)
write(start,receipt+'\n'+read(start))
print(read(start).splitlines()[0])
