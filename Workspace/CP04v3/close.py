from pathlib import Path as P
import subprocess,sys,hashlib,shutil,zipfile,tempfile
import csv,statistics
d=P(sys.argv[1]);a=P.cwd();k=P(__file__).parent.resolve();root=d/'03 Handoffs';h=root/'H005';dev=d/'15 Diagnostics'/'CP04-v0.3';w=k.parent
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
from metrics import scores
assert 'OK (1 test)' in log('result.log') and 'Status: ok' in log('result.log')
assert 'installed hash verified' in log('result.log')
apk=a/'app/build/outputs/apk/debug/app-debug.apk'
assert sha(apk) in log('result.log')
names=['small','vosk','fast']
if (k/'vaani.csv').exists() and len((k/'vaani.csv').read_text().splitlines())==13:names+=['vaani']
m=scores(names)
print(m)
assert len(m)==4
assert 'match\u0027: 334' in log('result.log')
with open(k/'scores.csv','w',newline='') as f:
 wr=csv.writer(f);wr.writerow(['engine','words','edits','WER','wins_vs_small','losses_vs_small']);wr.writerows(m)
words,v,q=m[0][1],m[1][2],m[2][2]
report=f"""# H005 | 14 December 2026 | CP04 partial
Lava LXX503 updated in place to 0.1.0-v1-nano5-20m-cp043c. V5 unchanged. SHA256 {sha(apk)}. Launch verified. Split QA APK {apk.stat().st_size} bytes plus identical 63145178 byte offline ONNX pack. Combined first installation exceeds 150 MB. Pack hash matched CP042 and real synthesis produced nonzero PCM. No subjective voice rating. Prior CP042, CP043 and CP043b retained. Use 04/v03/README.md. Do not install the APK alone on a clean device.

400 repeat diagnostic cases. Raw 325 correct, 75 wrong. Projected guard 334 matches, 32 holds, 34 wrong. Wrong call proposals 23 to 0. First guard version held too many requests, 319 matches. Refined call phrasing and alarm and deletion checks. See result.log for timing. Six guard assertions and disposable database tests passed. Simulated routing excludes actual dispatch, observer and ASR. Do not claim zero risk. Re-evaluate with independently collected speech, including compound and pending commands.

CP042 owner reported correct Monday from home and history visible. One six-second approved introduction exported with wake still enabled, non-silent. Small recogniser lost the start of a name. Large Hindi recogniser closer, still approximate. No private audio, names or transcripts in this bundle. No trace proving automatic fault detection. 75 observer goals with scorer. Owner reported 2/3 follow-up tasks succeeded (arithmetic and no-call). Spoken December failed. Build c adds bounded spoken date conversion and Android assertions, still needs voice retest. The name probe was not a task. Vaani approximated name but changed surname spelling. See goals.csv. Continue with genuine consented commands, denial and interruption, screen-off and history disabled, capture metadata only with opt-in.

Vaani is the small Hindi Whisper Vaani Q6 checkpoint. No personal samples included in WER. Matched desktop speech scores (engine, words, edits, WER percent, clips better and worse than small) {m}. Small is the production Hindi Vosk. vosk is full Hindi 0.22. fast is Hindi Whisper Base greedy. Malformed UTF-8 replaced before normalization, so treat Whisper as a pipeline diagnostic. Vaani results only if complete. Keep small until name accuracy, task completion, latency and mobile memory are evaluated. No training. CP02 human validation and CP03 acceptance still open.
"""
(k/'RESULTS.md').write_text(report,encoding='utf8')
files='vlive.py README.md RESULTS.md cases.tsv lava.tsv goals.csv goals.py Guard.kt delta.patch apply.py device.py asr.py fast.py live.py metrics.py scores.csv close.py'.split()+[n+'.csv' for n in names[1:]]
for n in files+['result.log','c.log','v2/lava.tsv','v2/delta.patch','v2/final.log','v1/lava.tsv','v1/delta.patch','v1/deploy.log']:copy(k/n,dev/n)
copy(k/'v2/app-debug.apk',dev/'Billu-CP043b.apk')
copy(k/'v1/app-debug.apk',dev/'Billu-CP043.apk')
copy(apk,dev/'Billu-CP043c.apk')
copy(a/'app/src/main/assets/tts-hi/model.onnx',dev/'voice43/model.onnx')
copy(a/'app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk',dev/'Billu-Probe.apk')
rel=['CP04v3/'+n for n in files]
run(w,'git','add','--',*rel)
if run(w,'git','diff','--cached','--name-only','--',*rel):run(w,'git','commit','--only','-m','CP04 v03 guard, split voice, paired Hindi replay, field goals and Lava evidence','--',*rel)
rev=run(w,'git','log','-1','--format=%h','--',*rel)
print('Git',rev)
if not h.exists():shutil.copytree(root/'H004',h)
for n in files:copy(dev/n,h/'04/v03'/n)
note=report+'\nWorkspace master scoped snapshot '+rev+'. Android main '+run(a,'git','rev-parse','--short','HEAD')+' working changes retained.\n'+run(a,'git','status','--short')+'\n'
(h/'CURRENT.md').write_text(note,encoding='utf8')
add(h/'SESSION-LOG.md',note)
s=(root/'H004/Billu-Handoff.md').read_text(encoding='utf8')
s=s[:s.index('# H004')].replace('**H004','**H005')+note+'\n'+s[s.index('## How to move'):].replace('python pack.py H005','python pack.py H006')
(h/'Billu-Handoff.md').write_text(s,encoding='utf8')
p=h/'TRACKER.csv'
with open(p,encoding='utf-8-sig') as f:table=list(csv.reader(f))
for r in table[1:]:
 if r[0].startswith('04.'):r[-1]=['Owner verified weekday from home and history on CP042. Verify off and restart.','400 guard probes. 75 goal cases. Need live regression and independent replay.','One consented introduction replayed. Verify decline, interruption and redaction.'][int(r[0][-1])-1]+' See 04/v03.'
