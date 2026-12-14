from wrap import *
import io
src=h/'Billu-Transfer-H008.zip'
assert sha(src)=='724ad8628e1ec08e2497e006553329d64f3aefed4417cac4aed5838fc519d7b4'
def inspect(z):
 with zipfile.ZipFile(z) as arc:
  for name in arc.namelist():
   ext=P(name).suffix.lower()
   if ext in ('.wav','.mp3','.aac','.m4a','.ogg','.jks','.keystore','.pem','.key','.pfx','.env','.sqlite','.db'):raise ValueError(name)
   data=arc.read(name)
   if ext=='.zip':inspect(io.BytesIO(data))
   elif secret.search(data):raise ValueError(name)
inspect(src)
out=P('handoff');out.mkdir(exist_ok=True)
for file in [h/'H008-verification.txt',h/'H008/TRACKER.csv',h/'H008/CURRENT.md',h/'H008/RESUME.txt',h/'H008/STANDING-RULES.md',h/'H008/Billu-Handoff.md',h/'H008/SESSION-LOG.md',h/'H008/SHA256SUMS',b/'05 Decisions/LOG.md',b/'06 Experiments/REGISTER.csv']:
 assert not secret.search(file.read_bytes())
 shutil.copy2(file,out/file.name)
shutil.copy2(src,out/src.name)
git(q,'add','-f','--','handoff','end8.py','resume8.py','binary8.py','finishGit.py')
git(q,'commit','-m','Seal verified H008 portable archive, checkpoint status and decision history')
assert git(q,'hash-object','--no-filters','--','handoff/'+src.name)==git(q,'rev-parse',':Workspace/H008/handoff/'+src.name)
publish(n,'Billu-Nano','master')
receipt='H008 backup commit (includes immutable archive) '+git(n,'rev-parse','HEAD')
append(h/'H008-verification.txt',receipt)
print(receipt)
