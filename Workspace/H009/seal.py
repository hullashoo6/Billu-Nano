from final9 import *
assert 'OK (1 test)' in textlog('second-verify.log')
assert 'job removed deliberately' in textlog('second-before.log')
assert 'verified boot=28 digest=0c177e83f5924fcf9e94e729038314e1ba80e3e750ada5d379e977d79cd1ba74' in textlog('second-after.log')
assert 'Status: ok' in textlog('restart10.log')
assert not (h/'H010').exists()
print(run(new,sys.executable,'pack.py'))
msg="""## CP046b Samsung recovery | 14 December 2026

Samsung passed the second reboot test. After deliberate removal of the scheduled job, automatic verification of a fully staged file finished before UI launch. The instrumented check passed and confirmed the previous file and verified copy matched the pinned digest. Injected failure cases covered a wrong digest, loader failure and stale trial marker. A healthy trial was accepted. Actual partial HTTP resumption across reboot and a real failed production upgrade remain unverified. The Samsung model was staged by USB after the network attempt stalled."""
note=msg+"""

H010 supersedes the pending Samsung result in H009. Boot 27 to 28. Lava readback remains pending. CP05 audit estimate 8/10 work areas, independent Hindi and provenance review and approval of the frozen dataset outstanding. Preserve all permanent rules, versions and previous evidence. Next investigate automatic mobile download, explicit date accuracy and real response time. No training or release.
"""
put(dest/'REBOOT-28.md',note+textlog('second-after.log').replace('\\n','\n'))
for repo,file,addition in [(a,'docs/HANDOFF.md',note),(public,'STATUS.md',msg),(n,'Workspace/H009/results.md',note)]:
 assert not git(repo,'diff','--cached','--name-only')
 if addition.strip() not in read(repo/file):
  assert not git(repo,'diff','--name-only','--',file)
  append(repo/file,addition)
  git(repo,'add','--',file)
  git(repo,'commit','-m','Record Samsung automatic verification after reboot and remaining network test')
 if repo==public:
  assert git(public,'remote','get-url','origin')=='https://github.com/hullashoo6/Billu.git'
  git(public,'-c','credential.helper=','-c','credential.helper=!gh auth git-credential','push','origin','main')
  assert git(public,'-c','credential.helper=','ls-remote','origin','refs/heads/main').split()[0]==git(public,'rev-parse','HEAD')
  print('public',git(public,'rev-parse','HEAD'),flush=True)
 else:publish(repo,'Billu-Android' if repo==a else 'Billu-Nano','main' if repo==a else 'master')
base=old
old=new
new=h/'H010'
archive=h/'Billu-Transfer-H010.zip'
src=read(q/'close9.py')
body=src[src.index('state=[]'):src.index('summary=')]+"""summary=note+'\\n'+'\\n'.join(state)+'\\n'
shutil.copytree(old,new)
v=new/'04/v06'
shutil.copy2(dest/'REBOOT-28.md',v/'REBOOT-28.md')
for name in ['STANDING-RULES.md','RESUME.txt']:
 append(new/name,'H010 records Samsung offline verification only. Continue from CURRENT.md. Keep all earlier requirements including versioned closeout and improvement opportunities.')
"""+src[src.index('put(new/\'STATUS.txt\''):src.index('# Commit the small')]
body=body.replace('H009','H010').replace('04/v06 CP046b recovery and paired synthetic speed, network and live acceptance open','04/v06/REBOOT-28.md offline reboot passed, network and live acceptance open')
body=body[:body.index('for name in [\'STANDING-RULES.md\',\'RESUME.txt\',\'01/')]+body[body.index('print(run(new,'):]
body=body[:body.index('for task,x,y in')]+"""for task,x,y in [('Samsung CP046b automatic offline verification boot 28',1,1)]:
  """+body[body.index('csv.writer(fp).writerow(['):]
exec(compile(body,'handoff10','exec'))
delta=q/'H010-delta.zip'
with zipfile.ZipFile(delta,'w',zipfile.ZIP_DEFLATED) as z:
 for file in new.rglob('*'):
  if file.is_file():
   rel=file.relative_to(new)
   if not (base/rel).exists() or sha(base/rel)!=sha(file):z.write(file,rel.as_posix())
with tempfile.TemporaryDirectory() as tmp:
 shutil.copytree(base,tmp,dirs_exist_ok=True)
 zipfile.ZipFile(delta).extractall(tmp)
 assert run(tmp,sys.executable,'pack.py')==verify
append(q/'RESTORE.md','H010: extract H008 cleanly and overlay H010-delta.zip directly. Run python pack.py. Binary zip preserves line endings. '+receipt+' Delta SHA256 '+sha(delta))
git(q,'add','-f','--','H010-delta.zip','RESTORE.md','seal.py')
git(q,'commit','-m','Verify portable H010 reboot evidence against H008 base')
publish(n,'Billu-Nano','master')
append(h/'H010-verification.txt','Private archive delta '+git(n,'rev-parse','HEAD'))
