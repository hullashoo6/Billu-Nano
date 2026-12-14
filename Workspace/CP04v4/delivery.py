from pathlib import Path
import difflib
out=Path(__file__).parent
a=Path.home()/'AndroidStudioProjects/HindiPhoneAssistant'
ui=a/'app/src/main/java/app/sahayak/ui'
patch=''
def save(p,new):
 global patch
 old=p.read_text(encoding='utf8') if p.exists() else ''
 name=p.relative_to(a).as_posix()
 patch+=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'a/'+name if old else '/dev/null','b/'+name))
 p.write_text(new,encoding='utf8',newline='\n')
def edit(p,x,y):
 s=p.read_text(encoding='utf8')
 assert s.count(x)==1
 save(p,s.replace(x,y))
assert not (ui/'VaaniJob.kt').exists()
save(ui/'VaaniTransfer.java',(out/'VaaniTransfer.java').read_text().split(' public static void main')[0]+'}\n')
save(ui/'VaaniJob.kt',(out/'VaaniJob.kt').read_text())
save(a/'app/src/test/java/app/sahayak/ui/TransferTest.kt',(out/'TransferTest.kt').read_text())
edit(ui/'MainActivity.kt','super.onCreate(savedInstanceState)','super.onCreate(savedInstanceState)\n        VaaniJob.schedule(this)')
edit(a/'app/src/main/AndroidManifest.xml','</application>','''    <service android:name=".ui.VaaniJob" android:permission="android.permission.BIND_JOB_SERVICE" android:exported="false" />
    </application>''')
edit(a/'app/build.gradle.kts','cp043c','cp044')
(out/'delivery.patch').write_text(patch,encoding='utf8',newline='\n')
