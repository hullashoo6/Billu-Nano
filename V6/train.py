import subprocess as sp, json,pathlib,time,sys,shutil
P=pathlib.Path
k=[r'..\.venv\Scripts\kaggle.exe','kernels']
for m,width in [(20,520),(30,780),(40,1040)]:
 d=P('m'+str(m));d.mkdir(exist_ok=True)
 slug='hullashb/billu-sequence-v6-'+str(m)
 meta=dict(id=slug,title='Billu Sequence V6 '+str(m),code_file='run.py',language='python',kernel_type='script',is_private=True,enable_gpu=False,enable_internet=False,dataset_sources=['hullashb/billu-nano-private-context-04'],kernel_sources=[],competition_sources=[])
 (d/'kernel-metadata.json').write_text(json.dumps(meta))
 (d/'run.py').write_text(P('model.py').read_text(encoding='utf8').replace('run(WIDTH)','run('+str(width)+')'),encoding='utf8')
 if not (d/'sent').exists():
  for i in range(90):
   r=sp.run(k+['push','-p',str(d)],capture_output=True,text=True)
   print(r.stdout,r.stderr,flush=True)
   if 'successfully pushed' in r.stdout+r.stderr or (not r.returncode and 'Maximum batch' not in r.stdout+r.stderr):
    (d/'sent').touch();break
   if 'Maximum batch' not in r.stdout+r.stderr:sys.exit(1)
   time.sleep(45)
  else:sys.exit(2)
 for i in range(100):
  time.sleep(30)
  r=sp.run(k+['status',slug],capture_output=True,text=True)
  print(r.stdout,r.stderr,flush=True)
  if 'COMPLETE' in r.stdout:
   if not sp.call(k+['output',slug,'-p',str(d/'out'),'--force'],stdout=sp.DEVNULL):break
  if 'ERROR' in r.stdout or 'CANCELLED' in r.stdout:sys.exit(3)
