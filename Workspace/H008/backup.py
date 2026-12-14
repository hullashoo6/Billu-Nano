from pathlib import Path as P
import subprocess as sp, re, json,sys,os,hashlib
a=P.home()/'AndroidStudioProjects/HindiPhoneAssistant'
n=P.home()/'Billu-Nano'
def run(p,*cmd):return sp.check_output(cmd,cwd=p,encoding='utf8').strip()
def git(p,*args):return run(p,'git',*args)
secret=re.compile(rb'AIza[\w-]{35}|gh[pousr]_[a-zA-Z0-9]{30,}|github_pat_\w{20,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY|sk-[a-zA-Z0-9_-]{30,}|(?i:(?:password|access_token|api_key|kaggle_key)\s*[:=]\s*["\x27][\w-]{12,})')
def check(p):
 alerts=[]
 paths=git(p,'rev-list','--objects','HEAD').splitlines()
 for line in paths:
  sha,_,name=line.partition(' ')
  if not name:continue
  if re.search(r'(?i)(\.wav$|\.m4a$|\.jks$|\.keystore$|\.pem$|\.env$|local.properties$|credentials|private.field|/recordings/)',name):alerts.append(name)
 proc=sp.Popen(['git','cat-file','--batch'],cwd=p,stdin=sp.PIPE,stdout=sp.PIPE)
 for line in paths:
  key=line.split()[0]
  proc.stdin.write((key+'\n').encode());proc.stdin.flush()
  _,kind,size=proc.stdout.readline().split()
  raw=proc.stdout.read(int(size));proc.stdout.read(1)
  if int(size)>100000000 or secret.search(raw):alerts.append(line)
 proc.stdin.close();proc.wait()
 print(p.name,len(paths),'alerts',alerts[:10],flush=True)
 return not alerts
if __name__=='__main__':
 for p in [a,n]:
  if p==a:git(p,'add','--','app/build.gradle.kts','app/src/main','app/src/androidTest','app/src/test','docs/HANDOFF.md')
  else:
   files=git(n,'ls-files','--others','--exclude-standard').splitlines()
   keep=[x for x in files if x.endswith(('.py','.kt','.java','.js','.md','.html','.cpp','.h','.ipynb','.css')) and not re.search(r'(?i)field|private|recording|/engine/|/original/|/before/|whisper-android|H008|/vosk|/kernel/|/build/|/classes/|snapshot|/voiceout|/dex/',x) and (n/x).is_file() and (n/x).stat().st_size<2000000 and not secret.search((n/x).read_bytes())]
   print(len(keep),'additional source files')
   if keep:git(n,'add','--',*keep)
  if git(p,'diff','--cached','--name-only'):git(p,'commit','-m','Preserve pre-H008 Billu implementation and experiment sources')
  if check(p):P(p.name+'.ok').write_text(git(p,'rev-parse','HEAD'))
