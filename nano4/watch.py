import subprocess as sp,time,pathlib as pl
k=[r'..\.venv\Scripts\kaggle.exe','kernels']
id='hullashb/billu-nano-context-04'
for i in range(120):
 r=sp.run(k+['status',id],capture_output=True,text=True)
 s=r.stdout+r.stderr
 print(s,flush=True)
 if not r.returncode and any(t in s.upper() for t in ('COMPLETE','ERROR','CANCELLED')):
  sp.run(k+['output',id,'-p','out','--force'])
  break
 time.sleep(35)
