import subprocess as sp,time,pathlib,json
P=pathlib.Path
k=[r'..\.venv\Scripts\kaggle.exe','kernels']
for name in ['m20','m28']:
 d=P(name)
 slug=json.loads((d/'kernel-metadata.json').read_text())['id']
 for i in range(65):
  r=sp.run(k+['push','-p',name],text=True,capture_output=True)
  s=r.stdout+r.stderr
  if 'successfully pushed' in s:print(s,flush=True);break
  if 'Maximum batch CPU session' not in s:raise RuntimeError(s)
  time.sleep(50)
 else:raise TimeoutError()
 for i in range(90):
  time.sleep(35)
  r=sp.run(k+['status',slug],capture_output=True,text=True)
  print(r.stdout,flush=True)
  if not r.returncode and any(t in r.stdout.upper() for t in ['COMPLETE','ERROR','CANCELLED']):
   if not sp.call(k+['output',slug,'-p',str(d/'out'),'--force'],stdout=sp.DEVNULL,stderr=sp.DEVNULL):break
