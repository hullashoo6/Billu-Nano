from pathlib import Path as P
import sys,lzma,json,zipfile,hashlib,shutil,base64,io,subprocess as sp,os
W=P.cwd();N=W.parent; D=P(sys.argv[1]);A=P.home()/'AndroidStudioProjects/HindiPhoneAssistant'
sha=lambda b:hashlib.sha256(b).hexdigest()
buf=base64.b64decode(''.join((W/f'kit{i}.txt').read_text().strip() for i in range(4)))
assert sha(buf)=='b2e12b7f638c555271fe488feb04442192b16e0ff56ab793c1dcbd5fda6c59bc'
with zipfile.ZipFile(io.BytesIO(lzma.decompress(buf))) as z:z.extractall(W)
for name in ['01 Requirements','02 Benchmarks','03 Handoffs','04 Release rules','05 Decisions','06 Experiments']:(D/name).mkdir(exist_ok=True)
for name in ['Releases','Android snapshots','V7','Private data']:(W/name).mkdir(exist_ok=True)
cp='Billu-CP01-v1.0.zip';shutil.copy2(W/cp,D/'01 Requirements'/cp)
with zipfile.ZipFile(cp) as z:z.extractall(D/'01 Requirements')
shutil.copy2(W/'Billu-V6-Comparison.csv',D/'02 Benchmarks')
def write(file,s):
 p=D/file
 if not p.exists():p.write_text(s,encoding='utf8')
write('04 Release rules/MODEL-RELEASE.md',"""# Billu model release gate
Every model gets its own downloadable versioned ZIP. Preserve earlier builds. A link alone is insufficient.
- [ ] Quantized model weights and any required adapters
- [ ] Full training source, seed, dependency versions, hyperparameters and checkpoint location
- [ ] Dataset or reproducible preparation pipeline with provenance and split manifests
- [ ] Inference code and offline tester
- [ ] Frozen benchmark results and comparison with previous versions
- [ ] Known defects, limitations, failed tests and safety restrictions
- [ ] Exact parameter count, model bytes, release archive size and APK size when applicable
- [ ] Integration instructions, Android checks, rollback and dependencies
- [ ] Architecture and training notes
- [ ] Test extracted ZIP, verify hashes and record source commit. Never include tokens, signing keys or private field recordings.
""")
write('03 Handoffs/SESSION-TEMPLATE.md',"""# Date and session
- [ ] Update CURRENT.md and save dated handoff
- [ ] Checkpoint, completed items, evidence and open gates
- [ ] Decisions and reasons, rejected approaches and assumptions
- [ ] Previous working version and rollback location
- [ ] Reproduction commands, environment, data version, seeds, results and hashes
- [ ] Git status and relevant local commits for each changed repository
- [ ] Defects, priority, blockers and next action
- [ ] Update decisions, experiments and release index. Preserve older versions.
""")
write('03 Handoffs/CURRENT.md',"""# Current handoff • 13 December 2026
Checkpoint 01 complete as a specification. CP02 next. Freeze independent evaluation before preparing V7 training data. Target 50,000 text cases, 5,000 independent recordings and 500 physical scenarios. Keep the 66 field cases private and separate. Record natural and generated results separately.
Samsung M05 last verified with V5 20M hybrid debug build. 22/66 reported goals met, 7 partial, 36 failures, 1 boundary. No candidate approved for release. V6 remains experimental.
Critical defects include wrong action routing, missing negation, ASR name errors, conflicting mode and intent, mute restoration, screen timeout, missing history and spoken receipts. Freeze visual redesign. Read the Android repo docs/HANDOFF.md and inspect local changes before editing.
Desktop holds planning files. Local Workspace holds releases and evaluation sources. Original training runs remain under Billu-Nano. Never train on private field cases.
""")
write('05 Decisions/LOG.md',"""# Decisions • 13 December 2026
- Keep V5 20M as the field baseline. V6 lacks consistent gains across tests.
- Measure meaning and verified completion separately because recognition and Android routing both failed.
- Use offline Hindi and Hinglish with zero recurring AI cost, free Kaggle training only and fewer than 50M language parameters.
- Preserve existing working directories to avoid breaking Android builds. Keep names and large archives outside OneDrive.
""")
write('06 Experiments/REGISTER.csv','Date,Model,Dataset,Test,Hits,Total,Source\n'+''.join(f'2026-12-13,{v},{d},Template-heavy text,{hit},20000,02 Benchmarks/Billu-V6-Comparison.csv\n' for v,d,hit in zip(['V5-10','V5-20','V5-28','V6-20','V6-30','V6-40'],[108578]*3+[132317]*3,[16278,17000,16746,16638,16961,16910])))
write('02 Benchmarks/CP02-NEXT.md','''# Checkpoint 02 • pending
Freeze case IDs, expected goals, required slots, prohibited actions, context and pass rules. Split by speaker, source and scenario family before augmentation. Check exact and near duplicates against prior data. Keep field cases as regression only. Reserve a blind test partition. Include the Tauji conversation, action-to-chat transitions, corrections, ASR confusion and background speech. Record provenance, consent, device and subgroup sizes. No V7 training before the data audit.
''')
snap=W/'Android snapshots'/'2026-12-13-V5';snap.mkdir(exist_ok=True)
for f in ['app/build.gradle.kts','app/src/main/java/app/sahayak/ui/NanoV5.java','app/src/main/java/app/sahayak/ui/AssistantViewModel.kt','app/src/main/assets/billu_v5.bin','docs/HANDOFF.md','app/build/outputs/apk/debug/app-debug.apk']:
 p=snap/f
 if (A/f).is_file() and not p.exists():p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(A/f,p)
