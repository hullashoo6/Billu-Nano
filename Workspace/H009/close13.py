from base13 import *
def info(file):return textlog(file) if P(file).exists() else ''
logs=info('repeat13.log')+info('retrylava.log')
assert 'model verified 0c177e83f592' in logs and 'finished regional' in logs
assert loadj('Lava/clips')==loadj('clips')
assert [x['row'] for x in loadj('Lava/regional')]==loadj('selection')['regional_rows']
measurements=[('Android JVM',passed,passed),('Family classification development',72,72),('V5 classifier',39,45),('MuRIL retrieval',mu,45),('Qwen prompted teacher',teacher,45),('Lava recovery boot 35',1,1),('Lava clean automatic model download',1,1)]
summary=[]
for label,dev in [('Samsung',''),('Lava','Lava/')]:
 for key in ['clips','regional']:
  v=loadj(dev+key+'-metrics')
  summary.append(label+' '+key+' synthetic exact /8 Vosk, Vaani '+str(v['synthetic_hits'])+'. Word edits '+str(v['errors'])+' / '+str(v['words'])+' on '+str(v['clips'])+' clips.')
  for i,method in enumerate(v['order']):
   measurements.append((label+' '+method+' generated names '+key,v['synthetic_hits'][i],8))
   measurements.append((label+' '+method+' word edits '+key,v['errors'][i],v['words']))
human=next(s for s in logs.splitlines() if 'name in human speech' in s)
summary.append('Two human clips of the same name, each pair in Vosk then Vaani order. Samsung [[1,0],[1,1]]. Lava '+human)
for name in ['regional.json','clips.json','names13.tsv','regional-metrics.json','clips-metrics.json']:
 f=src/'Lava'/name
 if name=='regional.json':
  local=b/'17 External resources/CP06-v03-local/Lava-regional.json'
  shutil.copy2(f,local)
 else:shutil.copy2(f,src/('lava-'+name))
put(src/'automatic-download.txt','\n'.join(x for x in logs.splitlines() if x.startswith(('Lava CP047','stage ','model verified','finished '))))
report="""## H013 | 15 December 2026 | CP047 on Lava and Samsung | CP06 partial

On Lava the H009 recovery fixture stopped after 204789753 bytes at boot 34. Before removing the old install, read verified boot 35, checked the pinned SHA256 of the final 206820806-byte model and ran Recovery46 verification successfully. This demonstrates recovery after a physical reboot. It does not quantify bytes retransmitted. Failed upgrades remain injected tests only. Then removed the Lava test and app packages, installed CP047 fresh, launched successfully and observed the normal app transfer from empty storage to verified digest without USB model staging. APK SHA256 """+sha(apk)+""". Automation did not change microphone permissions. Check microphone and wake setup interactively after reinstall. Samsung CP047 was an in-place install. Public source 27c04de. Only private evidence and original source were committed to private repositories.

38 JVM tests passed. Kotlin provisional family classification 72/72, including all 11 old Python misses. First run failed on regional terms, corrected before delivery. Echo only, no new contact selection. Clarify ambiguous roles even where the template expects a label. Voice operation with live follow-up remains open. No model training or release.
CP06 collection includes 100 Hindi-containing conversations with 319 turn pairs, seven local FLEURS WAV samples and a separate evaluation of ten unfamiliar Bhojpuri benchmark expressions across three districts. No reliable unique speaker count. No training clearance. See 06/v03/REPRODUCE.md, source licenses and local assets. Exclude raw speech and private dialogue from Git.
On 45 text diagnostics V5 head 39, V5 cosine 37, MiniLM 33, MuRIL cosine 27 and Qwen teacher constrained prompt 16. Retain V5. The first polling window expired while bytes were still arriving. The extended wait verified the file without resetting the download. Open defects include regional recognition errors, unstable names, weak teacher prompt performance, untested pending corrections and no independent live family acceptance.
"""+'\n'.join(summary)+"""
Next collect consented fictional correction commands, check silent cancellations and false contact proposals, test name confusion across speakers and leave contact automation off. Independent CP05 review and freeze still required. Carry forward all permanent rules. ZIP excludes binaries, external raw resources, test environments and model weights."""
put(src/'README.md',report)
put(spot/'TESTS.md',report)
print(report[-1050:],flush=True)
assert not git(a,'diff','--cached','--name-only')
if '## H013' not in read(a/'docs/HANDOFF.md'):
 append(a/'docs/HANDOFF.md',report)
 git(a,'add','--',*changes,'docs/HANDOFF.md')
 git(a,'commit','-m','CP047 integrate read-only family repair, paired ASR and Lava recovery results')
publish(a,'Billu-Android','main')
base=old
old=h/'H012'
new=h/'H013'
archive=h/'Billu-Transfer-H013.zip'
assert not new.exists() and not archive.exists()
print(run(old,sys.executable,'pack.py'))
for file in src.iterdir():
 if file.is_file():assert not secret.search(file.read_bytes()),file
target=b/'17 External resources/CP06-v03'
target.mkdir(parents=True,exist_ok=True)
for file in src.iterdir():
 if file.is_file():
  shutil.copy2(file,target/file.name)
  assert sha(file)==sha(target/file.name)
assert not git(n,'diff','--cached','--name-only')
git(q,'add','-f','--',*[str(file.relative_to(q)) for file in src.iterdir() if file.is_file()],'base13.py','bundle13.py','close13.py')
git(q,'commit','-m','Record CP06 teacher, family, name and regional speech comparisons on two devices')
publish(n,'Billu-Nano','master')
s=read(q/'close12.py')
s=s[s.index('state=[]'):].replace('H012','H013').replace('06/v02','06/v03').replace('close12.py','close13.py').replace('2026-12-14','2026-12-15')
s=s[:s.index('summary=')]+"""summary=report+'\\n'+'\\n'.join(state)+'\\n'
"""+s[s.index('shutil.copytree(old,new)'):]
s=s.replace('shutil.copytree(src,new/', 'shutil.copytree(target,new/').replace('06/v03/hi-train.jsonl','06/v03/comparison.csv')
s=s[:s.index(" if r[0].startswith('06.")]+""" if r[0].startswith(('04.','05.','06.','12.','13.','25.','31.')):r[-1]+=' | H013 06/v03 '+('CP05 review pending' if r[0].startswith('05.') else 'CP047 family read-only, Lava recovery verified, source and speech audit partial')
"""+s[s.index('assert len({r[0]'):]
s=s[:s.index(' for task,x,y in')]+""" for task,x,y in measurements"""+s[s.index(':csv.writer(fp).writerow(['):]
exec(compile(s,'pack13','exec'))
