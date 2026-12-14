from final9 import *
base=old
old=h/'H010'
new=h/'H011'
archive=h/'Billu-Transfer-H011.zip'
assert not new.exists() and not archive.exists()
print(run(old,sys.executable,'pack.py'))
src=q/'CP06-v01'
report=read(src/'README.md')
for file in src.iterdir():assert file.is_file() and not secret.search(file.read_bytes()),file
target=b/'17 External resources/CP06-v01'
if not target.exists():shutil.copytree(src,target)
for file in src.iterdir():assert sha(file)==sha(target/file.name)
assert not git(n,'diff','--cached','--name-only')
git(q,'add','-f','--','CP06-v01','close11.py')
git(q,'commit','-m','Start CP06 source review, pinned provenance and Hindi evaluation fixtures')
publish(n,'Billu-Nano','master')
state=[]
for repo in [a,n,public,P.home()/'Billu-Character-Engine',P.home()/'Billu-Voice-Assets']:
 branch=git(repo,'branch','--show-current')
 head=git(repo,'rev-parse','HEAD')
 assert head==git(repo,'rev-parse','origin/'+branch)
 state.append(repo.name+' '+branch+' '+head+' tracked changes '+str(len(git(repo,'status','--porcelain','-uno').splitlines()))+' untracked '+str(len(git(repo,'ls-files','--others','--exclude-standard').splitlines())))
summary='# H011 | 14 December 2026 | CP06 started, partial\n'+report+'\nCP05 review and freeze remain pending. No model or app change. Preserve all closeout and automatic delivery rules. H010 cleanup removed temporary NDK 27.2.12479018 and CMake 3.22.1, reinstall for native builds. Previous evidence follows.\n'+'\n'.join(state)
shutil.copytree(old,new)
shutil.copytree(src,new/'06/v01')
put(new/'STATUS.txt','\n'.join(state))
for p in [new/'CURRENT.md',new/'Billu-Handoff.md']:put(p,summary+'\n\n'+read(p))
append(new/'SESSION-LOG.md',summary)
rows=list(csv.reader(read(new/'TRACKER.csv').splitlines()))
for r in rows[1:]:
 if r[0].startswith('06.'):r[-1]+=' | H011 06/v01 '+{'06.1':'resource gaps and original contrast cases, audio and dialect review open','06.2':'MuRIL and Qwen shortlisted, no benchmark','06.3':'source hashes and usage holds, clearance pending'}[r[0]]
assert len({r[0][:2] for r in rows[1:]})==32
with (new/'TRACKER.csv').open('w',encoding='utf-8-sig',newline='') as fp:csv.writer(fp).writerows(rows)
print(run(new,sys.executable,'pack.py','H011'))
with tempfile.TemporaryDirectory() as tmp:
 zipfile.ZipFile(archive).extractall(tmp)
 verify=run(tmp,sys.executable,'pack.py')
 for name in ['CURRENT.md','TRACKER.csv','06/v01/sources.json','06/v01/README.md','RESUME.txt','STANDING-RULES.md']:assert sha(P(tmp)/name)==sha(new/name)
receipt='H011 Billu-Transfer-H011.zip '+verify+' SHA256 '+sha(archive)
put(h/'H011-verification.txt',receipt)
put(h/'CURRENT.md',receipt+'\n'+summary+'\n'+read(h/'CURRENT.md'))
append(b/'05 Decisions/LOG.md',summary)
reg=b/'06 Experiments/REGISTER.csv'
with reg.open('a',encoding='utf8',newline='') as fp:
 for task,x,y in [('source cards pinned',9,11),('fixture structure only',16,16)]:csv.writer(fp).writerow(['2026-12-14','CP06','H011',task,x,y,'H011/06/v01'])
start=b/'00 START HERE.txt'
shutil.copy2(start,h/'START-before-H011.txt')
put(start,receipt+'\nRead 03 Handoffs/H011 CURRENT.md, Billu-Handoff.md, TRACKER.csv, STANDING-RULES.md, RESUME.txt, 01/Automatic-model-delivery.md and 06/v01. CP06 partial. Keep prior instructions.\n'+read(start))
for p in [start,h/'CURRENT.md',reg,b/'05 Decisions/LOG.md',new/'SESSION-LOG.md',new/'TRACKER.csv',h/'H011-verification.txt']:assert 'H011' in read(p)
print(receipt,flush=True)

delta=q/'H011-delta.zip'
with zipfile.ZipFile(delta,'w',zipfile.ZIP_DEFLATED) as z:
 for file in new.rglob('*'):
  if file.is_file():
   rel=file.relative_to(new)
   if not (base/rel).exists() or sha(base/rel)!=sha(file):z.write(file,rel.as_posix())
with tempfile.TemporaryDirectory() as tmp:
 shutil.copytree(base,tmp,dirs_exist_ok=True)
 zipfile.ZipFile(delta).extractall(tmp)
 assert run(tmp,sys.executable,'pack.py')==verify
append(q/'RESTORE.md','H011: extract H008 cleanly and overlay H011-delta.zip directly. Run python pack.py. Binary zip preserves line endings. '+receipt+' Delta SHA256 '+sha(delta))
git(q,'add','-f','--','H011-delta.zip','RESTORE.md','close11.py')
git(q,'commit','-m','Verify portable H011 source audit against H008 base')
publish(n,'Billu-Nano','master')
append(h/'H011-verification.txt','Private archive delta '+git(n,'rev-parse','HEAD'))