if not (snap/'git-state.txt').exists():
 (snap/'git-state.txt').write_bytes(sp.check_output(['git','rev-parse','HEAD'],cwd=A)+sp.check_output(['git','status','--short'],cwd=A))
print('Snapshot', (snap/'app/build/outputs/apk/debug/app-debug.apk').stat().st_size)
P('V5/package.py').write_text("import hashlib,json,base64,zipfile\nfrom pathlib import Path as P\nimport sys\nfor n in map(int,sys.argv[1:]):\n b=P(f'm{n}.bin').read_bytes()\n assert hashlib.sha256(b).hexdigest()==json.loads(P(f'pred{n}.json').read_text())['sha256']\n html=P('demo.html').read_text().replace('ENCODER_JS',P('encoder.js').read_text()).replace('WEIGHTS_HERE',base64.b64encode(b).decode())\n dst=f'../Releases/Billu-V5-{n}M.zip'\n with zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:\n  z.writestr('Billu.html',html)\n  z.write('MODEL.txt')\n  z.write('../Billu-V6-Comparison.csv','comparison.csv')\n  for f in ('README.md data.xz bench.xz model.py eval5.py fresh.txt encoder.js infer.py retrieval.py retriever.js match.js parity.js smoke.js baseline.json demo.html text.csv phones.csv audit.json speech.py Lab.java Session.java grammar.json '+f'm{n}.bin pred{n}.json report{n}.json retrieval{n}.json').split():z.write(f)\n with zipfile.ZipFile(dst) as z:assert not z.testzip()\n print(dst,P(dst).stat().st_size)\n")
P('V6/package.py').write_text('from pathlib import Path as P\nimport json,hashlib,base64,zipfile,subprocess,sys\nsha=lambda b:hashlib.sha256(b).hexdigest()\nassert sha(P(\'vosk.zip\').read_bytes())==\'7c50a10866889f0ac21d912c20537a055a597ed09fc1d3e5bcd798f9f0017e48\'\nfor n in sys.argv[1:]:\n b=P(\'m\'+n+\'.bin\').read_bytes()\n assert sha(b)==json.loads(P(\'pred\'+n+\'.json\').read_text())[\'sha256\']\n guard=P(\'guard\'+n+\'.json\').read_text()\n assert json.loads(guard)[\'base\']==json.loads(b.split(b\'\\n\',1)[0])[\'params\']\n html=P(\'demo.html\').read_text()\n html=html.split(\'<details>\')[0]+\'<p>review · आगे जाँच ज़रूरी है। repeat · फिर बोलिए। hold · कोई काम नहीं होगा।</p>\\n\'+html.split(\'</details>\')[1]\n html=html.replace("x=>x.charCodeAt(0)))","x=>x.charCodeAt(0)),"+guard+")")\n html=\'\\n\'.join(l for l in html.splitlines() if "el(\'weights\').onchange" not in l)\n html=html.replace(\'ENCODER_JS\',P(\'voice_encoder.js\').read_text()).replace(\'WEIGHTS_HERE\',base64.b64encode(b).decode())\n P(\'Billu.html\').write_text(html)\n subprocess.run([\'node\',\'smoke.js\',\'Billu.html\'],check=True)\n files=\'MODEL.txt README.md review_eval.py sample.wav PLAN.md data.xz training.jsonl.xz bench.xz audit.json baseline.json fresh.txt infer.py model.py encoder.js parity.js smoke.js eval5.py retrieval.py retriever.js match.js probes.json demo.html phone20.txt limited20.txt train.py voice.py voice_encoder.js listen.py verify.js voice_eval.py voice_train.py guarddata.json guarddata.py fit.py assemble.py speech_commands.py speech_real.py spoken_test.py spoken.jsonl commands.jsonl pairs.tsv pairs.py old.py get_external.py collect.py transfer_eval.py Vosk-LICENSE.txt Billu.html\'.split()\n files+=[f\'review{n}.json\',f\'m{n}.bin\',f\'guard{n}.json\',f\'pred{n}.json\',f\'retrieval{n}.json\',f\'voiceReport{n}.json\',f\'transfer6-m{n}.json\',f\'m{n}/report.json\',f\'m{n}/scores.json\',\'pairs\'+str(json.loads(guard)[\'base\'])+\'.csv\']\n files+=list(map(str,P(\'.\').glob(\'*_in*.jsonl\')))\n dst=f\'../Releases/Billu-V6-{n}M.zip\'\n with zipfile.ZipFile(dst,\'w\',compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:\n  for f in files:z.write(f)\n  z.write(\'../Billu-V6-Comparison.csv\',\'comparison.csv\')\n  with zipfile.ZipFile(\'vosk.zip\') as source:\n   for f in source.namelist():\n    if not f.endswith(\'/\'):z.writestr(f,source.read(f))\n  z.writestr(\'SHA256SUMS.txt\',\'\'.join(sha(P(f).read_bytes())+\'  \'+f+\'\\n\' for f in files))\n with zipfile.ZipFile(dst) as z:assert not z.testzip()\n print(dst,P(dst).stat().st_size)\n')