with open(p,'w',newline='',encoding='utf-8-sig') as f:csv.writer(f).writerows(table)
pack=root/'Billu-Transfer-H005.zip'
if not pack.exists():print(run(h,sys.executable,'pack.py','H005'))
print(run(h,sys.executable,'pack.py'))
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(pack) as z:z.extractall(tmp)
 print(run(tmp,sys.executable,'pack.py'))
 assert (P(tmp)/'CURRENT.md').read_bytes()==(h/'CURRENT.md').read_bytes()
brief='14 December 2026 | H005 | CP04 partial. Lava updated in place. See 03 Handoffs/H005/CURRENT.md and 15 Diagnostics/CP04-v0.3. Workspace '+rev+'. Verified Billu-Transfer-H005.zip.'
add(root/'CURRENT.md',note)
add(d/'05 Decisions/LOG.md',brief+' Preserve offline voice and Vosk. Measure alternatives before replacing.')
add(a/'docs/HANDOFF.md',brief+'\n'+report)
add(d/'06 Experiments/REGISTER.csv',f'2026-12-14,Lava,CP04-v0.3,raw intent,325,400,15 Diagnostics/CP04-v0.3/RESULTS.md\n2026-12-14,PC,CP04-v0.3,Vosk large edits,{v},{words},15 Diagnostics/CP04-v0.3/scores.csv\n2026-12-14,PC,CP04-v0.3,Whisper Hindi base greedy edits,{q},{words},15 Diagnostics/CP04-v0.3/scores.csv')
add(d/'06 Experiments/REGISTER.csv',f'2026-12-14,PC,CP04-v0.3,Vaani edits,{m[3][2]},{words},15 Diagnostics/CP04-v0.3/scores.csv')
index=d/'00 START HERE.txt'
backup=root/'START-before-H005.txt'
if not backup.exists():shutil.copy(index,backup)
index.write_bytes((brief+'\r\nRead H005 CURRENT.md, Billu-Handoff.md, TRACKER.csv and STANDING-RULES.md before starting. Update every session. Previous index follows.\r\n').encode()+backup.read_bytes())
print(index.read_bytes()[:70],pack.stat().st_size,sha(pack))
