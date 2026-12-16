from paired import *
assert os.environ.get("ANDROID_SERIAL")=="SET_AUTHORIZED_SERIAL"
import tarfile,io,tempfile
sdk=home/'AppData/Local/Android/Sdk'
adb=sdk/'platform-tools/adb.exe'
pkg='org.billu.cp12local'
apk=next((work/'probe/build/outputs/apk/debug').glob('*.apk'))
def cmd(*args,data=None,timeout=60):
 return sp.run([adb,*args],input=data,capture_output=True,timeout=timeout,check=True).stdout.decode(errors='replace').strip()
def shell(*a):return cmd('shell',*a)
def get(f):
 res=sp.run([adb,'exec-out','run-as',pkg,'cat','files/'+f],capture_output=True,timeout=15).stdout.decode(errors='replace').strip()
 return '' if ('No such file' in res or 'Permission denied' in res) else res
def check():
 assert shell('getprop','ro.product.model')=='SM-M055F'
 assert pkg not in shell('pm','list','packages',pkg)
perm=sp.check_output([sdk/'build-tools/36.0.0/aapt.exe','dump','permissions',apk]).decode()
print(perm,flush=True)
assert 'RECORD_AUDIO' not in perm and 'INTERNET' not in perm
assert 'mMode=MODE_NORMAL' in shell('dumpsys','audio')
assert sha(apk)==json.loads((here/'device.json').read_text())['apk']
for _ in range(1):
 if pkg not in shell('pm','list','packages',pkg):break
 time.sleep(3)
check()
assert 'Success' in cmd('install','-t',apk,timeout=120)
record={'device':'SM-M055F','apk':sha(apk)}
try:
 cmd('shell','run-as',pkg,'mkdir','-p','files')
 with tempfile.TemporaryFile() as buf:
  with tarfile.open(fileobj=buf,mode='w',format=tarfile.USTAR_FORMAT) as ar:
   ar.add(home/'Billu-Nano/V5/speech/vosk-model-small-hi-0.22','files/model')
   ar.add(home/'Billu-Nano/Workspace/CP04v3/vaani.bin','files/vaani.bin')
   for i,x in enumerate(sample):
    with wave.open(str(wav(x)),'rb') as f:b=f.readframes(f.getnframes())
    info=tarfile.TarInfo('files/'+str(i)+'.pcm');info.size=len(b)
    ar.addfile(info,io.BytesIO(b))
   for item in ['platform','vosk','vaani']:
    info=tarfile.TarInfo('files/'+item+'.mode');info.size=len(item)
    ar.addfile(info,io.BytesIO(item.encode()))
  buf.seek(0)
  res=sp.run([adb,'exec-in','run-as',pkg,'tar','-xf','-'],stdin=buf,capture_output=True,timeout=180)
  assert '206820806' in shell('run-as',pkg,'wc','-c','files/vaani.bin'),res.stderr[:80]
 print('local data verified',flush=True)
 shell('input','keyevent','KEYCODE_WAKEUP')
 for mode in ['vosk','platform','vaani']:
  assert 'mMode=MODE_NORMAL' in shell('dumpsys','audio')
  dest=work/('run37_'+mode);dest.mkdir(exist_ok=True)
  shell('am','force-stop',pkg)
  shell('run-as',pkg,'cp','files/'+mode+'.mode','files/mode')
  assert get('mode')==mode,(mode,get('mode')[:20])
  assert shell('run-as',pkg,'sha256sum','files/0.pcm').split()[0]==sample[0]['pcm_sha256']
  print(shell('am','start','-W','-n',pkg+'/.Main','--es','mode',mode)[:160],flush=True)
  time.sleep(3)
  print('stage',get('stage'),get('support'),get('failure')[:90],shell('pidof',pkg) if pkg in shell('ps','-A') else 'no pid',flush=True)
  for j,x in enumerate(sample):
   end=time.time()+(30 if mode=="platform" else 70);success=False
   while time.time()<end:
    reply=get(mode+str(j)+'.json')
    if reply.startswith('{'):
     obj=json.loads(reply)
     (dest/(x['pcm_sha256']+'.json')).write_text(json.dumps(obj))
     success=True;break
    failure=get('failure')
    if failure:record[mode+'_error']=failure[:100];break
    if mode=='platform':
     reason=get('platformError');status=get('support')
     if reason or (status and status!='installedHindi=true'):
      record['provider']=status;record['error']=reason;break
    time.sleep(2)
   if not success:print('stopped',get('stage'),get('failure')[:90],get('platformError'),flush=True);break
   if j%5==0:print(mode,j,obj['ms'],flush=True)
  record[mode]=len(list(dest.glob('*.json')))
  record['provider']=get('support')
  print(record,flush=True)
finally:
 print(cmd('uninstall',pkg),flush=True)
 check();record['removed']=True
 (here/'phone.json').write_text(json.dumps(record,indent=2))