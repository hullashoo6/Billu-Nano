from wrap import *
for repo,name,branch in [(a,'Billu-Android','main'),(n,'Billu-Nano','master'),(P.home()/'Billu-Character-Engine','Billu-Character-Engine','master'),(P.home()/'Billu-Voice-Assets','Billu-Voice-Assets','main')]:
 bad=[]
 for line in git(repo,'ls-files','-s').splitlines():
  meta,file=line.split('\t',1)
  if not file.endswith(('.bin','.so','.npz','.onnx','.xz','.fst','.mdl','.aar','.glb','.png','.jpg','.zip','.gz','.webp','.blend','.jar','.dll','.wav','.ogg')):continue
  if (repo/file).exists() and git(repo,'hash-object','--no-filters','--',file)!=meta.split()[1]:bad.append(file)
 print(name,bad,flush=True)
 if bad:
  attr=repo/'.gitattributes'
  append(attr,'\n'.join('*'+ext+' binary' for ext in sorted({P(x).suffix for x in bad})))
  git(repo,'add','--','.gitattributes',*bad)
  git(repo,'add','--renormalize','--',*bad)
  for x in bad:assert git(repo,'hash-object','--no-filters','--',x)==git(repo,'rev-parse',':'+x)
  git(repo,'commit','-m','Preserve byte-exact model binaries across Windows checkouts')
  publish(repo,name,branch)
