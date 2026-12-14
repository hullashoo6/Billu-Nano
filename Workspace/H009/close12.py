from final9 import *
base=old
old=h/'H011'
new=h/'H012'
archive=h/'Billu-Transfer-H012.zip'
assert not new.exists() and not archive.exists()
print(run(old,sys.executable,'pack.py'))
src=q/'CP06-v02'
put(src/'README.md',"## CP06 v0.2 | 14 December 2026 | private research\n\nMASSIVE Hindi training text. Copyright Amazon.com, Inc. or its affiliates. Credit Amazon Science, FitzGerald et al., MASSIVE, and the original SLURP text by Bastianelli et al. Amazon notice https://github.com/alexa/massive/blob/main/NOTICE.md and SLURP https://github.com/pswietojanski/slurp. Source https://huggingface.co/datasets/AmazonScience/massive/blob/c5a3e1060891642996c20cd710b8e707f3fbff32/hi-IN/train/0000.parquet . CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ permits commercial adaptations and sharing subject to attribution, license link, retained notices and stated changes. Carry this paragraph with exports. No endorsement. Source digest in download12.py. H011 MASSIVE hold lifted only for this scoped text research collection. Other holds remain. Screen for personal information and inspect label fit before model use. No row authorizes an action.\n\nChanges: selected hi-IN train only, decoded label names, retained original utterance and ID, omitted worker and slot metadata, added execute=false. hi-train.jsonl has 11514 unique source IDs across 60 intents. 182 alarm_set, 78 alarm_remove and 130 alarm_query. Removal of an existing alarm is different from withdrawing an unfinished request. No development or test split used. family-review.jsonl is a separate original synthetic proposal. Four styles x six roles x three operations. Do not promote role assumptions such as kin titles without local review. Keep entire template groups together across splits.\n\nIntent diagnostic correct of 9 each, in order V5 learned head / V5 embedding nearest / multilingual MiniLM quantized nearest.\nHindi 8/6/9. Eastern-style 7/6/5. Northwestern-style 8/7/6. Roman 9/9/4. Mixed 7/9/9. Total 39/37/33 of 45. Classifier unrestricted. Retrieval uses cosine against the same nine prototypes, one per class. No exact whitespace/case/NFC matches against CP05 candidate or MASSIVE for those 45. Potential historical exposure and template similarities remain. Retain V5. No device latency or production accuracy claims.\n\nDevelopment checks only. 30 guard examples (one overlaps prior collections). Four ambiguous keys among 27 Roman probes for 16 fictional names. Unknown or ambiguous names must ask. No phonetic equivalence assumed. Schwa deletion background https://aclanthology.org/W17-7502/ . Test with consented speakers, confusion pairs and ASR outputs before considering automatic suggestions. No contacts, audio, calls, device implementation, training or execution. No test is independent after rule tuning.\n\nReproduce from Billu-Nano/Workspace/H009. Copy scripts from CP06-v02 into a clean equivalent working directory with review-candidate.jsonl and relative ../../V5. Python 3.12 with duckdb 2.0.1, numpy 2.5.5, onnxruntime 1.32.0 and tokenizers 0.23.3. Run download12.py, run12.py, names12.py, expand12.py then regional12.py. Encoder revision and integrity checks in download12.py. Encoder weights, environment, V5 and raw parquet excluded from handoff. Brain SHA256 7cb00656d25b73cdb0bdc3d44e8dbe7bb42a5e8e3a017f6fd7172d2a8dd48ecf. See results.csv for raw predictions and transfer.csv for initial guard results. Next test independently authored multi-turn corrections, dialect ambiguity and real spoken names. Keep CP06 partial.\n\nInitial guard matched 18/72 and asked 54 times. Regional prototype matched 61/72 with 11 asks, including unresolved Roman phrases. Both matched 30/30 development checks. No wrong target in this constrained template set. Treat as regression coverage only. The initial Roman frame overlapped CP05, so it was replaced and the full overlap check passed. Keep all proposals non-executing.")
report=read(src/'README.md')
assert len(read(src/'hi-train.jsonl').splitlines())==11514 and len(read(src/'family-review.jsonl').splitlines())==72
assert 'correct\x27: 61' in run(q,sys.executable,'-B','regional12.py')
for file in src.iterdir():assert file.is_file() and not secret.search(file.read_bytes()),file
target=b/'17 External resources/CP06-v02'
if not target.exists():shutil.copytree(src,target)
for file in src.iterdir():assert sha(file)==sha(target/file.name)
assert not git(n,'diff','--cached','--name-only')
git(q,'add','-f','--','CP06-v02','close12.py')
git(q,'commit','-m','Collect attributed Hindi training text and compare V5 with MiniLM in CP06')
publish(n,'Billu-Nano','master')
state=[]
for repo in [a,n,public,P.home()/'Billu-Character-Engine',P.home()/'Billu-Voice-Assets']:
 branch=git(repo,'branch','--show-current')
 head=git(repo,'rev-parse','HEAD')
 assert head==git(repo,'rev-parse','origin/'+branch)
 state.append(repo.name+' '+branch+' '+head+' tracked changes '+str(len(git(repo,'status','--porcelain','-uno').splitlines()))+' untracked '+str(len(git(repo,'ls-files','--others','--exclude-standard').splitlines())))
