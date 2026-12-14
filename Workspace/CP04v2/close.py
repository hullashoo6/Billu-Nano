from pathlib import Path as P
import subprocess,sys,hashlib,shutil,zipfile,tempfile
import csv,statistics
d=P(sys.argv[1]);a=P.cwd();k=P(__file__).parent.resolve();root=d/'03 Handoffs';h=root/'H004';dev=d/'15 Diagnostics'/'CP04-v0.2';w=k.parent
dev.mkdir(parents=True,exist_ok=True)
def copy(p,q):
 q.parent.mkdir(exist_ok=True,parents=True)
 if not q.exists():shutil.copy(p,q)
 assert sha(p)==sha(q),q
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(cwd,*cmd):
 z=subprocess.run(cmd,cwd=cwd,capture_output=True)
 if z.returncode:print(z.stderr.decode(errors='replace')[-900:]);raise ValueError(cmd)
 return z.stdout.decode(errors='replace').strip()
def add(p,t):
 if t.encode() not in p.read_bytes():
  with p.open('ab') as f:f.write(('\r\n'+t+'\r\n').encode())
 assert t.encode() in p.read_bytes()
def log(n):
 b=(k/n).read_bytes()
 return b.decode('utf16' if b.startswith(b'\xff\xfe') else 'utf8',errors='replace')
assert 'OK (1 test)' in log('probe.log') and 'Status: ok' in log('probe.log')
assert 'installed hash verified' in log('device.log')
apk=a/'app/build/outputs/apk/debug/app-debug.apk'
assert sha(apk) in log('device.log')
rows=list(csv.reader(open(k/'paired.csv')))[1:]
assert len(rows)==len(set(r[0] for r in rows))==12
words,v,q=[sum(int(r[j]) for r in rows) for j in range(1,4)]
print(words,v,q)
report=f"""# H004 | 14 December 2026 | CP04 partial
Lava LXX503 ARM64 updated in place to 0.1.0-v1-nano5-20m-cp042. APK verified by device hash. Cold launch 1873 ms. V5 unchanged 19,670,977 parameters. Debug installer 170,280,326 bytes vs 317,785,906. ARM64 filter and compressed native libraries. Retains offline recogniser and voice. 150 MB target open. Installer size excludes installed data and extracted libraries.
SHA256 {sha(apk)}

First real-device model run 325/400 raw intent matches across 11 mapped goals. Median 60.13 ms, p95 63.32 ms. No speech, argument, safety or execution credit. See lava.tsv and cases.tsv. Debug app JVM suite 17 tests. Nine diagnostic fixture checks. Additional isolated device probe passed with 200 note and history cycles, reopening, retention and clear. This does not verify voice-to-history wiring. No personal audio collected. Separate opt-in debug recording allows a six-second repetition for manual local export. Never infer consent from diagnostics.

Matched desktop replay on 12 CP03 Hindi clips, {words} reference words. Vosk small hi 0.22 {v} edits ({100*v/words:.2f}%). Whisper tiny Q5_1 {q} edits ({100*q/words:.2f}%). Same PCM hashes. Script mismatch matters, including Roman output on one inspected Whisper clip. Keep Vosk for now. No mobile recognition or task success estimate. Do not train on evaluation cases.

Next run supervised consent and interruption tests, home wake to saved history off/on and redacted export on an isolated profile. Pair observed outcomes and separately consented WAVs with intent references. Test contact, alarm, uninstall and app-open confusions with synthetic targets and no external effects. Benchmark a stronger Hindi recogniser and test a smaller voice model for intelligibility before changing distribution. Prior CP02 human validation and CP03 acceptance remain open. See 04/v02/README.md. Desktop APK and evidence in 15 Diagnostics/CP04-v0.2. Transfer archive excludes APK, engines, raw audio and full Android checkout.
"""
(k/'RESULTS.md').write_text(report,encoding='utf8')
files='README.md RESULTS.md cases.tsv lava.tsv paired.csv evidence.py test42.py replay.py compare.py verify.ps1 device.py Probe.kt SamplePanel.kt delta.patch close.py'.split()
for n in files+['device.log','probe.log','build.log','testbuild.log','apply.py']:copy(k/n,dev/n)
copy(apk,dev/'Billu-Lava-20M-CP042.apk')
copy(a/'app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk',dev/'Billu-Probe.apk')
rel=['CP04v2/'+n for n in files+['apply.py']]
run(w,'git','add','--',*rel)
if run(w,'git','diff','--cached','--name-only','--',*rel):run(w,'git','commit','--only','-m','CP04 Lava compact build patch, consent sample, offline paired ASR and isolated probes','--',*rel)
rev=run(w,'git','log','-1','--format=%h','--',*rel)
print('Git',rev)
if not h.exists():shutil.copytree(root/'H003',h)
for n in files:copy(dev/n,h/'04/v02'/n)
note=report+'\nWorkspace master scoped snapshot '+rev+'. Android main '+run(a,'git','rev-parse','--short','HEAD')+' working changes retained.\n'+run(a,'git','status','--short')+'\n'
(h/'CURRENT.md').write_text(note,encoding='utf8')
add(h/'SESSION-LOG.md',note)
s=(root/'H003/Billu-Handoff.md').read_text(encoding='utf8')
s=s[:s.index('# H003')].replace('**H003','**H004')+note+'\n'+s[s.index('## How to move'):].replace('python pack.py H004','python pack.py H005')
(h/'Billu-Handoff.md').write_text(s,encoding='utf8')
p=h/'TRACKER.csv'
with open(p,encoding='utf-8-sig') as f:table=list(csv.reader(f))
for r in table[1:]:
 if r[0].startswith('04.'):r[-1]=['Isolated database passed. Verify real wake and toggle wiring.','400 text probes. Need supervised wake, slots and physical outcome.','9 checks, consent UI built, 12 matched clips. Verify consent expiry and redaction.'][int(r[0][-1])-1]+' See 04/v02.'
