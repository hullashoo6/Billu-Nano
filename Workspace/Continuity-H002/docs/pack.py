from pathlib import Path as P
import zipfile,hashlib,csv,sys
root=P(__file__).resolve().parent
def entries():
 return sorted(p for p in root.rglob('*') if p.is_file() and not p.is_symlink() and p.name!='SHA256SUMS' and not any(t.startswith('.') or t=='__pycache__' for t in p.relative_to(root).parts))
def hashes():
 return ''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n' for p in entries())
if __name__=='__main__':
 f=root/'SHA256SUMS'
 if len(sys.argv)==1:
  if not f.exists() or f.read_text(encoding='utf8')!=hashes():raise SystemExit('Contents changed or manifest missing. Review differences before making a new release.')
  print('Hashes verified',len(entries()))
 else:
  rev=sys.argv[1]
  assert rev.isalnum()
  dest=root.parent/('Billu-Transfer-'+rev+'.zip')
  if dest.exists():raise SystemExit('Choose a new revision')
  f.write_text(hashes(),encoding='utf8')
  with zipfile.ZipFile(dest,'x',8) as z:
   for p in entries()+[f]:z.write(p,p.relative_to(root))
  assert zipfile.ZipFile(dest).testzip() is None
  print(dest)
