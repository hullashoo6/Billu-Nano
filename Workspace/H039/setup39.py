from pathlib import Path as P
import shutil,zipfile,json,hashlib
home=P.home();cp=home/'Billu-CP12-local';here=P(__file__).resolve().parent;src=cp/'probe';pr=cp/'probe39'
pr.mkdir(exist_ok=True)
for f in ['settings.gradle','local.properties']:shutil.copy2(src/f,pr/f)
s=(src/'build.gradle').read_text().split('dependencies')[0].replace('org.billu.cp12local','org.billu.sra39').replace('minSdk 33','minSdk 28')
(pr/'build.gradle').write_text(s+"dependencies { implementation 'com.microsoft.onnxruntime:onnxruntime-android:1.22.0' }\n")
java=pr/'src/main/java/org/billu/sra39'
java.mkdir(parents=True,exist_ok=True)
shutil.copy2(src/'src/main/AndroidManifest.xml',pr/'src/main/AndroidManifest.xml')
if (here/'Main.java').exists():shutil.copy2(here/'Main.java',java/'Main.java')
with zipfile.ZipFile(cp/'front/preproc.pt') as z:
 (pr/'filters.bin').write_bytes(z.read('preproc/data/0')+z.read('preproc/data/1'))
print('filters', (pr/'filters.bin').stat().st_size)
for f,h in json.loads((here.parent/'CP12-v04/sra.json').read_text())['files'].items():
 with (cp/'sra'/f).open('rb') as fp:assert hashlib.file_digest(fp,'sha256').hexdigest()==h
