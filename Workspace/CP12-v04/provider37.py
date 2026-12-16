import paired as p
from paired import *
import tarfile,io
exec((here/'phone.py').read_text().split("for _ in range(1):")[0].replace("work/'probe/","work/'pipe37/").replace("org.billu.cp12local","org.billu.pipe37").replace("assert sha(apk)==json.loads((here/'device.json').read_text())['apk']",""))
assert "package: org.billu.pipe37" in perm
check()
assert 'Success' in cmd('install','-t',apk,timeout=120)
report=dict(apk=sha(apk),device='SM-M055F',api=shell('getprop','ro.build.version.sdk'))
def run(tag,rows,segments=True,paced=False):
 assert 'mMode=MODE_NORMAL' in shell('dumpsys','audio')
 shell('am','force-stop',pkg)
 assert 'Success' in shell('pm','clear',pkg)
 shell('run-as',pkg,'mkdir','-p','files')
 buf=io.BytesIO()
 with tarfile.open(fileobj=buf,mode='w',format=tarfile.USTAR_FORMAT) as ar:
  for j,x in enumerate(rows):
   with wave.open(str(wav(x)),'rb') as f:
    assert (f.getframerate(),f.getsampwidth(),f.getnchannels())==(16000,2,1)
    b=f.readframes(f.getnframes())
   info=tarfile.TarInfo('files/'+str(j)+'.pcm');info.size=len(b);ar.addfile(info,io.BytesIO(b))
 cmd('exec-in','run-as',pkg,'tar','-xf','-',data=buf.getvalue())
 assert shell('run-as',pkg,'sha256sum','files/0.pcm').split()[0]==rows[0]['pcm_sha256']
 shell('input','keyevent','KEYCODE_WAKEUP')
 shell('am','start','-W','-n',pkg+'/.Main','--ez','segments',str(segments).lower(),'--ez','paced',str(paced).lower())
 folder=work/tag;folder.mkdir(exist_ok=True)
 num=0
 for j,x in enumerate(rows):
  until=time.monotonic()+45
  while time.monotonic()<until:
   raw=get('result'+str(j)+'.json')
   if raw.endswith('}'):break
   time.sleep(.65)
  else:raise RuntimeError((get('stage'),get('support'),get('failure')))
  obj=json.loads(raw)
  (folder/(x['pcm_sha256']+'.json')).write_text(raw,encoding='utf8')
  num+=bool(obj['text'])
  if j%5==0:print(tag,j,num,obj.get('error'),obj['ms'],flush=True)
 assert get('support')=='installedHindi=true'
 report[tag]=dict(n=len(rows),nonempty=num,segments=segments,paced=paced)
 return num
try:
 old=p.pilot
 p.pilot=work/'generated37'
 gen=json.loads((p.pilot/'manifest.json').read_text())
 for k,(seg,pace) in enumerate([(True,False),(False,True),(True,True)]):
  if run('smoke37_'+str(k),gen[:2],seg,pace):
   run('cmd37_pipe',gen,seg,pace)
   p.pilot=old
   run('run37_pipe',sample,seg,pace)
   break
finally:
 print(cmd('uninstall',pkg),flush=True)
 check();report['removed']=True
 (here/'platform.json').write_text(json.dumps(report,indent=2))
