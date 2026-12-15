from final9 import *
src=q/'CP06-v05'
src.mkdir(exist_ok=True)
apk=a/'app/build/outputs/apk/debug/app-debug.apk'
assert sha(apk) in textlog('device15.log') and 'BUILD SUCCESSFUL' in textlog('build15.log')
tests=[ET.parse(p).getroot() for p in (a/'app/build/test-results/testDebugUnitTest').glob('TEST*.xml')]
passed=sum(int(x.get('tests')) for x in tests)
assert passed==49 and all(x.get('errors')==x.get('failures')==x.get('skipped')=='0' for x in tests)
put(src/'tests.json',json.dumps({x.get('name'):x.get('tests') for x in tests}))
changes=['app/build.gradle.kts','app/src/test/java/app/sahayak/ui/ConversationTest.kt']+['app/src/main/java/app/sahayak/'+x+'.kt' for x in ['ui/AssistantViewModel','ui/Conversation','character/BilluFilamentView']]
note="""## CP049 | 15 December 2026 | CP06 partial
Local dialogue state composes replies using up to three preferences, a correction, mood and cause across short exchanges. Two minutes of inactivity ends recall. Forget clears these slots only, not existing transcript history. Keep pending tasks and mimic separate. No model training. Regional greetings and moods, Hinglish, three rotating jokes, listening and recovery replies are limited authored coverage. Ginger rig uses coordinated gaze, attentive ears, chest and idle jaw offsets, reduced ambient light and stronger rim on existing fur. No new mesh or fur asset. Test continuous motion and sustained frame time.
49 app JVM tests passed including six conversation tests. Compare live speech separately. BilluTurnCount debug events final, asr_miss and route_fallback contain labels only and miss some failure modes. No human fallback improvement claim.
"""
for path in changes:assert not secret.search((a/path).read_bytes())
for repo,label in [(public,'Billu'),(a,'Billu-Android')]:
 status=repo/('STATUS.md' if repo==public else 'docs/HANDOFF.md')
 if '## CP049' not in read(status):
  assert not git(repo,'diff','--cached','--name-only')
  if repo==public:
   assert not git(repo,'status','--porcelain')
   for path in changes:
    if (repo/path).exists():assert read(repo/path).strip()==git(a,'show','HEAD:'+path),path
   for path in changes:shutil.copy2(a/path,repo/path)
  append(status,note.strip())
  git(repo,'add','--',*changes,status.relative_to(repo).as_posix())
  git(repo,'diff','--cached','--check')
  git(repo,'commit','-m','CP049 compose short conversational turns and animate coordinated gaze and breathing')
 if repo==public:
  assert git(repo,'remote','get-url','origin')=='https://github.com/hullashoo6/Billu.git'
  git(repo,'-c','credential.helper=','-c','credential.helper=!gh auth git-credential','push','origin','main')
  assert git(repo,'-c','credential.helper=','ls-remote','origin','refs/heads/main').split()[0]==git(repo,'rev-parse','HEAD')
  print('verified public',git(repo,'rev-parse','HEAD'))
 else:publish(repo,label,'main')
for path in changes:assert read(a/path)==read(public/path)
spot=b/'15 Diagnostics/CP049'
spot.mkdir(parents=True,exist_ok=True)
shutil.copy2(apk,spot/'Billu-CP049.apk')
assert sha(spot/'Billu-CP049.apk')==sha(apk)
report=note+read(q/'review15.txt')+"""
Lava CP049 in-place install and package SHA verified. Prior CP048 retained in diagnostics. APK SHA256 """+sha(apk)+"""
Reproduce with Android Studio JBR and gradlew --offline --console=plain --max-workers=2 -PlavaCompact=true :app:testDebugUnitTest :app:assembleDebug. For typed checks use an idle, unlocked Lava only and submit each turn separately. The earlier UI automation raced focus and app input. A retry began during a phone call, so future automation must check call state before touching UI. No automated caller interaction intended. Keep contact selection disabled.
Record one anonymous row per eligible complete utterance, with consent and one speaker code per person. Use identical prompts across versions, no diagnostic audio by default. Count missing or wrong outcomes including generic fallback once per eligible utterance. Report wrong actions separately. Exclude aborted tests and bystanders. Missing ground truth is unscored. Independent speaker acceptance pending. No private transcripts, screen captures or personal details in Git.
"""
policy=read(h/'H014/01/COMPANION.md')+'\n'+note
put(src/'README.md',report)
put(spot/'RESULTS.md',report)
put(src/'speech.csv','speaker_code,version,pair,eligible,outcome\n')
put(src/'score.py',"""import csv,collections,sys
groups=collections.defaultdict(collections.Counter)
seen=set()
for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')):
 if r['eligible']!='1':continue
 key=(r['speaker_code'],r['version'])
 pair=(*key,r['pair'])
 assert all(pair) and pair not in seen
 seen.add(pair)
 outcome=r['outcome']
 assert outcome in ['correct','fallback','wrong','missed','wrong_action']
 groups[key][outcome]+=1
if not groups:print('No scored turns')
for key,c in groups.items():
 n=sum(c.values())
 print(key,n-c['correct'],n,round(100*(1-c['correct']/n),2),dict(c))
""")
assert run(src,sys.executable,'score.py','speech.csv')=='No scored turns'
for sub in ['01 Requirements','02 Benchmarks','04 Release rules','16 Audit']:put(b/sub/'CP049-Conversation.md',report)
for file in src.iterdir():assert not secret.search(file.read_bytes())
target=b/'17 External resources/CP06-v05'
shutil.copytree(src,target,dirs_exist_ok=True)
git(q,'add','-f','--','CP06-v05','seal15.py')
if git(n,'diff','--cached','--name-only'):git(q,'commit','-m','Record CP049 verification, speech scoring protocol and limitations')
publish(n,'Billu-Nano','master')
s=read(q/'seal14.py')
s=s[s.index('base=old'):].replace('H014','H015').replace('H013','H014').replace('CP048','CP049').replace('06/v04','06/v05').replace('seal14.py','seal15.py')
s=s[:s.index('experiments=')]+"experiments=[('Android JVM',passed,passed),('Conversation JVM subset',6,6)]\n"+s[s.index("with reg.open"):]
s=s.replace('06/v05/authored.jsonl','06/v05/tests.json')
if (h/'H015').exists():
 base=old
 new=h/'H015'
 archive=h/'Billu-Transfer-H015.zip'
 summary=read(new/'CURRENT.md').split('# H014')[0]
 s=s[s.index('with tempfile.TemporaryDirectory()'):]
exec(s)
