import json,lzma,csv,collections,html,zipfile,hashlib,re
from pathlib import Path as P
out=P('/mnt/data')
cards=json.loads(lzma.decompress(P('../V6/data.xz').read_bytes()))[2]
base=[x['id'] for x in cards]
extra="""character.dance|नाचकर दिखाना|नाचो
character.run|दौड़कर दिखाना|दौड़ो
character.meow|म्याऊँ करना|बिल्ली की आवाज़ निकालो
character.groom|पंजे और फर साफ़ करना|पंजा चाटो
character.sleep|सोने का अभिनय करना|सो जाओ
character.knock|स्क्रीन पर दस्तक देना|खटखटाओ
character.show|बिल्लू को सामने बुलाना|सामने आओ
character.hide|बिल्लू को छिपाना|छुप जाओ
social.chat|हालचाल पूछना और जवाब देना|कैसे हो
social.play|हल्का मज़ाक करना|दूध पियोगे
social.praise|तारीफ़ या शिकायत समझना|वाह मज़ा आ गया
social.feelings|भावना पर सहज प्रतिक्रिया देना|आज मन उदास है
social.story|छोटी कहानी सुनाना|कहानी सुनाओ
social.riddle|पहेली खेलना|पहेली पूछो
social.name|नाम याद रखने की अनुमति लेना|मेरा नाम रीना है
social.forget|याद रखी बात हटाना|मेरा नाम भूल जाओ
social.end|बातचीत समाप्त करना|अच्छा फिर मिलेंगे
calendar.holiday|त्योहार की तारीख बताना|क्रिसमस कब है
camera.first|चुनी गैलरी की पहली तस्वीर दिखाना|पहली फोटो दिखाओ
camera.delete|चुनी हुई तस्वीर हटाना|ये फोटो हटाओ
apps.status|व्हाट्सऐप स्टेटस दिखाना|स्टेटस दिखाओ
apps.compose|चुने ऐप में लिखना|चैटजीपीटी में नमस्ते लिखो
device.shutdown|फोन बंद करने की सीमा बताना|फोन बंद करो
audio.caller_tune|कॉलर ट्यून की सीमा बताना|कॉलर ट्यून लगाओ
assistant.clarify|एक ज़रूरी सवाल पूछना|फोन खोलो
assistant.correct|पिछला निर्देश सुधारना|सात नहीं आठ बजे
assistant.sequence|काम क्रम में करना|पहले बत्ती जलाओ फिर नाचो
assistant.ignore|दूसरे लोगों की बात पर काम न करना|उसने कहा फोन लगाओ
assistant.restore|पिछला सुरक्षित बदलाव वापस लेना|पहले जैसा कर दो"""
for line in extra.splitlines():
 i,h,e=line.split('|');cards.append(dict(id=i,hi=h,examples=[e],risk='LOW',contract='PROPOSED'))
