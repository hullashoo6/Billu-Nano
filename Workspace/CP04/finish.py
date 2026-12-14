from pathlib import Path as P
import subprocess,sys,hashlib,shutil,zipfile,tempfile
from handoff import update
d=P(sys.argv[1]);a=P.cwd();k=P(__file__).parent.resolve();root=d/'03 Handoffs';h=root/'H003';dev=d/'15 Diagnostics'/'CP04-v0.1';w=k.parent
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
files='README.md RESULTS.md replay.py checks.py session.py reference.csv registry.csv fixture.tsv observations.json trials.csv replay-result.json CP04.patch'.split()
for n in files:copy(k/n,dev/n)
copy(a/'app/src/main/java/app/sahayak/data/AssistantDatabase.kt',dev/'android/AssistantDatabase.kt')
print(run(dev,sys.executable,'-X','utf8','checks.py'))
apk=a/'app/build/outputs/apk/debug/app-debug.apk'
assert sha(apk)=='39c3eb6a1775480d9cfc8e6cc62818eff31f391e6afd6eeab8923ed087208fbe'
copy(apk,dev/'Billu-CP04-v0.1-debug.apk')
copy(k/'gradle.log',dev/'gradle.log')
copy(a/'app/build/reports/lint-results-debug.txt',dev/'lint-results-debug.txt')
for n in ['app','engine']:
 for f in (a/n/'build/test-results').rglob('TEST-*.xml'):copy(f,dev/'local-tests'/f.name)
print('APK, logs and checks verified')
rel=['CP04/'+n for n in files]+['CP04/'+n for n in ['handoff.py','TraceTest.kt','Trace.kt','Panels.kt']]
run(w,'git','add','--',*rel)
if run(w,'git','diff','--cached','--name-only','--',*rel):run(w,'git','commit','--only','-m','CP04 opt-in diagnostics, persisted history, scoped Android patch and offline replay','--',*rel)
rev=run(w,'git','log','-1','--format=%h','--',*rel)
print('Git',rev)
if not h.exists():shutil.copytree(root/'H002',h)
for n in files+['android/AssistantDatabase.kt']:copy(dev/n,h/'04'/n)
if '# H003' not in (h/'CURRENT.md').read_text(encoding='utf8'):update(h,rev)
pack=root/'Billu-Transfer-H003.zip'
if not pack.exists():print(run(h,sys.executable,'pack.py','H003'))
print(run(h,sys.executable,'pack.py'))
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(pack) as z:z.extractall(tmp)
 print(run(tmp,sys.executable,'pack.py'))
note='14 December 2026 | H003 | Original CP04 partial. Android history and diagnostics built. See Desktop Billu/15 Diagnostics/CP04-v0.1 and 03 Handoffs/H003. No ADB device, no installation. Next verify the isolated history, wake, consent and export tests. Workspace Git '+rev+'. Android local changes preserved with scoped patch.'
add(root/'CURRENT.md','## H003 | Original CP04\n'+note)
add(d/'05 Decisions/LOG.md',note+' Diagnostics and history independent. Host status alone cannot verify task completion.')
add(d/'06 Experiments/REGISTER.csv','2026-12-14,local,CP04-v0.1,Android XML passing tests,66,66,15 Diagnostics/CP04-v0.1/RESULTS.md')
add(a/'docs/HANDOFF.md','## Session 11 CP04 engineering | H003\n'+note)
index=d/'00 START HERE.txt'
if not (root/'START-before-H003.txt').exists():shutil.copy(index,root/'START-before-H003.txt')
index.write_bytes(('BILLU | H003 | 14 December 2026\r\n'+note+'\r\nRead 03 Handoffs/H003/CURRENT.md, Billu-Handoff.md, TRACKER.csv and STANDING-RULES.md before work. Update and verify all related records before every final checkpoint reply.\r\nPrevious index for reference only\r\n').encode()+(root/'START-before-H003.txt').read_bytes())
assert 'H003' in index.read_text(encoding='utf-8-sig').splitlines()[0]
print('H003 verified',rev,pack.stat().st_size)
