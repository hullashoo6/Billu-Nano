import subprocess as sp,time,pathlib
P=pathlib.Path
k=[r'..\.venv\Scripts\kaggle.exe','kernels']
name='hullashb/billu-v6-voice-check'
r=sp.run(k+['push','-p','voicejob'],capture_output=True,text=True)
print(r.stdout,r.stderr,flush=True)
if 'successfully pushed' not in r.stdout+r.stderr:raise SystemExit(1)
for i in range(60):
 time.sleep(20)
 r=sp.run(k+['status',name],capture_output=True,text=True)
 print(r.stdout,r.stderr,flush=True)
 if any(t in r.stdout for t in ['COMPLETE','ERROR','CANCELLED']):
  if not sp.call(k+['output',name,'-p','voiceout','--force'],stdout=sp.DEVNULL):break