summary='# H012 | 14 December 2026 | CP06 collection and diagnostics, partial\n'+report+'\nCP05 review and freeze remain pending. No model or app change. Preserve all closeout and automatic delivery rules. H010 cleanup removed temporary NDK 27.2.12479018 and CMake 3.22.1, reinstall for native builds. Previous evidence follows.\n'+'\n'.join(state)
shutil.copytree(old,new)
shutil.copytree(src,new/'06/v02')
put(new/'STATUS.txt','\n'.join(state))
for p in [new/'CURRENT.md',new/'Billu-Handoff.md']:put(p,summary+'\n\n'+read(p))
append(new/'SESSION-LOG.md',summary)
rows=list(csv.reader(read(new/'TRACKER.csv').splitlines()))
for r in rows[1:]:
 if r[0].startswith('06.'):r[-1]+=' | H012 06/v02 '+{'06.1':'resource gaps and original contrast cases, audio and dialect review open','06.2':'V5 vs MiniLM prototype comparison, teacher still open','06.3':'MASSIVE CC BY 4.0 attribution and training split pinned, other holds unchanged'}[r[0]]
assert len({r[0][:2] for r in rows[1:]})==32
with (new/'TRACKER.csv').open('w',encoding='utf-8-sig',newline='') as fp:csv.writer(fp).writerows(rows)
print(run(new,sys.executable,'pack.py','H012'))
with tempfile.TemporaryDirectory() as tmp:
 zipfile.ZipFile(archive).extractall(tmp)
 verify=run(tmp,sys.executable,'pack.py')
 for name in ['CURRENT.md','TRACKER.csv','06/v02/hi-train.jsonl','06/v02/README.md','RESUME.txt','STANDING-RULES.md']:assert sha(P(tmp)/name)==sha(new/name)
receipt='H012 Billu-Transfer-H012.zip '+verify+' SHA256 '+sha(archive)
put(h/'H012-verification.txt',receipt)
put(h/'CURRENT.md',receipt+'\n'+summary+'\n'+read(h/'CURRENT.md'))
append(b/'05 Decisions/LOG.md',summary)
reg=b/'06 Experiments/REGISTER.csv'
with reg.open('a',encoding='utf8',newline='') as fp:
 for task,x,y in [('V5 head',39,45),('V5 cosine',37,45),('MiniLM cosine',33,45),('family original',18,72),('family adjusted',61,72),('guard fixtures',30,30),('name ambiguity checks',4,4)]:csv.writer(fp).writerow(['2026-12-14','CP06','H012',task,x,y,'H012/06/v02'])
start=b/'00 START HERE.txt'
shutil.copy2(start,h/'START-before-H012.txt')
put(start,receipt+'\nRead 03 Handoffs/H012 CURRENT.md, Billu-Handoff.md, TRACKER.csv, STANDING-RULES.md, RESUME.txt, 01/Automatic-model-delivery.md and 06/v02. CP06 partial. Keep prior instructions.\n'+read(start))
for p in [start,h/'CURRENT.md',reg,b/'05 Decisions/LOG.md',new/'SESSION-LOG.md',new/'TRACKER.csv',h/'H012-verification.txt']:assert 'H012' in read(p)
print(receipt,flush=True)

delta=q/'H012-delta.zip'
with zipfile.ZipFile(delta,'w',zipfile.ZIP_DEFLATED) as z:
 for file in new.rglob('*'):
  if file.is_file():
   rel=file.relative_to(new)
   if not (base/rel).exists() or sha(base/rel)!=sha(file):z.write(file,rel.as_posix())
with tempfile.TemporaryDirectory() as tmp:
 shutil.copytree(base,tmp,dirs_exist_ok=True)
 zipfile.ZipFile(delta).extractall(tmp)
 assert run(tmp,sys.executable,'pack.py')==verify
append(q/'RESTORE.md','H012: extract H008 cleanly and overlay H012-delta.zip directly. Run python pack.py. Binary zip preserves line endings. '+receipt+' Delta SHA256 '+sha(delta))
git(q,'add','-f','--','H012-delta.zip','RESTORE.md','close12.py')
git(q,'commit','-m','Verify portable H012 source audit against H008 base')
publish(n,'Billu-Nano','master')
append(h/'H012-verification.txt','Private archive delta '+git(n,'rev-parse','HEAD'))