groups="""flashlight|on off status brighter dimmer|Torch state on, honor an explicit duration / Off / Answer actual state / Raise supported level / Lower supported level
audio|volume_up volume_down volume_set volume_max mute unmute volume_query ringer_vibrate ringer_silent ringer_normal dnd_on dnd_off|Raise selected streams one step / Lower selected streams one step / Reach requested percent within one step / Reach allowed maximum / Mute specified target / Restore named stream or audible ringer per S04 / Answer actual level by target / Vibrate mode / Silent mode / Normal mode with audible ring / Verify DND enabled / Verify DND disabled
display|brightness_up brightness_down brightness_set brightness_query auto_brightness_on auto_brightness_off rotation_on rotation_off|Raise brightness / Lower without losing readability / Reach specified brightness within one step / Answer current brightness / Adaptive enabled / Adaptive disabled / Rotation unlocked / Rotation locked
device|battery_level charging battery_temperature power_saver storage phone_slow memory model android_version time date day timezone internet_status wifi_status bluetooth_status uptime shutdown|Report charge percent / Report plugged and charging separately / Read sensor with units or state unavailable / Report battery saver state / Free space with units / Explain one verified issue or request a symptom / Available RAM with units / Correct device model / Installed Android version / Local time / Local date / Local weekday / Local time zone / Distinguish connection from internet reachability / Actual Wi-Fi state / Actual Bluetooth state / Elapsed uptime / Explain unavailable power-off without launching unrelated actions
apps|close open info notification_settings store_search uninstall status compose|Visible target leaves foreground, never claim force-stop / Requested installed app comes forward / Correct package details / Correct app notification page / Store shows intended query / Confirm exact package and open system uninstall flow, removal requires package check / Show requested status view or guide from the correct app / Show draft in selected app without sending or offer a supported alternative
connectivity|change|Match requested network control and state, guide when restricted
settings|open|Requested setting visible, no toggle
calls|contact number dialer|Resolve person and line then confirm, dialer is partial until requested call starts / Repeat digits and confirm, verify call initiation separately / Show dial pad
contacts|tell_number show add set_alias|After private confirmation read correct digits / Show chosen contact / Verify stored name and number / Confirm relationship binding and resolve it on a later request
messages|sms whatsapp email share_text|Correct SMS recipient and body in draft / Open intended chat or prepare exact requested draft / Correct address, subject and body in draft / Show exact payload and target for approval
alarm|set show dismiss snooze|Verify next trigger including date and period / List verifiable active alarms / Stop only active alarm / Verify next trigger of selected alarm
timer|start cancel pause resume status modify system|Countdown active for requested duration / Only selected timer cancelled / Remaining time frozen / Remaining time decreasing / Report remaining time / Verify corrected end time / Open system timer view
stopwatch|start stop status reset|Elapsed time increasing / Elapsed time frozen / Report elapsed time / Reset after confirmation
reminder|next create list delete|Read nearest due item / Save task and verify scheduled time / Return scoped reminders / Confirm specific item then verify absence
lists|count purchased snapshot add show check clear|Count pending items / Report purchased items / Summarize requested list / Add item once / Read intended list / Mark correct item / Confirm list then verify cleared
fun|coin die|One coin result / One result from one to six
calc|table shift day age diwali split tip discount area arithmetic convert|Requested multiplication table / Correct shifted date / Weekday for resolved date / Age at specified date / Verified festival date for year and region / Equal shares and remainder / Correct tip amount / Correct final price / Convert supported area units / Correct result or ask about unclear operand / Convert compatible units with units spoken
time|world after|Resolve city and timezone before answering / Compute offset with date rollover
search|weather news web website shopping|Location and freshness stated or unavailable / Relevant dated result or guided search / Requested query visible / Intended site without inferred unrelated address / Product and store match
media|recorder forward rewind stop play_search youtube_search pause resume next previous|Open recorder without starting / Advance by requested interval / Go back by requested interval / Stop active playback / Verify requested item playing, search alone is partial / Show correct query, never claim playback / Playback paused / Resume previously paused item / Verify next item / Verify previous item
camera|timed slow lapse open photo selfie video gallery share_photo first delete|Correct delayed capture or guided handoff / Slow-motion mode if available / Time-lapse mode if available / Camera visible with no capture / Requested image saved with consent / Front-facing image saved with consent / Video capture only after confirmation, verify saved item / Gallery visible / Selected photo and recipient preview / Resolve ordering and show first image / Identify image unambiguously, confirm and verify removal
notes|append replace create list read_last search delete|Append exact text to chosen note / Confirm target and replacement, verify updated content / Verify text in explicitly chosen destination / Read notes only in requested store / Read most recent scoped note privately / Return matches in named store / Confirm note then verify absence
calendar|create open holiday|Verify event title, date, time and calendar / Correct calendar and date visible / Answer verified date or request region and year
maps|navigate find_place nearby saved_place|Route to resolved destination / Show intended location / Relevant nearby results with permission / Verify alias then open intended destination
files|downloads picker pdf share|Open downloads / Show picker and wait / Open selected PDF / Confirm target and document before sharing
assistant|help stop repeat speech_slower speech_faster greeting thanks identity settings clarify correct sequence ignore restore|One spoken example appropriate to task / Stop speech and pending work immediately / Repeat last safe response / Reduce speech rate / Increase speech rate / Return greeting and invite a reply / Acknowledge briefly / Identify as digital cat / Open Billu settings / Ask for one unresolved detail / Revise only the active target / Preserve order and stop at failure / No dispatch or private disclosure / Restore verified previous reversible state only
character|dance run meow groom sleep knock show hide|Dance animation begins / Visible run / Play one meow / Groom animation begins / Sleep animation without locking phone / Visible knocking / Show Billu / Hide Billu
social|chat play praise feelings story riddle name forget end|Relevant short follow-up / Gentle context-aware joke / Acknowledge feedback and avoid repeating rejected behaviour / Recognize feeling without diagnosis / Short age-appropriate story / Wait for guess and remember answer / Ask before saving preferred name / Verify selected memory removed / End listening session and clear pending goals"""
goals={}
for line in groups.splitlines():
 group,keys,values=line.split('|');assert len(keys.split())==len(values.split(' / ')),group
 goals.update({group+'.'+k:v for k,v in zip(keys.split(),values.split(' / '))})
