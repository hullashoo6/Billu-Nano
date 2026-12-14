import subprocess as sp, json,pathlib,time
P=pathlib.Path
k=[r'..\.venv\Scripts\kaggle.exe','kernels']
active={}
for m,width in [(10,256),(20,512),(28,728)]:
 d=P('m'+str(m));d.mkdir(exist_ok=True)
 slug='hullashb/billu-sequence-v5-'+str(m)
 meta=dict(id=slug,title='Billu Sequence V5 '+str(m),code_file='run.py',language='python',kernel_type='script',is_private=True,enable_gpu=False,enable_internet=False,dataset_sources=['hullashb/billu-nano-private-context-04'],kernel_sources=[],competition_sources=[])
 (d/'kernel-metadata.json').write_text(json.dumps(meta))
 (d/'run.py').write_text(P('model.py').read_text(encoding='utf8').replace('run(WIDTH)','run('+str(width)+')'),encoding='utf8')
 if not sp.call(k+['push','-p',str(d)]):active[slug]=d
for i in range(110):
 if not active:break
 time.sleep(30)
 for slug,d in list(active.items()):
  r=sp.run(k+['status',slug],capture_output=True,text=True)
  print(r.stdout,r.stderr,flush=True)
  if not r.returncode and any(t in r.stdout.upper() for t in ['COMPLETE','ERROR','CANCELLED']):
   if not sp.call(k+['output',slug,'-p',str(d/'out'),'--force'],stdout=sp.DEVNULL,stderr=sp.DEVNULL):del active[slug]
