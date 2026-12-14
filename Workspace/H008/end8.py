from wrap import *
import io
old=h/'H007'
new=h/'H008'
archive=h/'Billu-Transfer-H008.zip'
assert not new.exists() and not archive.exists()
print(run(old,sys.executable,'pack.py'))
paths=[(a,'Billu-Android','main'),(n,'Billu-Nano','master'),(P.home()/'Billu-Character-Engine','Billu-Character-Engine','master'),(P.home()/'Billu-Voice-Assets','Billu-Voice-Assets','main')]
commits=[]
for repo,name,branch in paths:
 head=git(repo,'rev-parse','HEAD')
 assert git(repo,'rev-parse','origin/'+branch)==head
 assert git(repo,'log','-1','--format=%ae')=='hullashoo6@gmail.com'
 assert not git(repo,'diff','--name-only') and not git(repo,'diff','--cached','--name-only')
 commits.append(f'{name} {branch} {head}')
print(commits,flush=True)
assert git(n,'ls-files','Workspace/H008/candidate.jsonl.xz')
assert sha(dest/'CP045c.apk') in read(P('change.md'))
assert json.loads(read(P('history.json')))['V6']['rows']==132317
assert json.loads(read(P('instinct.json')))['rows']==7168
assert 'final 0c177e83f5924fcf9e94e729038314e1ba80e3e750ada5d379e977d79cd1ba74' in P('restart.py.log').read_text(encoding='utf16')
header='# H008 | 14 December 2026 | CP04 and CP05 partial | CP045c on Lava'
audit="""Historical dataset reproduction completed for available snapshots. E01/E02 are the earliest recovered experiments, provisional V1/V2 mapping per CHANGELOG, not independently signed release IDs. Training rows 268, 467, V3 4879 (embedded fit.json), V4 107497, V5 108578, V6 132317. V5 improve changes labels/modes and adds 1081 rows. V6 reconstructs the same base plus improve and seeded expand adding 23739 beyond V5. V6 is not the CP03 candidate. Six quantized brains archived. Compare history.json, lineage.json and instinct.json. CP03 v1.2 has 116430 rows including 7168 instinct_synthetic from 58 families, 5781 normalized strings. Source labels alone do not prove rights or independent review. Never mix evaluation into training.
V5 bench 20000 rows, 19992 normalized strings, 8 repeated pairs with different playback states. Retain all 16. Owner field index counts 66 only, no private trials copied. No normalized exact intersection with exposed CP02 or the tested V4 to V6 and candidate vs bench pattern rules. This does not clear semantic leakage. Candidate 11 labels below 20 rows, largest 9864. No duplicate IDs or empty texts. 1877 candidate groups under limited alias and politeness rules, one mixed label group. Review 98182edcc6a8b901 (ज़रा बैठ जाओ, NO_ACTION) versus c22252b61b6033e8 (बैठ जाओ, SIT). Do not automatically relabel. Missing 16/17 selected literal Hindi probes including बेटे से बात करनी है, बत्ती जला दो and अवाज कम कर. Some appear in older versions or as aliases. Missing literal strings are not proof of failure. Add human-reviewed contrasts for indirect speech, negation, deletion, family ambiguity, ASR and corrections. These probes are now exposed.
Reproduce with Python 3.11+ in Billu-Nano/Workspace/H008. Restore indexed desktop sources first. Run python -B historical.py then python -B lineage.py then python -B review.py. Uses audited local model preparation code, no training. Use candidate.jsonl.xz once, LZMA, original SHA256 50057666f8925da7fbb04ab968c16406331e016e22259d25e6bf0d0b05099dda. NFKC, case fold, punctuation and nukta removal. Vocabulary counts differ from H007 normalization. Different templates, unobserved dialogue and slot correctness need independent review. Earlier failed reader path and duplicate clock tests were corrected. No benchmark promotion."""
ops="""CP045b owner confirmed 20 December 2026 Sunday, 7+5=12 and 100% charging, 3/3 reported correct. Two Vaani selections, 6609 and 4678 ms. No per-turn engine assignment. CP044 owner said today Monday (same day confound), arithmetic missed, battery correct. Different date and parser. CP045b generated audio on Lava, Vosk 2/4 and Vaani 3/4 through allowlisted read-only Android handlers. Not a controlled live comparison. CP045c uses selective second pass. Synthetic run 3/4, both dates recovered, addition bypassed decoder in 1 ms after Vosk, battery abstention. Additional date passes 6509 and 5374 ms. Retest live. Vaani is not a universal replacement, remains debug only. See 04/v05. 35/35 app unit tests and latest Android probe passed. Earlier version b had 34 tests.
Automatic recovery evidence. Desktop Java interrupted real range request after a seeded prefix at 196742188 bytes. New JVM resumed and final hash matched. Lava native missing file forced fallback and persisted marker suppressed retry in another guard instance. Not tested across actual Android process death, reboot, metered network loss, crash loop, or full upgraded pack rollback. Existing Vosk retained. Do not publish or promote. Permanent mobile-first H006 delivery and quality rules remain.
GitHub private hullashoo6 backups verified. Source, quantized models and selected datasets saved. Excludes sensitive and private data, signing material, raw speech, reproducible build outputs, some downloaded assets, full training checkpoints, local APKs and some historical archives. Keep originals. Reclaim 3204156009 verified duplicate bytes (VaaniQA copy and unpacked full Vosk) plus 1109351687 Android build bytes. Unzip Workspace/CP04v3/vosk-model-hi-0.22.zip to its parent before full Vosk desktop tests. Temporary NDK and CMake added in this session were removed. Reinstall versions per Android tools/vaani/README.md only for native rebuild. Previous CP044 and CP045b saved on Desktop. No destructive reset. No new brain release.
Next run live CP045c same-goal alternating trials, measuring median and p95, memory and battery. Fix selective fallback and unresolved date/battery delays. Continue CP05 independent review of mixed labels, unsupported everyday expressions, slot accuracy and provenance. Keep CP02, CP03, CP04, CP05 open. Read STANDING-RULES.md, RESUME.txt, original roadmap, live desktop index and delivery rules at every start. Update and verify all records before every final reply and report opportunities to improve."""
summary=header+'\n\n'+ops+'\n\n'+audit+'\n\n'+'\n'.join(commits)+'\n'
shutil.copytree(old,new)
f=new/'05/v02';f.mkdir()
d=new/'04/v05';d.mkdir()
for name in 'historical.py lineage.py review.py coverage.csv clusters.csv benchmark-review.csv history.json lineage.json instinct.json'.split():shutil.copy2(name,f/name)
for name in 'native.py bridge.cpp CMakeLists.txt restart.py backup.py tests.json paired.txt selective.txt storage.json change.md'.split():shutil.copy2(name,d/name)
shutil.copy2(a/'tools/vaani/README.md',d/'BUILD.md')
put(d/'README.md',ops)
put(f/'README.md',audit)
put(d/'source.patch',git(a,'diff','361950e..HEAD','--','app',':!app/src/main/jniLibs/*')+'\n')
put(new/'STATUS.txt','\n'.join(commits)+'\nTracked edits and staging clean before packaging. Untracked files remain local. See original PC git status -suall. No general deletion approval for unique files.\n'+'\n'.join(name+' '+str(len(git(repo,'ls-files','--others','--exclude-standard').splitlines()))+' untracked paths' for repo,name,_ in paths))
for p in [*f.iterdir(),*d.iterdir(),new/'STATUS.txt']:
 assert p.stat().st_size<5000000 and not secret.search(p.read_bytes()),p
