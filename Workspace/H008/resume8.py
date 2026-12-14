from pathlib import Path
p=Path('end8.py')
s=p.read_text()
s=s.replace("assert not new.exists() and not archive.exists()","assert not archive.exists() and sha(new/'CURRENT.md')==sha(old/'CURRENT.md') and sha(new/'SESSION-LOG.md')==sha(old/'SESSION-LOG.md')").replace('shutil.copytree(old,new)','').replace(';f.mkdir()','').replace(';d.mkdir()','').replace("361950e..HEAD","b40a261..HEAD").replace("':!app/src/main/jniLibs/*'","':!app/src/main/jniLibs/*',':!app/src/main/assets/billu_v5.bin'")
exec(s)