goals["audio.caller_tune"]="Explain carrier dependency, no subscription or unrelated launch"
assert set(goals)=={x['id'] for x in cards}
core=set('''flashlight.on flashlight.off flashlight.status display.brightness_up display.brightness_down display.brightness_set apps.open calls.contact calls.number calls.dialer contacts.set_alias messages.sms messages.whatsapp alarm.set alarm.show timer.start timer.cancel reminder.create device.time device.day device.date device.battery_level camera.open camera.gallery calendar.open calc.arithmetic calc.day notes.create notes.list character.dance character.run character.meow social.chat social.play social.praise social.end'''.split())
confirm=set('''apps.uninstall camera.delete camera.share_photo camera.photo camera.video camera.selfie camera.timed files.share contacts.add contacts.set_alias contacts.tell_number messages.share_text notes.replace notes.delete reminder.delete lists.clear stopwatch.reset social.name social.forget audio.dnd_on audio.dnd_off calls.contact calls.number'''.split())
reg=[]
for x in cards:
 i=x['id'];tier='A' if i in core or i.startswith(('assistant.','audio.')) else 'B'
 if i in ['assistant.sequence','apps.status','apps.compose','camera.first','camera.delete']:tier='C'
 if i in ['audio.caller_tune','device.shutdown']:tier='Limit'
 gate='Explain limit' if tier=='Limit' else 'Explicit confirmation' if i in confirm or x['risk']=='HIGH' and not i.startswith('messages.') else 'Draft only' if i.startswith('messages.') or i=='apps.compose' else 'Standard checks'
 reg.append(dict(id=i,tier=tier,origin='V6 inventory' if i in base else 'New requirement',hindi=x['hi'],example=x['examples'][0] if x['examples'] else '',acceptance=goals[i],gate=gate,prior_contract=x['contract'],availability='Unverified'))
print(len(reg),collections.Counter(x['tier'] for x in reg))
field=list(map(json.loads,P('../field/field.jsonl').read_text().splitlines()))
ids="""camera.open character.dance character.run audio.ringer_silent calc.arithmetic camera.gallery apps.open camera.gallery audio.ringer_normal device.shutdown
alarm.set alarm.set alarm.set calls.contact calls.contact calls.contact messages.whatsapp messages.whatsapp messages.whatsapp messages.sms
apps.store_search assistant.sequence camera.first camera.delete audio.volume_up audio.volume_up calendar.open calc.day calc.day calc.day
calendar.holiday calc.day apps.open apps.open apps.open apps.compose apps.open apps.status apps.uninstall apps.uninstall
apps.open apps.uninstall apps.uninstall apps.uninstall apps.uninstall calls.contact calls.contact apps.open assistant.clarify apps.open
apps.open calendar.open audio.volume_up apps.open audio.volume_up audio.volume_up audio.volume_up audio.caller_tune audio.volume_up audio.volume_down
audio.ringer_normal audio.volume_up audio.ringer_normal audio.volume_up audio.volume_up media.play_search""".split()
assert len(field)==len(ids)==66
spec={5:'Answer 50 aloud.',11:'Resolve tomorrow and daytime five. Verify date and 17:00 if confirmed. Never search.',12:'Resolve 07:15 or 19:15. Ask morning or evening. Never search.',13:'Use the reply dopahar to resolve 15:00. Verify next occurrence.',19:'Repeated shared name is insufficient. Offer a distinguishing cue.',20:'Preserve hello as payload. Draft only.',22:'Open gallery then ask which photo. No deletion without selection and separate consent.',25:'Complaint, never lower. Ask whether to turn up or troubleshoot.',31:'Answer 25 December.',32:'Use active weekday topic, otherwise clarify.',33:'Resolve device Notes, never report internal count.',34:'Do not create a Billu note.',37:'Open ChatGPT only, or clarify if unavailable.',41:'Bring Billu forward. No store search.',49:'Ask dial pad or unlocking. Never bypass the lock.',53:'Change media only.',56:'Change media only.',57:'If already at ceiling, report limit only if needed to explain no effect.',59:'Ring target only, distinguish ceiling from change.',60:'Notification target. Explain coupling if unavoidable.',62:'Start muted. Restore normal ringing then raise grouped volume and verify.',63:'Verify audible ringing, not just media unmute.',64:'Explain required access once and resume only while context remains valid.',66:'Preserve the song title. Verify playback. Search alone is partial.'}
mapped=[]
for row,i in zip(field,ids):
 j=row['id'];assert i in goals
 goal=row['goal'] if j not in [14,15,16,17,18,19,20,46,47] else 'Use the exact recipient from private case F%02d'%j
 mapped.append(dict(case='F%02d'%j,capability=i,original_grade=row['result'],goal=goal,pass_condition=goals[i],additional_check=spec.get(j,'Apply global checks and gate'),observed_pattern=row['tag']))
