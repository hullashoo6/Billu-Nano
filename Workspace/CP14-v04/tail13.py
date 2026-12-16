from names41 import *
assert os.environ.get('ANDROID_SERIAL')
exec((v/'mobile2.py').read_text().split('for _ in range(120):')[0].replace('from paired import *',''))
assert shell('getprop','ro.product.model')=='SM-M055F'
path=shell('pm','path',pkg).splitlines()[0].removeprefix('package:')
assert shell('sha256sum',path).split()[0]==sha(apk)==json.loads((v/'device.json').read_text())['apk']
rows=json.loads((work/'names41/manifest.json').read_text())
assert len(rows)==30 and get('mode')=='vaani'
def private(s):return shell('run-as',pkg,'sh','-c',"'"+s+"'")

remote=private('sha256sum files/*.pcm')
checks={line.split()[1]:line.split()[0] for line in remote.splitlines()}
assert len(checks)==13 and all(checks['files/'+str(i)+'.pcm']==x['pcm_sha256'] for i,x in enumerate(rows[17:]))
record=dict(device='SM-M055F',apk=sha(apk),recovered=True,restarted_at=17)
for m in ['vosk','vaani']:
 for i,x in enumerate(rows):
  p=work/('names41_'+m)/(x['pcm_sha256']+'.json')
  prior=m=='vosk' or i<17
  fn='saved/'+m+str(i)+'.json' if prior else m+str(i-17)+'.json'
  for _ in range(60):
   s=get(fn)
   if s.startswith('{') and s.endswith('}'):break
   time.sleep(2)
  else:raise RuntimeError(get('stage'))
  data=json.loads(s)
  if p.exists():assert json.loads(p.read_text())==data
  else:p.write_text(json.dumps(data))
  if not prior:print(i,data['ms'],flush=True)
 record[m]=30
(here/'precleanup.json').write_text(json.dumps(record))
assert 'Success' in cmd('uninstall',pkg)
check()
record['removed']=True
(here/'device.json').write_text(json.dumps(record,indent=2))
print('verified cleanup')
