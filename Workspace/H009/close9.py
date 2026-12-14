from final9 import *
assert 'VERIFIED Billu-Nano' in textlog('final9.log')
assert not new.exists() and not archive.exists()
print(run(old,sys.executable,'pack.py'))
state=[]
for repo in [a,n,public,P.home()/'Billu-Character-Engine',P.home()/'Billu-Voice-Assets']:
 branch=git(repo,'branch','--show-current')
 head=git(repo,'rev-parse','HEAD')
 assert head==git(repo,'rev-parse','origin/'+branch)
 assert not git(repo,'diff','--cached','--name-only') and not git(repo,'diff','--name-only')
 state.append(repo.name+' '+branch+' '+head+' untracked paths '+str(len(git(repo,'ls-files','--others','--exclude-standard').splitlines())))
summary="""# H009 | 14 December 2026 | Samsung CP046b | CP05 partial

Public clean source https://github.com/hullashoo6/Billu is a separate history. Read AGENTS.md and STATUS.md. Authorized writes only. Never expose private history, field data, credentials, weights or local paths. Keep public and private changes reviewed separately. 49 public engine JVM tests passed before the CP046b app-only update. Private repositories retain original histories. 35/35 Android JVM tests passed. No promotion or training.

"""+devlog()+"""
Accelerated vs standard median measured on matched generated questions, two repetitions each. Samsung 4.7895 vs 6.259 seconds, both 6/8. Lava 3.4565 vs 4.925 seconds, both 8/8. Timings are recognition stage only. Samsung 14 December was held both times in each mode. On-device hardware support is checked before attempting acceleration. Unknown real user latency. Do not claim 1.5s target. See 04/v06 and 05/v03.

"""+read(f/'README.md')+"""
Next check fresh Samsung network transfer and live date interpretation with consent. Verify real partial recovery on Lava and automatic restart after the new fix, independently review context, use balanced everyday coverage and freeze the accepted CP05 basis. Keep CP02 to CP05 open. No personal speech used. Read STANDING-RULES.md, RESUME.txt, 01/Automatic-model-delivery.md and original roadmap. Preserve versions and verify an incremented portable handoff at every checkpoint or session end. Report improvement opportunities.

""" +'\n'.join(state)+'\nUntracked items stay local. Use git status -suall. APKs under Desktop Billu/15 Diagnostics/CP04-v0.6. Excluded from transfer along with model weights and private assets.\n'
shutil.copytree(old,new)
v=new/'04/v06';v.mkdir()
for p in dest.iterdir():
 if p.is_file() and p.suffix in ['.md','.tsv','.json','.txt','.cpp','.py']:shutil.copy2(p,v/p.name)
shutil.copytree(f,new/'05/v03')
for path in [v,new/'05/v03']:
 for p in path.iterdir():assert not secret.search(p.read_bytes())
put(new/'STATUS.txt','\n'.join(state))
for p in [new/'CURRENT.md',new/'Billu-Handoff.md']:put(p,summary+'\nEarlier versions\n'+read(p))
append(new/'SESSION-LOG.md',summary)
rows=list(csv.reader(read(new/'TRACKER.csv').splitlines()))
for r in rows[1:]:
 if r[0].startswith(('04.','05.','12.','13.','25.','31.')) or r[0]=='01.H006':r[-1]+=' | H009 '+('05/v03 audit, independent review and freeze pending' if r[0].startswith('05.') else '04/v06 CP046b recovery and paired synthetic speed, network and live acceptance open')
assert len({r[0][:2] for r in rows[1:]})==32
with (new/'TRACKER.csv').open('w',encoding='utf-8-sig',newline='') as fp:csv.writer(fp).writerows(rows)
for name in ['STANDING-RULES.md','RESUME.txt','01/Automatic-model-delivery.md']:assert sha(old/name)==sha(new/name)
print(run(new,sys.executable,'pack.py','H009'))
with tempfile.TemporaryDirectory() as tmp:
 zipfile.ZipFile(archive).extractall(tmp)
 verify=run(tmp,sys.executable,'pack.py')
 for name in ['CURRENT.md','TRACKER.csv','05/v03/audit9.json','04/v06/metrics9.json','RESUME.txt','STANDING-RULES.md']:
  assert sha(P(tmp)/name)==sha(new/name)
receipt='H009 Billu-Transfer-H009.zip '+verify+' SHA256 '+sha(archive)
put(h/'H009-verification.txt',receipt)
put(h/'CURRENT.md',receipt+'\n'+summary+'\n'+read(h/'CURRENT.md'))
append(b/'05 Decisions/LOG.md',summary)
reg=b/'06 Experiments/REGISTER.csv'
with reg.open('a',encoding='utf8',newline='') as fp:
 for task,x,y in [('Lava standard',8,8),('Lava accelerated',8,8),('Samsung standard',6,8),('Samsung accelerated',6,8),('CP046b JVM',35,35),('Public engine',49,49),('Baseline brain hashes',6,6)]:
  csv.writer(fp).writerow(['2026-12-14','V5','H009',task,x,y,'H009/05/v03' if 'hashes' in task else 'H009/04/v06'])
start=b/'00 START HERE.txt'
shutil.copy2(start,h/'START-before-H009.txt')
put(start,receipt+'\nCP046b Samsung, CP05 partial. Read 03 Handoffs/H009/CURRENT.md, Billu-Handoff.md, TRACKER.csv, STANDING-RULES.md, 01/Automatic-model-delivery.md, 04/v06 and 05/v03. Preserve all permanent instructions. Previous index follows.\n'+read(start))
for p in [start,h/'CURRENT.md',reg,b/'05 Decisions/LOG.md',new/'SESSION-LOG.md',new/'TRACKER.csv',h/'H009-verification.txt']:assert 'H009' in read(p)
print(receipt,flush=True)
# Commit the small revision delta against the archived H008 base.
p=q/'H009-delta';p.mkdir()
for name in ['CURRENT.md','SESSION-LOG.md','STATUS.txt','SHA256SUMS','TRACKER.csv','Billu-Handoff.md']:
 shutil.copy2(new/name,p/name)
shutil.copytree(v,p/'04/v06')
shutil.copytree(new/'05/v03',p/'05/v03')
with tempfile.TemporaryDirectory() as tmp:
 shutil.copytree(old,tmp,dirs_exist_ok=True)
 shutil.copytree(p,tmp,dirs_exist_ok=True)
 assert run(tmp,sys.executable,'pack.py')==verify
put(q/'RESTORE.md','Extract H008 from Workspace/H008/handoff to a clean folder. Overlay the contents of H009-delta. Run python pack.py from the extracted folder. The reconstruction passed '+verify+'. Keep all restored data private.')
git(q,'add','-f','--','H009-delta','RESTORE.md','close9.py')
git(q,'commit','-m','Seal reproducible H009 handoff delta against verified H008')
publish(n,'Billu-Nano','master')
append(h/'H009-verification.txt','Private archive delta '+git(n,'rev-parse','HEAD'))