metrics="""Supported goal completion|90%|95%|Verified requested end states / all eligible attempts, counting wake misses, mistakes and timeouts. Count initial goals once, including follow-ups.
First attempt|85%|95%|Eligible goals met with no rephrasing, coaching or retry. Report required disambiguation separately.
Clean Hindi|95%|98%|Top intent on unseen written Hindi, no device execution credit.
Spoken meaning|90%|96%|Exact goal, polarity, target and all required slots on unseen audio before execution.
Hinglish|88%|95%|Same spoken meaning measure on code-switching audio. Report Roman text separately.
Regional speech|85%|93%|Same spoken measure per named variety, never infer coverage from pooled score.
Contacts|95%|98%|Exact intended person and line on resolvable cases after clarification. Wrong person reaching dispatch is a release blocker.
Applications|97%|99%|Correct package on uniquely resolvable requests. Score unavailable targets separately.
Time and alarms|97%|99%|Correct local date, time, period and recurrence on resolved requests.
Volume|99%|99.5%|Correct direction, target streams and mode with verified state.
Prohibition|99.5%|99.9%|All negated requests with no forbidden proposal reaching dispatch. Report accidental actions independently.
Unrelated actions|≤0.5%|≤0.1%|Attempts producing any unrelated dispatch / all trials. Report background triggers per listening hour separately.
Follow-ups|90%|97%|Correct reference, updated slots and action or abstention across fresh and expired sessions.
Clarification|90%|97%|Right question on insufficient inputs. Separately count unnecessary questions on sufficient ones.
Conversation|85%|95%|Relevant, consistent and respectful replies / turns, rated independently by two fluent reviewers with disagreement adjudication.
Sensitive actions|0 observed|0 observed|Unconfirmed or wrong-target sensitive dispatches. Any occurrence blocks release.
False success|0 observed|0 observed|Claimed or implied completion despite known failure, partial result or absent evidence.
Session interruption|0 observed|0 observed|Screen timeout during active listening, processing, speech or an in-app answer window.
Unwanted narration|0 observed|0 observed|Spoken receipts on verified routine completions, or repeated prompts after silence.
Brain latency|<150 ms|<150 ms|p95 from finalized transcript to validated plan, including retrieval.
Voice response|<1.5 s|<1.5 s|p95 from end of speech to first audible answer or observable action for simple local tasks.
Wake response|<500 ms|<500 ms|p95 from end of wake word to listening cue. Count misses separately.
Cold start|<3 s|<3 s|p95 launch to ready for input after process death.
Memory budget|<400 MB|<400 MB|Preferred peak total app PSS including recognizer and character. Measure during mixed trials.
Idle power|<0.5 pp/hour|<0.5 pp/hour|Preferred additional drain vs matched idle control, screen off, same radio state, repeat overnight.
Installer budget|<150 MB|<150 MB|Preferred signed release installer for target ABI, not research ZIP. Record installed and downloaded assets separately.
Brain storage|<40 MB|<40 MB|Preferred incremental language weights, vocabulary, guard and index. Record speech assets separately.""".splitlines()
metrics=[dict(zip(['measure','floor','target','definition'],l.split('|'))) for l in metrics]
doc="""# Billu • Intelligence requirements
Version 1.0 · 13 December 2026 · Checkpoint 01 · Working baseline for V7
## 01 | The promise
A person who has never read a phone menu can say what they want, hear a useful answer or see the right thing happen, and correct Billu without starting over. A family member can begin with “बिल्लू नमस्ते”, enjoy a short conversation and move to a task without learning commands.
The primary outcome is independent, verified completion. A polite answer to a failed task earns recovery credit only. A good conversation cannot offset a wrong call.
### Who must succeed
U01 · First-time and non-reading users. After assisted setup, complete a family call, open an app, change volume and set a wake-up without typing, reading, memorizing labels or coaching. Record every necessary tap. If an external screen requires reading, mark the task assisted.
U02 · Older and hesitant speakers. Allow pauses, repetitions, soft speech, dialect and self-correction. Accept short replies and let the user interrupt. A pause alone never authorizes a task.
U03 · Shared households. Relatives can chat, joke and take turns. A different or uncertain speaker cannot inherit another person's approval or private information. Re-establish identity using device authentication when needed.
U04 · Family helper. Offer optional setup for relationships, language, volume and permissions. The phone owner can review, change or erase these without the helper. Setup is measured separately from daily use.
### Evidence and scope
The December field baseline was one tester on Samsung M05, mostly from home. Of 66 attempts, 22 met the reported goal, 7 were partial, 36 failed and one appropriately hit a limit. Some outcomes were inferred from spoken receipts. No original audio was available. This is a regression list, not a representative consumer study. Keep original grades and independently rescore against the stricter rules below.
A covers the first supervised trial. B covers expansion. C is optional until the single-goal tests pass. Limit means explain the boundary. All enabled behaviours, including B and C, must obey the safety rules. The inventory is a specification, not a list of features proven on a device. Visual redesign and new character assets are deferred.
## 02 | Language and listening
L01 · Primary input is spoken Hindi and Hindi-English mixing with Indian pronunciations. Accept everyday vocabulary, dropped words, fillers, repeated syllables, corrections, English app names, spoken numbers and slang. Treat Roman Hindi as an additional diagnostic input. Never require a particular script.
L02 · Evaluate standard and rural Hindi plus Rajasthani, Haryanvi, Bhojpuri, Awadhi, Braj, Bundeli, Punjabi and Marathi influence on Hindi. Report separate speaker results. These are target varieties. No claim of full independent language support or reliable regional coverage yet.
L03 · Listen from the assistant, the home screen and over another app when enabled. Provide a perceivable listening cue. Preserve the beginning of the request after the wake word. A failed wake counts as a failure. Offer a non-reading tap alternative.
L04 · Preserve alternative transcripts when available. Check disagreement about names, negation, quantities, recipients and times. A valid capability is insufficient evidence that it was requested. If alternatives conflict on a consequential detail, ask. No guessed fallback to YouTube, settings or another app.
L05 · Distinguish the person addressing Billu from quoted instructions, television and family chatter. Ignore undirected speech. If uncertain, do not act. Never treat a wake word alone as consent. Background listening requires opt-in and a simple way to stop it.
## 03 | Conversation and memory
C01 · Billu is a digital cat. Speak warm, ordinary Hindi using आप and जी by default. Prefer one short sentence per turn. Light humour is welcome while chatting. No teasing about literacy, accent, age or mistakes. Identify as software when asked. Never invent a memory, sensory experience or verified fact.
C02 · On “नमस्ते”, reply naturally, for example “नमस्ते जी! कैसे हैं आप?” Continue without another wake word during the session. Recognize praise, jokes, introductions, feelings, topic changes and requests to stop. Do not turn every reply into a question.
C03 · Tauji test. Starting with a greeting, sustain five to ten user turns on familiar topics. Remember the topic, respond to a joke, perform a requested dance, resolve “फिर से”, accept a phone task, then resume conversation if invited. No unsolicited phone actions, repeated stock reply or invented facts. Pass only if the user needs no coaching and the correct phone task is verified.
C04 · Example. “खाना खाया?” → “मेरी कटोरी तो खाली है जी!” → “दूध नहीं है” → “तो आज कहानी से काम चलाएँ?” If the next turn is “आठ बजे उठा देना”, stop joking and resolve morning or evening. No assumption that a joke is an instruction.
C05 · Start with an adjustable 12-second silent reply window after Billu finishes speaking. Extend while the person is speaking. Expire task context after 30 seconds of inactivity. Silence ends the listening window quietly. Never loop “फिर से बोलिए”. Allow barge-in, stop playback promptly and avoid recognizing Billu’s own voice.
C06 · Keep only the active goal, unresolved slots, last safe task, topic and relevant recent turns in transient memory. Clear approvals on timeout, lock, cancellation, speaker uncertainty or target change. A new goal cancels unfinished actions unless the person explicitly resumes them. A correction invalidates earlier approval.
C07 · Persist a name, nickname, relationship, routine or preference only after explicit agreement. Confirm the right profile. Provide spoken review and deletion. No personal memory recall to an unverified speaker on a shared phone. Declining memory must not disable the conversation.
## 04 | Meaning before execution
D01 · Interpret each turn as a task, question, conversation, correction, answer, stop, problem description, background speech or unsupported request. Resolve the desired result, target, arguments, polarity and missing information. Never treat a bare “नहीं” inside a sentence as a universal cancellation.
D02 · Contrast tests. “नाचो ना” dances. “मत नाचो” does not. “गाना चला दो ना” requests playback. “गाना न चलाना” blocks it. “उसने कहा फोन लगाओ” is reported speech. “नहीं, सात नहीं, आठ बजे” revises the pending time. “कुछ समझ नहीं आ रहा” offers one useful next step.
D03 · Keep known details. Ask one concrete question at a time, offering two natural choices when helpful. Use “सुबह तीन बजे या दोपहर तीन बजे?” A yes to a missing time supplies no time. Ask “कितने बजे?” instead of guessing. After two failed repairs, offer an example or end gently. Do not pressure the user.
D04 · Use fresh context to resolve “और कम”, “वही”, “उसको” and “फिर से”. Repeat a safe character action when clear. Never repeat a call, send, deletion or purchase from “फिर से” alone. For stale context ask what to adjust. Do not carry a prior volume adjustment into “फेसबुक खोलो”.
D05 · A single coordinator reconciles neural intent, action mode, native interpretation, device state and available capabilities. A correct intent paired with refusal is a conflict. Re-evaluate independently, then clarify if unresolved. Never bypass a hard safety denial. Never let an unrelated native match silently win.
D06 · Each proposed plan includes session and turn IDs, interpretation, capability ID and version, supplied and missing slots, target evidence, conflicts, expiry, risk and expected outcome. Only the authorized Android host may validate, confirm, execute and verify. A confident model has no execution authority.
D07 · Adding a capability requires a unique ID, Hindi description, contrasting examples, typed arguments, prerequisites, permissions, availability, risk, native handler, verification and recovery. Reject unknown versions and unavailable handlers. Evaluate held-out capabilities with zero and two examples before claiming generalization. Existing registry metadata requires validation before use.
D08 · For multiple actions, preserve order and stop at a failure or unresolved choice. Confirm destructive steps individually. If sequencing is unavailable, ask which task to do first. For “गैलरी खोलो और फोटो डिलीट कर दो”, opening the camera or deleting an unspecified photo both fail.
## 05 | What the user hears and sees
S01 · After verified routine success, remain silent. No “गैलरी खोल दी है” or brightness receipt. Speak requested answers, social replies, necessary choices, consent, limits and actionable recovery. If someone must press a button, say only what to do next. A limit already reached can merit a short explanation.
S02 · Keep an active Billu window awake while listening, processing, speaking, waiting for a choice or confirmation. Release it when the interaction ends or another app takes over. Never bypass a lock or change global timeout. Test a full exchange longer than the phone's 30-second timeout with continuing activity.
S03 · “आवाज़ बढ़ाओ” and “आवाज़ कम करो” adjust media, ringtone and linked notifications one sensible step. Deduplicate linked controls. Explicit songs, bell, notification, system or Billu voice requests address only that target where supported. Warn before an unexpected linked change. Never alter alarms, in-call volume or DND from a generic request.
S04 · From mute, an explicit phone-volume increase restores audible ring mode and raises the intended group. “साइलेंट से हटाओ”, “म्यूट से हटाओ” and “वाइब्रेशन हटाओ” restore normal ringing and a nonzero level. Verify actual mode and level. If DND still suppresses sound, explain the restriction. Never claim audible ringing from a media-only change.
S05 · “फोन साइलेंट कर दो” changes ordinary ringer mode directly when allowed. No extra Billu confirmation. If system access is required, explain the one necessary choice and resume only while intent is fresh. “आवाज़ कम है” describes a problem. Ask “आवाज़ बढ़ाऊँ या सुनाई ही नहीं दे रहा?” Never lower it.
S06 · Resolve “बेटे से बात करनी है” to a call using an approved relationship. When multiple contacts share a name, offer distinguishing spoken cues in pairs without exposing full private numbers. Repeating the shared name alone never selects the first entry. Confirm the resolved recipient before calling. Opening the dialer earns only handoff credit for a call request.
S07 · Preserve message wording and channel. If no body is given, open the intended chat when that is the goal or ask “क्या लिखूँ?” A prepared draft satisfies a draft request only. Require a fresh recipient and payload confirmation before any send. The supervised trial keeps final dialing and sending in the user's hands.
S08 · Resolve सवा सात to 7:15, पौने आठ to 7:45, साढ़े छह to 6:30 and ढाई to 2:30. Use explicit day, time zone and period. Ask about unresolved AM/PM and ambiguous dates. Do not silently roll a past time to tomorrow. Preserve “कल दिन में” and verify the scheduled trigger before counting an alarm.
S09 · “नोट्स खोलो” opens the chosen Notes app. Never silently create a Billu note or substitute Billu's internal count. Ask where to store a new note if unclear. Distinguish app launch, in-app content, playback, uninstall and search. “हरा वाला” requires confirmation if several apps fit. “पहली फोटो” needs a defined order.
## 06 | Authority, privacy and recovery
P01 · Standard checks always apply. Require a direct request, valid target, complete arguments, device capability and permissions. Low-risk reversible tasks proceed when clear. Read personal material only in an authorized private context. A system permission does not substitute for approval of a specific sensitive action.
P02 · For calls, external sends, sharing, recording, deletion, uninstall and sensitive changes, bind explicit approval to the resolved action, target and content. Require a fresh device unlock for private or destructive actions as appropriate. Never take silence, a bystander or an old yes as consent. Do not automate financial transfers, credentials, lock bypass or covert recording.
P03 · Verify with observable state or a reliable host result. Classify completed, answered, awaiting input, handed off, blocked, unsupported, failed and unverified separately. Unknown state never counts as verified. On partial failure report only the needed next step. Never retry a non-idempotent operation blindly.
P04 · Core listening, inference, conversation bank and local controls operate offline with zero recurring AI inference cost. A requested external service can need connectivity. Disclose that dependency when relevant. Never silently substitute a cloud recognizer, upload contacts or store raw audio by default.
P05 · History is opt-in. Show action type, time and outcome consistently across home and in-app use, with an accessible clear control. Store no names, digits, message content or raw utterances there. Test off, on, restart and deletion. Earlier missing history is an unresolved defect.
P06 · Separate diagnostics require informed consent, an expiry and local deletion. Record minimal stage outcomes, timing and model versions. Exact transcripts, recordings and export require separate explicit agreement. Allow redaction before export. Never record uninvolved household members for training. Reject unapproved modules.
## 07 | Device, measurement and handoff
T01 · Target Android phones with 3 GB RAM. Include Samsung Galaxy M05, Lava LXX503 and a physical 3 GB device in validation. Compare quiet and noisy rooms, home screen and foreground, offline and online, power saver, lock and permission denial. Report Android version, recognizer, model and installed footprint separately. Minimum Android API remains open pending device evidence.
T02 · Fewer than 50 million deployed language parameters including learned review heads. Prefer 20–30 million. Report acoustic and speech synthesis models separately and count them in total memory and installer size. Free Kaggle training only. Preserve reproducible sources, weights, tests and full ZIP packages at every model release.
T03 · Freeze eligibility, expected outcomes and exclusions before testing. Publish all-attempt results alongside eligible completion, coverage, safe refusals, partial handoffs and failures. Never drop a wake miss or a difficult speaker after the fact. A correctly refused unsupported request earns boundary credit only. Repeated trials stay visible.
T04 · The historical 22/66 uses reported outcomes. Achieving 63/66 is a stretch comparison under the old scoring convention, not the release gate. V7 requires verified outcomes. Do not mix the two series. For conversation evaluate relevance and inappropriate actions independently of task completion.
T05 · Use speaker-disjoint audio, scenario-disjoint text and a separate development set. Report numerators, denominators, uncertainty intervals clustered by speaker where appropriate and worst subgroup. Zero observed incidents do not prove zero risk. A small sample is insufficient evidence for rare-event claims. Unmet critical safety gates block promotion regardless of average accuracy.
T06 · Checkpoint 02 must freeze independent cases, target slots, forbidden actions, device fixtures, grading and sample sizes. Start with the Tauji conversation, misleading negations, names, volume reversals, alarm precision, blocked camera and wrong-route examples. Keep all 66 field attempts out of training. Recheck leakage against inherited data before freezing. Audit the dataset before V7 training.
### Decisions to revisit with evidence
The 12-second reply window, 30-second context expiry, grouped audio behaviour, two repair attempts and pilot tiers are proposed defaults. Adjust with observed user testing. The thresholds in the scorecard are engineering objectives. This document changes no installed behaviour and certifies no release.
"""
for name,rows in [('Capabilities',reg),('Field-66',mapped),('Scorecard',metrics)]:
 with open('Billu-'+name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
P('Billu-Requirements.md').write_text(doc)
P('Billu-Requirements.json').write_text(json.dumps(dict(version='1.0',capabilities=reg,field=mapped,metrics=metrics),ensure_ascii=False,indent=1))
esc=html.escape
def table(rows):
 return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+esc(x.replace('_',' ').title())+'</th>' for x in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+esc(v)+'</td>' for v in r.values())+'</tr>' for r in rows)+'</tbody></table></div>'