with open(p,'w',newline='',encoding='utf-8-sig') as f:csv.writer(f).writerows(table)
pack=root/'Billu-Transfer-H004.zip'
if not pack.exists():print(run(h,sys.executable,'pack.py','H004'))
print(run(h,sys.executable,'pack.py'))
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(pack) as z:z.extractall(tmp)
 print(run(tmp,sys.executable,'pack.py'))
 assert (P(tmp)/'CURRENT.md').read_bytes()==(h/'CURRENT.md').read_bytes()
brief='14 December 2026 | H004 | CP04 partial. Lava updated in place. See 03 Handoffs/H004/CURRENT.md and 15 Diagnostics/CP04-v0.2. Workspace '+rev+'. Verified Billu-Transfer-H004.zip.'
add(root/'CURRENT.md',note)
add(d/'05 Decisions/LOG.md',brief+' Preserve offline voice and Vosk. Measure alternatives before replacing.')
add(a/'docs/HANDOFF.md',brief+'\n'+report)
add(d/'06 Experiments/REGISTER.csv',f'2026-12-14,Lava,CP04-v0.2,raw intent,325,400,15 Diagnostics/CP04-v0.2/RESULTS.md\n2026-12-14,PC,CP04-v0.2,Vosk edits,{v},{words},15 Diagnostics/CP04-v0.2/paired.csv\n2026-12-14,PC,CP04-v0.2,Whisper edits,{q},{words},15 Diagnostics/CP04-v0.2/paired.csv')
index=d/'00 START HERE.txt'
backup=root/'START-before-H004.txt'
if not backup.exists():shutil.copy(index,backup)
index.write_bytes((brief+'\r\nRead H004 CURRENT.md, Billu-Handoff.md, TRACKER.csv and STANDING-RULES.md before starting. Update every session. Previous index follows.\r\n').encode()+backup.read_bytes())
print(index.read_bytes()[:70],pack.stat().st_size,sha(pack))
