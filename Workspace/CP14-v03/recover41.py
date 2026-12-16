from names41 import *
assert os.environ.get('ANDROID_SERIAL')
exec((v/'mobile2.py').read_text().split('for _ in range(120):')[0].replace('from paired import *',''))
assert shell('getprop','ro.product.model')=='SM-M055F'
path=shell('pm','path',pkg).splitlines()[0].removeprefix('package:')
assert shell('sha256sum',path).split()[0]==sha(apk)==json.loads((v/'device.json').read_text())['apk']
rows=json.loads((work/'names41/manifest.json').read_text())
assert len(rows)==30 and get('mode')=='vaani'
remote=shell('run-as',pkg,'sh','-c',"'sha256sum files/*.pcm'")
checks={line.split()[1]:line.split()[0] for line in remote.splitlines()}
assert all(checks['files/'+str(i)+'.pcm']==x['pcm_sha256'] for i,x in enumerate(rows))
record=dict(device='SM-M055F',apk=sha(apk),recovered=True)
print(get('stage'),flush=True)
for m in ('vosk','vaani'):
 for i,x in enumerate(rows):
  p=work/('names41_'+m)/(x['pcm_sha256']+'.json')
  for _ in range(42):
   s=get(m+str(i)+'.json')
   if s.startswith('{') and s.endswith('}'):break
   if get('failure'):raise RuntimeError(get('failure'))
   time.sleep(2)
  else:raise RuntimeError(get('stage'))
  data=json.loads(s)
  if p.exists():assert json.loads(p.read_text())==data
  else:p.write_text(json.dumps(data))
  if i%5==0:print(m,i,flush=True)
 record[m]=30
assert 'Success' in cmd('uninstall',pkg)
check()
record['removed']=True
(here/'device.json').write_text(json.dumps(record,indent=2))
print('verified cleanup')
