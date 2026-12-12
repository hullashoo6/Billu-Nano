import json,hashlib,zipfile,shutil,subprocess
from pathlib import Path as P
apk=P('Billu-Nano-debug.apk')
shutil.copyfile('android/app/build/outputs/apk/debug/app-debug.apk',apk)
with zipfile.ZipFile(apk) as z:
 assert z.read('assets/Billu.html')==P('Billu.html').read_bytes()
assert hashlib.sha256(P('billu.bin').read_bytes()).hexdigest()==P('sha256.txt').read_text().strip()
keep=['.gitignore','billu.bin','Billu.html','Open-Billu.html','template.html','sha256.txt','evaluation.json','Billu-Nano-debug.apk','predict.py','export.py','pack.py','docs.py','release.py','nano.js','test.js','engine.js','evaluate.js','lab/train.ipynb','lab/kernel-metadata.json','android/gradlew.bat','android/build.gradle.kts','android/settings.gradle.kts','android/app/build.gradle.kts']
for glob in ['E01/*','E02/*','frozen/*','*.md','android/app/src/main/**/*','android/gradle/wrapper/*']:
 keep.extend(p.as_posix() for p in P('.').glob(glob) if p.is_file())
assert all('kaggle.json' not in f and '.venv' not in f and not f.endswith('.log') for f in keep)
P('SHA256SUMS').write_text(''.join(hashlib.sha256(P(f).read_bytes()).hexdigest()+'  '+f+'\n' for f in sorted(keep)))
keep.append('SHA256SUMS')
name='Billu-Nano-v0.1.zip'
with zipfile.ZipFile(name,'w',compression=zipfile.ZIP_DEFLATED) as z:
 for f in keep:z.write(f,'Billu-Nano/'+f)
with zipfile.ZipFile(name) as z:assert z.testzip() is None
print(name,len(keep),P(name).stat().st_size,hashlib.sha256(P(name).read_bytes()).hexdigest())
subprocess.run(['git','-c','core.autocrlf=false','add','--',*keep],check=True)
