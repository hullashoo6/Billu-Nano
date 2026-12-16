from pathlib import Path as P
import sys,os,hashlib,subprocess as sp,json,time,statistics,math,wave,tarfile,tempfile,io
import sentencepiece as sm
here=P(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'CP12-v04'))
from paired import sample,wav,home,sha,work
from score import words,metrics
sdk=home/'AppData/Local/Android/Sdk'
adb=sdk/'platform-tools/adb.exe'
pr=work/'probe39';pkg='org.billu.sra39'
apk=next((pr/'build/outputs/apk/debug').glob('*.apk'))
def cmd(*args,timeout=180):
 return sp.check_output([adb,'-s',serial,*args],timeout=timeout).decode(errors='replace').strip()
def sh(*args):return cmd('shell',*args)
def get(name):
 return sp.run([adb,'-s',serial,'exec-out','run-as',pkg,'cat','files/'+name],capture_output=True,timeout=15).stdout.decode(errors='replace').strip()
def removed():return pkg not in sh('pm','list','packages',pkg)
label=sys.argv[1]
target={'samsung':'SM-M055F','lava':'LAVA LXX503'}[label]
for line in sp.check_output([adb,'devices']).decode().splitlines()[1:]:
 if line.endswith('\tdevice'):
  serial=line.split()[0]
  if sh('getprop','ro.product.model')==target:break
else:raise RuntimeError('device unavailable')
assert removed() and 'mMode=MODE_NORMAL' in sh('dumpsys','audio')
perm=sp.check_output([sdk/'build-tools/36.0.0/aapt.exe','dump','permissions',apk]).decode()
assert pkg in perm and 'INTERNET' not in perm and 'RECORD_AUDIO' not in perm
tok=sm.SentencePieceProcessor(model_file=str(work/'sra/tokenizer.model'))
gen=work/'generated37'
rows=json.loads((gen/'manifest.json').read_text())+sample
folder=work/('results39_'+label);folder.mkdir(exist_ok=True)
result=dict(device=target,api=sh('getprop','ro.build.version.sdk'),apk=sha(apk),groups={})
assert 'Success' in cmd('install','-t',apk)
try:
 sh('run-as',pkg,'mkdir','-p','files')
 for f in [pr/'filters.bin',work/'sra/encoder.onnx',work/'sra/decoder_joint.onnx']:
  print('copy',f.name,flush=True)
  with tempfile.TemporaryFile() as src:
   with tarfile.open(fileobj=src,mode='w',format=tarfile.USTAR_FORMAT) as ar:ar.add(f,arcname='files/'+f.name)
   src.seek(0)
   sp.run([adb,'-s',serial,'exec-in','run-as',pkg,'tar','-xf','-'],stdin=src,check=True,timeout=350)
  assert sh('run-as',pkg,'sha256sum','files/'+f.name).split()[0]==sha(f)
 buf=io.BytesIO()
 with tarfile.open(fileobj=buf,mode='w',format=tarfile.USTAR_FORMAT) as ar:
  for i,x in enumerate(rows):
   with wave.open(str(gen/(x['pcm_sha256']+'.wav') if i<30 else wav(x)),'rb') as w:data=w.readframes(w.getnframes())
   assert hashlib.sha256(data).hexdigest()==x['pcm_sha256']
   info=tarfile.TarInfo('files/'+str(i)+'.pcm');info.size=len(data);ar.addfile(info,io.BytesIO(data))
 sp.run([adb,'-s',serial,'exec-in','run-as',pkg,'tar','-xf','-'],input=buf.getvalue(),check=True)
 assert 'mMode=MODE_NORMAL' in sh('dumpsys','audio')
 sh('run-as',pkg,'touch','files/ready')
 sh('input','keyevent','KEYCODE_WAKEUP')
 print(sh('am','start','-W','-n',pkg+'/.Main')[:120],flush=True)
 obs=[]
 for i,x in enumerate(rows):
  end=time.monotonic()+100
  while time.monotonic()<end:
   raw=get(str(i)+'.json')
   if raw.startswith('{') and raw.endswith('}'):break
   fail=get('failure')
   if fail and 'No such file' not in fail:raise RuntimeError(fail[:300])
   if time.monotonic()+90<end and pkg not in sh('ps','-A'):raise RuntimeError('process stopped '+get('stage'))
   time.sleep(.65)
  else:raise TimeoutError(get('stage'))
  y=json.loads(raw);hyp=tok.decode(y['ids'])
  (folder/(x['pcm_sha256']+'.json')).write_text(raw)
  desk=json.loads((work/'sra'/(x['pcm_sha256']+'.json')).read_text())['text']
  m=metrics(words(x['transcript']),words(hyp));m.update(ms=y['ms'],pss=y['pss'],same=int(words(desk)==words(hyp)),lost=int('मत' in words(x['transcript']) and 'मत' not in words(hyp)))
  obs.append(m)
  if i%5==0:print(i,y['ms'],flush=True)
  if i in [29,59]:
   g=obs[-30:]
   def total(k):return sum(x[k] for x in g)
   result['groups']['generated' if i==29 else 'archive']=dict(n=len(g),words=total('ref_words'),edits=total('word_edits'),wer=round(100*total('word_edits')/total('ref_words'),2),median_ms=statistics.median(x['ms'] for x in g),p95_ms=sorted(x['ms'] for x in g)[28],sampled_max_pss_kib=max(x['pss'] for x in g),same=total('same'),exact=total('exact'),missing_mat=total('lost'))
   print(result,flush=True)
 result['load_ms']=int(get('load'))
finally:
 print(cmd('uninstall',pkg));result['removed']=removed()
 (here/(label+'.json')).write_text(json.dumps(result,indent=2))
