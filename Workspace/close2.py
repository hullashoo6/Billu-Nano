import sys,zipfile,hashlib,subprocess,tempfile,shutil,csv
from pathlib import Path as P
d=P(sys.argv[1]);root=d/'03 Handoffs';h=root/'H002';r=P('Continuity-H002')
assert 'Baseline package OK' in P('installH.py.log').read_bytes().replace(bytes([0]),b'').decode('utf8','ignore')
def git(*a):return subprocess.check_output(['git',*a],text=True).strip()
def add(p,txt):
 if txt.encode() not in p.read_bytes():
  with p.open('ab') as f:f.write(('\r\n'+txt+'\r\n').encode())
 assert txt.encode() in p.read_bytes()
def put(p,b):
 if not p.exists():p.write_bytes(b)
 assert p.read_bytes()==b
files=['Continuity-H002/docs','Continuity-H002/dataset-recipe','Continuity-H002/baseline.sha']
git('add','--',*files)
if git('diff','--cached','--name-only','--',*files):git('commit','--only','-m','Restore CP03 v1.2 recipe and 32-checkpoint Billu desktop handoff H002','--',*files)
ref=git('log','-1','--format=%h','--',*files)
print('Commit',ref)
record='14 December 2026 | H002 | Git '+ref+' | Desktop restoration and verified CP03 v1.2 build. Next original CP03 scoring contract. CP02 human validation open.'
add(h/'SESSION-LOG.md',record)
for f in ['01/Billu-CP01-v1.1.zip','02/Billu-CP02-v0.4.zip','03/Billu-CP03-v1.0.zip','03/Billu-CP03-v1.1.zip','03/Billu-CP03-v1.2.zip']:
 with zipfile.ZipFile(h/f) as z:assert z.testzip()==None
def run(p,*a):subprocess.run([sys.executable,'-X','utf8','pack.py',*a],cwd=p,check=True)
dest=root/'Billu-Transfer-H002.zip'
if not dest.exists():run(h,'H002')
run(h)
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(dest) as z:z.extractall(tmp)
 run(tmp)
print('Portable package verified',dest.stat().st_size)
put(d/'00 GPT PROMPT.txt',(h/'RESUME.txt').read_bytes())
put(d/'04 Release rules'/'CHECKPOINT-CLOSEOUT.md',(h/'STANDING-RULES.md').read_bytes())
p=d/'00 START HERE.txt';backup=root/'START-before-H002.txt'
if not backup.exists():shutil.copy(p,backup)
msg='''BILLU | 14 December 2026 | H002
Read 03 Handoffs/CURRENT.md (latest entry first), then 03 Handoffs/H002/CURRENT.md, Billu-Handoff.md, TRACKER.csv and STANDING-RULES.md in H002. Read 04 Release rules before work.
Active priority is original checkpoint 03 acceptance scoring. CP02 human validation is open. CP03-v1.2 is a dataset filename, not acceptance signoff.
Before each checkpoint or session-ending reply update and verify the project folder, log and new portable handoff. Read 00 GPT PROMPT.txt for switching GPTs.
Transfers in 03 Handoffs include Billu-Transfer-H002.zip and Billu-Baselines.zip. Raw speech remains in 14 Training data/CP03-v1.1/speech.
14 Training data contains the verified CP03-v1.2 text candidate. Use candidate.jsonl once.
Earlier inventory below. Ignore the historical status line.
'''
p.write_bytes(msg.encode()+backup.read_bytes())
add(root/'CURRENT.md','## H002 | 14 December 2026\n'+record+'\nRead 03 Handoffs/H002/Billu-Handoff.md, TRACKER.csv and STANDING-RULES.md. Before every checkpoint final update all relevant desktop records and verify next handoff. 116430 candidate rows, 10602 social. No model promotion.')
add(d/'05 Decisions'/'LOG.md',record+' Follow the 32-step tracker. Keep historical CP03 filenames.')
add(d/'06 Experiments'/'REGISTER.csv','2026-12-14,32013,CP03-v1.2,Social rows in rebuilt candidate,10602,116430,14 Training data/CP03-v1.2/report.json')
assert p.read_bytes().startswith(msg.encode())
print('Verified',len(list(csv.DictReader(open(h/'TRACKER.csv',encoding='utf-8-sig')))),'tracker tasks',ref)

