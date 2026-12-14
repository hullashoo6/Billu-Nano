from pathlib import Path
import re,time,hashlib,subprocess as sp,os
apk=Path.home()/'AndroidStudioProjects/HindiPhoneAssistant/app/build/outputs/apk/debug/app-debug.apk'
adb=[os.environ['LOCALAPPDATA']+r'\Android\Sdk\platform-tools\adb.exe','-s','R9ZY70GWVFT']
def run(*args):return sp.check_output(adb+list(args),text=True,errors='replace').strip()
for i in range(140):
 log=Path('app-build.log').read_text(errors='replace')
 if 'BUILD SUCCESSFUL' in log:break
 if 'BUILD FAILED' in log:raise RuntimeError('build failed')
 time.sleep(3)
else:raise RuntimeError('build incomplete')
h=hashlib.file_digest(apk.open('rb'),'sha256').hexdigest()
print('Built',h,flush=True)
def check():
 path=run('shell','pm path app.sahayak').splitlines()[0].split(':',1)[1]
 assert path.endswith('/base.apk')
 return run('shell','sha256sum '+path).split()[0]
old=check()
print('Before',old,flush=True)
if old!=h:
 state=run('shell',"dumpsys window policy | grep 'showing='; dumpsys telephony.registry | grep mCallState=; dumpsys audio | grep mAudioModeOwner |head")
 assert 'showing=false' in state and 'MODE_NORMAL' in state and set(re.findall('mCallState=(\\d+)',state))=={'0'},'check lock/call state'
 print(run('install','-r',str(apk)),flush=True)
after=check()
print('Installed',after,run('shell',"dumpsys package app.sahayak | grep -E 'lastUpdateTime|versionName'"),flush=True)
assert after==h
print('VERIFIED')