for p in [new/'CURRENT.md',new/'Billu-Handoff.md']:
 put(p,summary+'\n## Previous revision\n'+read(p))
append(new/'SESSION-LOG.md',summary)
rows=list(csv.reader(read(new/'TRACKER.csv').splitlines()))
for row in rows[1:]:
 if row[0].startswith(('04.','05.','12.','13.','25.')) or row[0]=='01.H006':
  row[-1]+=' | H008 '+('05/v02 reproducible historical audit, independent semantic and provenance review open' if row[0].startswith('05.') else '04/v05 CP045c Lava, selective Vaani, synthetic comparison and limited recovery only')
with (new/'TRACKER.csv').open('w',encoding='utf-8-sig',newline='') as fp:csv.writer(fp).writerows(rows)
assert len({x[0][:2] for x in rows[1:]})==32
for name in ['RESUME.txt','STANDING-RULES.md','01/Automatic-model-delivery.md']:assert sha(new/name)==sha(old/name)
print(run(new,sys.executable,'pack.py','H008'))
with tempfile.TemporaryDirectory() as t:
 zipfile.ZipFile(archive).extractall(t)
 verified=run(t,sys.executable,'pack.py')
 for name in ['TRACKER.csv','CURRENT.md','Billu-Handoff.md','04/v05/paired.txt','05/v02/history.json','STANDING-RULES.md','RESUME.txt']:
  assert sha(P(t)/name)==sha(new/name)
print(verified)
receipt='H008 verified Billu-Transfer-H008.zip | '+verified+' | SHA256 '+sha(archive)
put(h/'H008-verification.txt',receipt)
shutil.copytree(f,b/'16 Audit/CP05-v0.2')
shutil.copytree(d,dest,dirs_exist_ok=True)
put(h/'CURRENT.md',receipt+'\n'+summary+'\n'+read(h/'CURRENT.md'))
append(b/'05 Decisions/LOG.md',summary)
reg=b/'06 Experiments/REGISTER.csv'
with reg.open('a',encoding='utf8',newline='') as fp:
 writer=csv.writer(fp)
 for name,x,y in [('CP045b owner reported hybrid',3,3),('CP045b synthetic Vosk',2,4),('CP045b synthetic Vaani',3,4),('CP045c synthetic selective',3,4),('CP045c JVM',35,35),('Candidate literal gaps',16,17)]:
  writer.writerow(['2026-12-14','V5','H008',name,x,y,'H008/05/v02' if 'gaps' in name else 'H008/04/v05'])
start=b/'00 START HERE.txt'
shutil.copy2(start,h/'START-before-H008.txt')
put(start,receipt+'\n'+header+'\nRead 03 Handoffs/H008/CURRENT.md, Billu-Handoff.md, TRACKER.csv, STANDING-RULES.md, 01/Automatic-model-delivery.md, 04/v05 and 05/v02. Preserve all rules and follow 00 GPT PROMPT.txt. Previous history follows.\n'+read(start))
for p in [start,h/'CURRENT.md',reg,b/'05 Decisions/LOG.md',new/'SESSION-LOG.md',new/'TRACKER.csv',h/'H008-verification.txt']:assert 'H008' in read(p)
print(receipt,flush=True)
