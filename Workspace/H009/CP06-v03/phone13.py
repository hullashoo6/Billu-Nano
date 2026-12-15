from data13 import *
import soundfile as sf,numpy as np,io,subprocess as sp,os
a=P.home()/'AndroidStudioProjects/HindiPhoneAssistant'
adb=str(P(os.environ['LOCALAPPDATA'])/'Android/Sdk/platform-tools/adb.exe')
def run(*args,raw=None):
 return sp.check_output([adb,*args],input=raw).decode('utf8').strip()
def shell(*args):return run('shell',*args)
assert shell('getprop','ro.product.model')=='SM-M055F'
assert 'BUILD SUCCESSFUL' in P('build13.log').read_text(encoding='utf16')
for f in [] if P('phone13.log').exists() else ['debug/app-debug.apk','androidTest/debug/app-debug-androidTest.apk']:
 print(run('install','-r',str(a/'app/build/outputs/apk'/f)),flush=True)
def priv(*args):return shell('run-as','app.sahayak',*args)
priv('mkdir','-p','cache/fixture47')
records=[]
seen=set()
for path,ref,n in db.execute("select path,transcription,num_samples from clips order by num_samples,path").fetchall():
 if not ('लक्खा सिंह' in ref or ref.startswith(('यह मुझे समझ','कुतूहल गांव','हज़ारों मील','तरलता के आधार','इसकी सर्वव्यापी'))):continue
 if ref in seen and 'लक्खा सिंह' not in ref:continue
 seen.add(ref)
 data=db.execute('select audio.bytes from clips where path=?',[path]).fetchone()[0]
 wave,sr=sf.read(io.BytesIO(data));assert sr==16000 and wave.ndim==1
 pcm=(np.clip(wave,-1,1)*32767).astype('<i2').tobytes()
 filename='sample%d.pcm'%len(records)
 (tmp/filename).write_bytes(pcm)
 remote='/data/local/tmp/billu47_'+filename
 run('push',str(tmp/filename),remote)
 try:shell('cat '+remote+' | run-as app.sahayak tee cache/fixture47/'+filename+' >/dev/null')
 finally:shell('rm',remote)
 assert priv('toybox','sha256sum','cache/fixture47/'+filename).split()[0]==hashlib.sha256(pcm).hexdigest()
 records.append(dict(file=filename,source=path,ref=ref))
(d/'clips.json').write_text(json.dumps(records,ensure_ascii=False),encoding='utf8')
print('samples',len(records),flush=True)
out=shell('am','instrument','-w','-e','class','app.sahayak.ui.Names47','app.sahayak.test/androidx.test.runner.AndroidJUnitRunner')
print(out[-500:],flush=True)
assert 'OK (1 test)' in out
for r in records:priv('rm','cache/fixture47/'+r['file'])
print(shell('am','start','-W','-n','app.sahayak/.ui.MainActivity'))