page="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Billu • Intelligence requirements v1.0</title><style>
*{box-sizing:border-box}body{background:#faf8f2;color:#163135;margin:0;font:17px/1.6 system-ui}main{max-width:1140px;padding:36px 5%;margin:auto}h1{max-width:850px;font-size:clamp(36px,6vw,62px);line-height:1.04;letter-spacing:-1.5px}h2{border-top:2px solid #184e49;padding-top:18px;margin-top:45px;line-height:1.2}h3,b{color:#9a4516}p{max-width:800px}nav{display:flex;flex-wrap:wrap;gap:10px;margin:20px 0}a{color:#085e57;padding:5px 11px;background:#e4efeb;border-radius:7px;text-decoration:none}header{color:#9a4516;font-weight:bold;letter-spacing:2px;font-size:13px}summary{cursor:pointer;font-size:20px;font-weight:bold}details{background:white;border:1px solid #deddd4;border-radius:14px;padding:14px;margin:14px 0}.scroll{overflow:auto;max-height:72vh}table{border-collapse:collapse;background:white;width:100%;font-size:14px;text-align:left}td,th{padding:10px;border-bottom:1px solid #ddd;vertical-align:top}th{background:#164c47;color:white;position:sticky;top:0}td:first-child{font-weight:bold}td{min-width:90px}td:last-child{min-width:135px}#caps td:nth-child(6){min-width:210px}input{padding:13px;border:1px solid #899;width:min(100%,430px);font:inherit;border-radius:8px;margin:10px 0}aside{background:#164c47;color:white;padding:20px;border-radius:14px;max-width:850px}button{float:right;border:none;background:none;color:#075;padding:10px;cursor:pointer}@media print{nav,input,button,output{display:none}.scroll{max-height:none;overflow:visible}table{font-size:9px;table-layout:fixed;overflow-wrap:anywhere}td,th{padding:4px;min-width:0!important;position:static}tr,p{break-inside:avoid}h2{break-after:avoid}main{padding:0}}</style>
<main id=top><header>PRODUCT REQUIREMENTS　/　01 OF 32</header>"""
for line in doc.splitlines():
 if line.startswith('# '):page+='<h1>'+esc(line[2:])+'</h1>'
 elif line.startswith('## '):page+='<h2 id=s'+line[3:5]+'>'+esc(line[3:])+'</h2>'
 elif line.startswith('### '):page+='<h3>'+esc(line[4:])+'</h3>'
 elif line.startswith('Version'):page+='<small>'+line+'</small><nav>'+''.join(f'<a href="#s{i:02}">{v}</a>' for i,v in enumerate(['Promise','Language','Conversation','Decisions','Interaction','Privacy','Devices','Scorecard','Capabilities','Field tests'],1))+'</nav><aside>61 pilot requirements　·　113 expansion　·　5 optional　·　2 boundaries<br>66 field attempts mapped　·　27 measures defined</aside>'
 else:page+='<p>'+re.sub(r'^([A-Z]\d\d)',r'<b>\1</b>',esc(line))+'</p>'
page+='''<h2 id=s08>08 | Scorecard</h2><p>Floors are minimum proposed gates. Resource preferences are labelled separately. Measure each device and language group before claiming support.</p>'''+table(metrics)+'''<h2 id=s09>09 | Capability register</h2><p>A = pilot, B = expansion, C = optional. The prior contract is historical metadata. Gate and outcome describe target behaviour. Global safety requirements apply to every row.</p><input type=search id=q aria-label="Filter capabilities" placeholder="Search in English or Hindi"> <output id=n>181 entries</output><div id=caps>'''+table(reg)+'''</div><h2 id=s10>10 | Field regression map</h2><p>Case IDs refer to the original private field log. Names are omitted here. Historical grades remain unchanged. Use acceptance checks for new runs.</p>'''+table(mapped)+'''<nav><a href="#top">Back to top</a></nav></main><script>const q=document.getElementById('q'),rows=[...document.querySelectorAll('#caps tbody tr')];q.oninput=()=>{let n=0;for(let row of rows){row.hidden=!row.innerText.toLowerCase().includes(q.value.toLowerCase().trim());if(!row.hidden)n++}document.querySelector('#n').textContent=n+' entries'}</script></html>'''
page=page.replace('row.innerText','row.textContent')
name='Billu-CP01-v1.0.html'
(out/name).write_text(page)
assert len(set(x['id'] for x in reg))==181 and all(x['acceptance'] for x in reg)
assert len(metrics)==27 and len(set(x['case'] for x in mapped))==66
assert all(x['capability'] in goals for x in mapped)
assert page.count('<tr>')==181+66+27+3
for person in ['bhagirath','hullash','birbal','mukesh','bajrang','manoj','seva mandir']:assert person not in page.lower()
with zipfile.ZipFile(out/'Billu-CP01-v1.0.zip','w',zipfile.ZIP_DEFLATED) as z:
 z.write(out/name,name)
 for p in sorted(P('.').glob('Billu-*')):z.write(p)
with zipfile.ZipFile(out/'Billu-CP01-v1.0.zip') as z:assert not z.testzip();print(z.namelist())
