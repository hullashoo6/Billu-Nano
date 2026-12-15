from base14 import *
put(src/'COMPANION.md',"# CP048 | Billu's conversational role | 15 December 2026\n\nBillu is a conversational tomcat with phone abilities. Treat small talk, attentive listening, expressions, playful movement, corrections and device tasks as distinct success paths. Let users speak naturally. Keep the offline first-use experience. Never count a friendly reply as a completed phone action. Never silently translate an uncertain social request into a phone action. Do not sit the ginger cat down.\n\n## Retrospective requirements for every future session\n\n01 Product. Accept Hindi, Hinglish, colloquial requests and speech errors. Ordinary social turns and direct tricks must reach the companion before a low-confidence goal classifier can discard them. Respect pending turns, mimic, negation and stop. Enlarge Billu without clipping paws or ears.\n02 Benchmarks. Keep generated, authored and independent human speech separate. Include greetings, emotional responses, question and follow-up pairs, stories, riddles, dance, running, requests for media and ringing volume, hearing problems, quieter requests, notification exclusions and bystanders. Keep test phrases and families out of training.\n03 Acceptance. Score transcript, interpretation, spoken reply, visible motion and actual device readback separately. Log failed-to-understand turns divided by all eligible turns per speaker. Count repeated generic replies and accidental actions. Any unintended device mutation is a defect. Never use a partial transcript to act.\n04 Diagnostics. Distinguish no voice, failed recognition, contradictory readings, model rejection, action blocked and animation interruption. Do not retain personal recordings by default. Keep personal or raw contact material out of Git.\n05 Audit. Recheck existing checkpoints and candidate data for social turns wrongly labeled UNKNOWN, NO_ACTION or phone commands. Preserve the older benchmark for comparison. Flag unresolved context explicitly.\n06–11 Data. Keep source license, speaker consent, locale, topic, alternate wording, answer variety, conversation history, gesture, target state, exclusions and split group. Imported text stays in review. Use independent speakers and keep closely related turns in one split.\n12–20 Speech and brain. Compare complete assisted conversations and actions across recognizers and models. Test misheard short words and conflicting alternatives. Prefer a clarification over inventing a name or action.\n21–32 Android and acceptance. Increasing ordinary volume or reporting phone sound or ringtone inaudible means maximize media, ring, voice call, alarm and system controls, excluding notifications. Honor explicit lower/set levels and a refusal to increase. Report device limits. Verify on separate and linked audio hardware. Include visible animation in the wake popup and home screen, real multi-turn speech, warmth and fallback rate in release evaluation.\n\nThis addendum does not close the earlier work. Next collect unfamiliar speakers' everyday conversations with consent. Compare fallback rates on the same recordings before and after. Validate quieter, notification, linked-volume, Bluetooth, pending and background cases. Keep contact selection on hold.")
changes=['app/build.gradle.kts']+['app/src/main/java/app/sahayak/'+s+'.kt' for s in ['capabilities/CommandExecutor','capabilities/DeviceControls','character/BilluFilamentView','speech/VoskHindi','ui/AssistantViewModel','ui/Home','ui/QuickAssistActivity','ui/BilluDialogue']]+['app/src/test/java/app/sahayak/ui/Companion48Test.kt','app/src/androidTest/java/app/sahayak/ui/Companion48Device.kt']
tests=[ET.parse(p).getroot() for p in (a/'app/build/test-results/testDebugUnitTest').glob('TEST*.xml')]
passed=sum(int(x.get('tests')) for x in tests)
assert passed>=43 and all(x.get('errors')==x.get('failures')==x.get('skipped')=='0' for x in tests)
assert 'BUILD SUCCESSFUL' in textlog('build14c.log') and 'OK (2 tests)' in read(q/'tests14.txt')
apk=a/'app/build/outputs/apk/debug/app-debug.apk'
assert sha(apk) in textlog('device14c.log')
def measure(path):
 r=[x for x in csv.reader(read(q/path).splitlines(),delimiter='\t') if x]
 assert len(r)==18
 return [sum(x[2]==x[-1] for x in r[start:end]) for start,end in [(0,6),(6,10),(10,14),(14,18)]]
first=measure('first-voice48.tsv');second=measure('voice48.tsv')
lv=read(q/'levels48.txt')
assert 'complete=true' in lv and 'result=[15, 15, 7, 15, 15, 10]' in lv
note=f"""## CP048 | 15 December 2026

Billu is a conversational tomcat with phone abilities. Common conversational turns and direct dance and run requests get a separate route on ordinary non-pending turns. Short context expires after 45 seconds. Local authored vocabulary includes {len(forms)} forms across 30 topics. No model retraining. Keep automatic contact selection disabled.
Volume-up and max requests now target media, ringtone, voice call, alarm and system, with notification exclusion and readback. One Lava physical test reached the requested levels and restored the original settings. Linked controls and other phones require separate validation.
{passed} JVM tests and two instrumented tests passed on the corresponding private build. Generated speech route counts in order volume /6, tricks /4, social /4 and control cases /4 were {first} then {second}. Control cases score route classification only. Reused development phrases, no human recognition rate implied. Main character stage 94 to 126 dp, quick view 64 to 84 dp. Revised lighting, posture and motion. No commercial release."""
for f in changes:assert not secret.search((a/f).read_bytes())
if __name__=='__main__':
 print(note,flush=True)
 assert git(public,'remote','get-url','origin')=='https://github.com/hullashoo6/Billu.git'
 if '## CP048' not in read(public/'STATUS.md'):
  assert not git(public,'status','--porcelain')
  for f in changes:
   if (public/f).exists():assert read(public/f).strip()==git(a,'show','HEAD:'+f),f
  git(public,'switch','-c','cp048-companion')
  for f in changes:
   (public/f).parent.mkdir(parents=True,exist_ok=True)
   shutil.copy2(a/f,public/f)
  append(public/'STATUS.md',note)
  append(public/'AGENTS.md','Treat conversation, character behavior, recognition and device outcome as distinct acceptance checks. Review COMPANION.md and preserve previous versions, evidence and handoff instructions. Document improvement opportunities.')
  put(public/'COMPANION.md',read(src/'COMPANION.md'))
  git(public,'add','--',*changes,'STATUS.md','AGENTS.md','COMPANION.md')
  git(public,'diff','--cached','--check')
  git(public,'commit','-m','Route conversational Hindi, dance and running before model fallback and verify volume changes')
  git(public,'switch','main')
  git(public,'merge','--ff-only','cp048-companion')
 git(public,'-c','credential.helper=','-c','credential.helper=!gh auth git-credential','push','origin','main')
 assert git(public,'-c','credential.helper=','ls-remote','origin','refs/heads/main').split()[0]==git(public,'rev-parse','HEAD')
 print('verified public',git(public,'rev-parse','HEAD'),flush=True)
 if '## CP048' not in read(a/'docs/HANDOFF.md'):
  assert not git(a,'diff','--cached','--name-only')
  append(a/'docs/HANDOFF.md',note)
  put(a/'docs/COMPANION.md',read(src/'COMPANION.md'))
  git(a,'add','--',*changes,'docs/HANDOFF.md','docs/COMPANION.md')
  git(a,'diff','--cached','--check')
  git(a,'commit','-m','CP048 add companion routing, stream verification, stage and regression tests')
 publish(a,'Billu-Android','main')