for v,ns in [('V5',[10,20,28]),('V6',[20,30,40])]:
 root=W/v;os.chdir(root)
 for f in ['bench.xz','data.xz']:shutil.copy2(N/'V5'/f,f)
 for f in (['grammar.json','Lab.java','Session.java'] if v=='V5' else ['commands.jsonl','spoken.jsonl','sample.wav','voicejob/voice_train.py']+[x.name for x in (N/v).glob('*_in*.jsonl')]):
  shutil.copy2(N/v/f,P(f).name)
 if v=='V6':
  shutil.copy2(N/'V5/hi.zip','vosk.zip')
  sp.run([sys.executable,'-X','utf8','collect.py'],check=True) if P('hi.json').exists() else sp.run([sys.executable,'-X','utf8','-c',"exec(open('collect.py').read().replace(\"open('hi.json'\",\"open('../../V6/hi.json'\"))"],check=True)
 for n in ns:
  b=(N/v/f'm{n}/out/brain.bin').read_bytes()
  m=json.loads(P(f'pred{n}.json').read_text());assert sha(b)==m['sha256']
  P(f'm{n}.bin').write_bytes(b)
  P('MODEL.txt').write_text(f"Billu {v} {n}M\n{m['params']} parameters\n{len(b)} bytes\nSHA256 {sha(b)}\nExperimental. See README.md for limits and usage.\n")
  sp.run([sys.executable,'-X','utf8','package.py',str(n)],check=True)
print('DONE')



