from pathlib import Path as P
import csv,zipfile,tempfile,shutil,subprocess,sys
d=P.cwd();root=d/'03 Handoffs';old=root/'H005';h=root/'H006';req=d/'01 Requirements'
def run(p,*args):return subprocess.check_output(args,cwd=p).decode(errors='replace').strip()
def read(p):return p.read_text(encoding='utf-8-sig')
def write(p,t):p.write_text(t,encoding='utf8')
def add(p,t):
 if t not in read(p):
  with p.open('ab') as f:f.write(('\n'+t+'\n').encode())
assert 'H005' in read(d/'00 START HERE.txt').splitlines()[0]
print(run(old,sys.executable,'pack.py'),flush=True)
if not h.exists():shutil.copytree(old,h)
name='Automatic-model-delivery.md'
policy="""# Permanent product requirements | 14 December 2026 | H006
Owner decision. Applies to all future releases. Supersedes any Wi-Fi-first default and any hard 150 MB installer selection rule. These requirements await implementation and verification.

- No technical knowledge required.
- No reading required.
- No manual model downloads.
- No mandatory waiting before first use.
- Automatic recovery from interrupted downloads.
- Automatic rollback if an upgraded model fails.
- Offline operation after setup.
- No recurring AI inference charges.

## Delivery and accessibility
Prefer mobile data by default. Start automatically on first launch when mobile data is available, even on a metered connection. Never require Wi-Fi or wait for it. Do not require a model selection, download approval button or technical configuration from Billu. Respect Android, store and user restrictions including mandatory consent and data controls. Never bypass permission prompts. Where interaction is unavoidable use short spoken Hindi instructions. Keep recording consent separate. Do not upload speech or contacts for model delivery.

Bundle enough recognition, understanding and spoken feedback to complete useful tasks immediately even at first launch offline. Enhanced models download in the background. Keep the working model active until the replacement passes integrity, compatibility and startup checks. Resume interrupted transfers, avoid repeated full downloads and recover after restarts. Retain a known-good version and automatically restore it on load failure, crash loops or failed health checks. Avoid repeated retries on a broken release. Account for storage needed during staging and rollback.

## Quality and release checks
Prioritise demonstrated intelligence quality over installer size. Treat 150 MB as an optimisation goal. Preserve safety gates. Compare actual goal completion on representative Hindi, Hinglish and dialect speech. Measure initial APK, mobile bytes, installed and peak storage, peak RAM, battery drain and median and p95 response time on budget phones. Optimise all of them. Separate distribution costs from recurring inference costs.
Test a fresh offline launch, mobile-only setup with Wi-Fi off, interrupted downloads and reboot, corrupt and incompatible packs, insufficient storage, failed activation, automatic rollback and offline operation after setup. Observe a first-time non-reading user without coaching. Record evidence before marking complete.
"""
write(h/'01'/name,policy)
note="""# H006 | 14 December 2026 | Owner decision | CP04 remains partial
Read 01/Automatic-model-delivery.md first. Mobile data is the default. No Wi-Fi prerequisite. Prioritise intelligence quality over installer size while optimising storage, RAM, battery and response time. This session changed documentation only. No automatic downloader or rollback has been implemented. No new phone tests or model training. H005 engineering evidence follows.

Next finish CP04 live spoken date retest on CP043c, consent decline and interruption, history off and end-state verification. Then follow the tracker. Benchmark Vaani on budget Android hardware before selecting it. The current split voice pack was staged by a developer. First-run offline fallback, cellular delivery and recovery still need development. Do not assume the portable ZIP includes Android source, APKs, model binaries, private recordings or access to the original computer. Check access before editing. Update all records and verify the next archive before every session-ending reply.
"""
prompt=read(old/'RESUME.txt').strip()+' If using a transfer ZIP, verify it with python pack.py and read CURRENT.md, Billu-Handoff.md, TRACKER.csv, STANDING-RULES.md and 01/Automatic-model-delivery.md. Preserve the mobile-data default and quality priority. Never claim desktop sync without verification.'
write(h/'RESUME.txt',prompt)
write(h/'CURRENT.md',note+'\n## Previous engineering snapshot\n'+read(old/'CURRENT.md'))
write(h/'Billu-Handoff.md',note+'\n## Previous handoff for reference\n'+read(old/'Billu-Handoff.md').replace('python pack.py H006','python pack.py H007'))
add(h/'SESSION-LOG.md',note)
add(h/'STANDING-RULES.md','Apply 01/Automatic-model-delivery.md to all future builds and carry it into every handoff.')
p=h/'TRACKER.csv'
with open(old/'TRACKER.csv',encoding='utf-8-sig') as f:rows=list(csv.reader(f))
for r in rows[1:]:
 if r[0] in ['01.1','03.4','13.3']:r[-1]+=' | H006 permanent requirements in 01/Automatic-model-delivery.md. Delivery and device validation open.'
rows.append(['01.H006',rows[1][1],'Defined','Automatic mobile-data model delivery and immediately usable offline fallback','All H006 release checks pass on budget phones without manual downloads.','01/Automatic-model-delivery.md | implementation and testing open'])
with open(p,'w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
archive=root/'Billu-Transfer-H006.zip'
if not archive.exists():print(run(h,sys.executable,'pack.py','H006'))
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(archive) as z:z.extractall(tmp)
 print(run(tmp,sys.executable,'pack.py'))
 assert read(P(tmp)/'01'/name)==policy
print(run(h,sys.executable,'pack.py'))
write(req/name,policy)
add(req/'Billu-Requirements.md',policy)
add(d/'04 Release rules/MODEL-RELEASE.md','Apply the mandatory delivery and resource checks in Desktop/Billu/01 Requirements/Automatic-model-delivery.md. Quality takes priority over installer size.')
add(d/'05 Decisions/LOG.md',note)
add(d/'06 Experiments/REGISTER.csv','2026-12-14,documentation,H006,delivery policy only,no run,no run,01 Requirements/Automatic-model-delivery.md')
write(root/'CURRENT.md',note+'\n'+read(root/'CURRENT.md'))
write(d/'00 GPT PROMPT.txt',prompt)
idx=d/'00 START HERE.txt';shutil.copy(idx,root/'START-before-H006.txt')
write(idx,'H006 | 14 December 2026 | CP04 partial | Verified 03 Handoffs/Billu-Transfer-H006.zip\nRead 03 Handoffs/H006/CURRENT.md, Billu-Handoff.md, TRACKER.csv, STANDING-RULES.md and 01 Requirements/Automatic-model-delivery.md. Use 00 GPT PROMPT.txt for a new GPT.\nPrevious index follows\n'+read(idx))
assert read(req/name)==policy and 'H006' in read(idx).splitlines()[0] and note in read(d/'05 Decisions/LOG.md')
print('DONE',archive.stat().st_size)
