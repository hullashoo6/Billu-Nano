import csv,sys,shutil
from pathlib import Path as P
def update(h,rev):
 note=f"""# H003 • 14 December 2026 | Parent H002
Ajit chose original Checkpoint 04. Engineering build complete, physical signoff pending. No phone was attached to ADB. Nothing installed. No training. Android working tree started on e604f6a with V5 changes. CP04 patch and test evidence are in 04. Source snapshot reference {rev}. Read 04/README.md before tests.

Next step is a data-preserving device check with authorized Samsung or Lava and an isolated profile. Confirm app identity and permissions. Use mock trials to verify saved history off/on, cold popup, restart and clear, debug opt-in, export redaction and expiry. Pair observed end states with the exported report. No raw audio capture added. Do not exercise delete-all on a personal profile. Unobserved wake misses, ASR meaning, actual device outcomes, slot correctness and interruption recovery need external evidence. Improve automated coverage with instrumentation tests. CP02 human validation and original CP03 acceptance contract remain open. Latest text is still CP03-v1.2 under historical dataset filenames. Do not assume a clean Android tree or replace prior work.
"""
 (h/'CURRENT.md').write_text(note,encoding='utf8')
 with open(h/'SESSION-LOG.md','a',encoding='utf8') as f:f.write('\n'+note+'\n'+(h/'04/RESULTS.md').read_text(encoding='utf8'))
 p=h/'Billu-Handoff.md';s=p.read_text(encoding='utf8').replace('**H002 ·','**H003 ·').replace('python pack.py H003','python pack.py H004')
 s=s[:s.index('# H002')]+note+'\n'+s[s.index('## How to move'):]
 s=s.replace('### 04 · Establish diagnostic and testing infrastructure · Partial','### 04 · Establish diagnostic and testing infrastructure · Partial\n\nSee 04/RESULTS.md and 04/README.md. Android changes built, live acceptance open.')
 p.write_text(s,encoding='utf8')
 p=h/'TRACKER.csv';a=list(csv.reader(open(p,encoding='utf-8-sig')))
 for r in a[1:]:
  if r[0].startswith('04.'):r[-1]=['SavedPanel + SQLite checks. Verify cold popup, restart and clear.','Debug build V5 trace. Test home wake and final device state.','Redacted replay checks passed. Verify export and expiry. No live audio recording.'][int(r[0][-1])-1]
 with open(p,'w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(a)
