# Append-only project history
- CP01 v1.1 defined requirements and the Android access audit. CP02 v0.4 produced a development benchmark and speech collection plan.
- CP03 v1.0 audited the 107,497-row revision. Windows commit 5608ddd. CP03 v1.1 reached 105,188 rows, 602 social and zero null routes. Windows commit 1430ab7. A binding can be clarification or policy. No new executable skill is implied.
- CP03 v1.2 added 10,000 synthetic social turns plus 1,242 task turns. Separate source snapshot db009bc, not a verified Windows commit. H001 collected the roadmap, tracker, supporting releases and return procedure. Baseline readers smoke-tested on one Hindi torch request each.
- Never infer file state from a summary. On return compare local HEAD, changes, current handoff, manifests and session ancestry. Keep competing changes side by side until reconciled.

## Copy for each future session
Revision and parent • date and account alias • requested goal • verified inputs and versions • changes by path • results with denominators and device • failures and limitations • decisions and rationale • git status and commit or bundle • open risks by priority • next executable step • desktop sync evidence • downloadable artifacts • improvement opportunities.

## H002 • 14 December 2026
Reconciled v1.1 with the v1.2 source and checksum. Restored the 32-stage tracker, benchmark details, model readers and checkpoint closeout process. No product gate advanced. Priority improvement is a tested acceptance scorer. Desktop commit reference is recorded in the live CURRENT.md.

14 December 2026 | H002 | Git 9b572f1 | Desktop restoration and verified CP03 v1.2 build. Next original CP03 scoring contract. CP02 human validation open.

# H003 • 14 December 2026 | Parent H002
Ajit chose original Checkpoint 04. Engineering build complete, physical signoff pending. No phone was attached to ADB. Nothing installed. No training. Android working tree started on e604f6a with V5 changes. CP04 patch and test evidence are in 04. Source snapshot reference 36c76ce. Read 04/README.md before tests.

Next step is a data-preserving device check with authorized Samsung or Lava and an isolated profile. Confirm app identity and permissions. Use mock trials to verify saved history off/on, cold popup, restart and clear, debug opt-in, export redaction and expiry. Pair observed end states with the exported report. No raw audio capture added. Do not exercise delete-all on a personal profile. Unobserved wake misses, ASR meaning, actual device outcomes, slot correctness and interruption recovery need external evidence. Improve automated coverage with instrumentation tests. CP02 human validation and original CP03 acceptance contract remain open. Latest text is still CP03-v1.2 under historical dataset filenames. Do not assume a clean Android tree or replace prior work.

# CP04 v0.1 • build evidence • 14 December 2026
- Windows Android project based on e604f6a plus prior uncommitted V5 integration. Debug build only, no model or production release. Gradle --offline :app:testDebugUnitTest :app:assembleDebug :engine:test :app:lintDebug succeeded in 2m37s. Some tasks reused previous outputs. XML totals 66 tests, no failures, errors or skips. Seven new JVM controls cover consent, local-only speech, expiry, revocation, event cap and concurrent IDs.
- Android lint completed with 0 errors, 73 warnings and 2 hints. Debug APK 317785906 bytes. SHA256 39c3eb6a1775480d9cfc8e6cc62818eff31f391e6afd6eeab8923ed087208fbe. Still above preferred signed installer budget. No attached ADB device. No install or live outcome measurements.
- Offline checks cover 24 synthetic classification controls, three malformed inputs, four fixture outcomes and temporary SQLite schema, newest-first, retention, restart and deletion checks. These are not Android instrumentation results.
- Priority next checks are saved history from home and after restart, explicit consent revocation, wake and ASR failures, callback interruption and actual final state. The UI cannot infer an unheard request. Use independent observations and the private worksheet. Review shared-phone consent and offline storage selection before field deployment.

# H004 | 14 December 2026 | CP04 partial
Lava LXX503 ARM64 updated in place to 0.1.0-v1-nano5-20m-cp042. APK verified by device hash. Cold launch 1873 ms. V5 unchanged 19,670,977 parameters. Debug installer 170,280,326 bytes vs 317,785,906. ARM64 filter and compressed native libraries. Retains offline recogniser and voice. 150 MB target open. Installer size excludes installed data and extracted libraries.
SHA256 a6cf670192ffc097446c02d0ee66aec3745417fd2d6c1df7191c2f44a47d99e3

First real-device model run 325/400 raw intent matches across 11 mapped goals. Median 60.13 ms, p95 63.32 ms. No speech, argument, safety or execution credit. See lava.tsv and cases.tsv. Debug app JVM suite 17 tests. Nine diagnostic fixture checks. Additional isolated device probe passed with 200 note and history cycles, reopening, retention and clear. This does not verify voice-to-history wiring. No personal audio collected. Separate opt-in debug recording allows a six-second repetition for manual local export. Never infer consent from diagnostics.

Matched desktop replay on 12 CP03 Hindi clips, 339 reference words. Vosk small hi 0.22 205 edits (60.47%). Whisper tiny Q5_1 345 edits (101.77%). Same PCM hashes. Script mismatch matters, including Roman output on one inspected Whisper clip. Keep Vosk for now. No mobile recognition or task success estimate. Do not train on evaluation cases.

Next run supervised consent and interruption tests, home wake to saved history off/on and redacted export on an isolated profile. Pair observed outcomes and separately consented WAVs with intent references. Test contact, alarm, uninstall and app-open confusions with synthetic targets and no external effects. Benchmark a stronger Hindi recogniser and test a smaller voice model for intelligibility before changing distribution. Prior CP02 human validation and CP03 acceptance remain open. See 04/v02/README.md. Desktop APK and evidence in 15 Diagnostics/CP04-v0.2. Transfer archive excludes APK, engines, raw audio and full Android checkout.

Workspace master scoped snapshot ad0c390. Android main e604f6a working changes retained.
M app/build.gradle.kts
 M app/src/main/java/app/sahayak/data/AssistantDatabase.kt
 M app/src/main/java/app/sahayak/speech/WakeWordService.kt
 M app/src/main/java/app/sahayak/ui/AssistantViewModel.kt
 M app/src/main/java/app/sahayak/ui/Home.kt
 M app/src/main/java/app/sahayak/ui/Screens.kt
 M docs/HANDOFF.md
?? app/src/androidTest/assets/
?? app/src/androidTest/java/app/sahayak/ui/
?? app/src/main/assets/billu_v5.bin
?? app/src/main/java/app/sahayak/ui/NanoV5.java
?? app/src/main/java/app/sahayak/ui/Panels.kt
?? app/src/main/java/app/sahayak/ui/SamplePanel.kt
?? app/src/main/java/app/sahayak/ui/Trace.kt
?? app/src/test/java/app/sahayak/ui/


# H005 | 14 December 2026 | CP04 partial
Lava LXX503 updated in place to 0.1.0-v1-nano5-20m-cp043c. V5 unchanged. SHA256 8b9c029fa11d9e43ef1dd08f295f734f2f8570ccbdab2490a4ebd71172d37929. Launch verified. Split QA APK 107140896 bytes plus identical 63145178 byte offline ONNX pack. Combined first installation exceeds 150 MB. Pack hash matched CP042 and real synthesis produced nonzero PCM. No subjective voice rating. Prior CP042, CP043 and CP043b retained. Use 04/v03/README.md. Do not install the APK alone on a clean device.

400 repeat diagnostic cases. Raw 325 correct, 75 wrong. Projected guard 334 matches, 32 holds, 34 wrong. Wrong call proposals 23 to 0. First guard version held too many requests, 319 matches. Refined call phrasing and alarm and deletion checks. See result.log for timing. Six guard assertions and disposable database tests passed. Simulated routing excludes actual dispatch, observer and ASR. Do not claim zero risk. Re-evaluate with independently collected speech, including compound and pending commands.

CP042 owner reported correct Monday from home and history visible. One six-second approved introduction exported with wake still enabled, non-silent. Small recogniser lost the start of a name. Large Hindi recogniser closer, still approximate. No private audio, names or transcripts in this bundle. No trace proving automatic fault detection. 75 observer goals with scorer. Owner reported 2/3 follow-up tasks succeeded (arithmetic and no-call). Spoken December failed. Build c adds bounded spoken date conversion and Android assertions, still needs voice retest. The name probe was not a task. Vaani approximated name but changed surname spelling. See goals.csv. Continue with genuine consented commands, denial and interruption, screen-off and history disabled, capture metadata only with opt-in.

Vaani is the small Hindi Whisper Vaani Q6 checkpoint. No personal samples included in WER. Matched desktop speech scores (engine, words, edits, WER percent, clips better and worse than small) [('small', 339, 205, 60.47, 0, 0), ('vosk', 339, 185, 54.57, 8, 1), ('fast', 339, 458, 135.1, 0, 12), ('vaani', 339, 127, 37.46, 10, 1)]. Small is the production Hindi Vosk. vosk is full Hindi 0.22. fast is Hindi Whisper Base greedy. Malformed UTF-8 replaced before normalization, so treat Whisper as a pipeline diagnostic. Vaani results only if complete. Keep small until name accuracy, task completion, latency and mobile memory are evaluated. No training. CP02 human validation and CP03 acceptance still open.

Workspace master scoped snapshot f00a72b. Android main e604f6a working changes retained.
M app/build.gradle.kts
 M app/src/main/java/app/sahayak/data/AssistantDatabase.kt
 M app/src/main/java/app/sahayak/speech/NeuralVoice.kt
 M app/src/main/java/app/sahayak/speech/WakeWordService.kt
 M app/src/main/java/app/sahayak/ui/AssistantViewModel.kt
 M app/src/main/java/app/sahayak/ui/Home.kt
 M app/src/main/java/app/sahayak/ui/Screens.kt
 M docs/HANDOFF.md
?? app/src/androidTest/assets/
?? app/src/androidTest/java/app/sahayak/ui/
?? app/src/main/assets/billu_v5.bin
?? app/src/main/java/app/sahayak/ui/Guard.kt
?? app/src/main/java/app/sahayak/ui/NanoV5.java
?? app/src/main/java/app/sahayak/ui/Panels.kt
?? app/src/main/java/app/sahayak/ui/SamplePanel.kt
?? app/src/main/java/app/sahayak/ui/Trace.kt
?? app/src/test/java/app/sahayak/ui/


# H006 | 14 December 2026 | Owner decision | CP04 remains partial
Read 01/Automatic-model-delivery.md first. Mobile data is the default. No Wi-Fi prerequisite. Prioritise intelligence quality over installer size while optimising storage, RAM, battery and response time. This session changed documentation only. No automatic downloader or rollback has been implemented. No new phone tests or model training. H005 engineering evidence follows.

Next finish CP04 live spoken date retest on CP043c, consent decline and interruption, history off and end-state verification. Then follow the tracker. Benchmark Vaani on budget Android hardware before selecting it. The current split voice pack was staged by a developer. First-run offline fallback, cellular delivery and recovery still need development. Do not assume the portable ZIP includes Android source, APKs, model binaries, private recordings or access to the original computer. Check access before editing. Update all records and verify the next archive before every session-ending reply.


# H007 | 14 December 2026 | CP04 partial, CP05 audit underway
Lava LXX503 updated in place with owner approval. CP044 cold launch 2037 ms. Split QA APK 107148136 bytes SHA256 b0f3e0658dff43a65a122712190e7e71f16e2d6a87ee656367af494741f07058. Existing 63145178 byte ONNX voice retained. Automatic JobScheduler download observed growing in private storage. Vaani Hindi small Q6 206820806 bytes verified by independent adb SHA256 0c177e83f5924fcf9e94e729038314e1ba80e3e750ada5d379e977d79cd1ba74. No manual staging on phone for Vaani. Network type not measured. Vosk remains active. No GGML inference, performance comparison on Android, automatic activation or rollback yet. No training or model release. H006 mobile-first delivery rules still apply.

CP043c owner report 0/1 weekday probe. Maps opened unexpectedly for 14 Dec 2026 (Monday). Exact ASR, wake and history unknown. CP044 now checks travel cues and date conflicts and adds limited normalization. May reject genuine dated travel and some indirect/pending requests. No claim of a live fix. Sample cancellation now wipes the shared PCM buffer and cancelled export discards the sample. 30/30 app JVM tests passed including 7 transfer and 6 CP44 tests. Four synthetic replay cases passed. Human consent decline, interruption, screen-off, history off/restart, true end-state and spoken retest still open.

CP05 first audit. Candidate v1.2 only, 116430 rows, 109342 distinct normalized strings, 7088 repeat occurrences. 388 strings across 979 rows have multiple (label, mode, execute) plans. Zero conflicting groups with identical full context, but every text/context pair was unique. No contradiction clearance. Review context-review.csv by candidate ID before filtering. No normalized exact or digit-masked overlap with the 50000 exposed CP02 inputs. This does not test semantic or family leakage. V5 107497 rows, 20000 bench rows, six V5/V6 weight hashes. 102726 distinct V5 strings also in candidate. No private trials accessed.

Next continue original CP05. Reconcile V1–V4, Instinct and 132317 projection provenance with V5 revision. Audit template/semantic overlap, slots, consent and missing scenarios, index 66 private attempts separately without copying them. Keep CP02/03 acceptance open. Separately benchmark Android whisper.cpp compatibility, memory, latency, battery, names and goals before any activation. Retest CP044 date, navigation and privacy with consent.

Android main 361950e plus existing working changes including app/build.gradle.kts version suffix. Billu-Nano master 8f540aa. See 04/v04, 05 and STATUS.txt. Keep all rules and update all affected files and verify a new transfer before every checkpoint or session end. H006 and previous versions retained. No APK, private audio, weights or full Android repo in transfer.


# H008 | 14 December 2026 | CP04 and CP05 partial | CP045c on Lava

CP045b owner confirmed 20 December 2026 Sunday, 7+5=12 and 100% charging, 3/3 reported correct. Two Vaani selections, 6609 and 4678 ms. No per-turn engine assignment. CP044 owner said today Monday (same day confound), arithmetic missed, battery correct. Different date and parser. CP045b generated audio on Lava, Vosk 2/4 and Vaani 3/4 through allowlisted read-only Android handlers. Not a controlled live comparison. CP045c uses selective second pass. Synthetic run 3/4, both dates recovered, addition bypassed decoder in 1 ms after Vosk, battery abstention. Additional date passes 6509 and 5374 ms. Retest live. Vaani is not a universal replacement, remains debug only. See 04/v05. 35/35 app unit tests and latest Android probe passed. Earlier version b had 34 tests.
Automatic recovery evidence. Desktop Java interrupted real range request after a seeded prefix at 196742188 bytes. New JVM resumed and final hash matched. Lava native missing file forced fallback and persisted marker suppressed retry in another guard instance. Not tested across actual Android process death, reboot, metered network loss, crash loop, or full upgraded pack rollback. Existing Vosk retained. Do not publish or promote. Permanent mobile-first H006 delivery and quality rules remain.
GitHub private hullashoo6 backups verified. Source, quantized models and selected datasets saved. Excludes sensitive and private data, signing material, raw speech, reproducible build outputs, some downloaded assets, full training checkpoints, local APKs and some historical archives. Keep originals. Reclaim 3204156009 verified duplicate bytes (VaaniQA copy and unpacked full Vosk) plus 1109351687 Android build bytes. Unzip Workspace/CP04v3/vosk-model-hi-0.22.zip to its parent before full Vosk desktop tests. Temporary NDK and CMake added in this session were removed. Reinstall versions per Android tools/vaani/README.md only for native rebuild. Previous CP044 and CP045b saved on Desktop. No destructive reset. No new brain release.
Next run live CP045c same-goal alternating trials, measuring median and p95, memory and battery. Fix selective fallback and unresolved date/battery delays. Continue CP05 independent review of mixed labels, unsupported everyday expressions, slot accuracy and provenance. Keep CP02, CP03, CP04, CP05 open. Read STANDING-RULES.md, RESUME.txt, original roadmap, live desktop index and delivery rules at every start. Update and verify all records before every final reply and report opportunities to improve.

Historical dataset reproduction completed for available snapshots. E01/E02 are the earliest recovered experiments, provisional V1/V2 mapping per CHANGELOG, not independently signed release IDs. Training rows 268, 467, V3 4879 (embedded fit.json), V4 107497, V5 108578, V6 132317. V5 improve changes labels/modes and adds 1081 rows. V6 reconstructs the same base plus improve and seeded expand adding 23739 beyond V5. V6 is not the CP03 candidate. Six quantized brains archived. Compare history.json, lineage.json and instinct.json. CP03 v1.2 has 116430 rows including 7168 instinct_synthetic from 58 families, 5781 normalized strings. Source labels alone do not prove rights or independent review. Never mix evaluation into training.
V5 bench 20000 rows, 19992 normalized strings, 8 repeated pairs with different playback states. Retain all 16. Owner field index counts 66 only, no private trials copied. No normalized exact intersection with exposed CP02 or the tested V4 to V6 and candidate vs bench pattern rules. This does not clear semantic leakage. Candidate 11 labels below 20 rows, largest 9864. No duplicate IDs or empty texts. 1877 candidate groups under limited alias and politeness rules, one mixed label group. Review 98182edcc6a8b901 (ज़रा बैठ जाओ, NO_ACTION) versus c22252b61b6033e8 (बैठ जाओ, SIT). Do not automatically relabel. Missing 16/17 selected literal Hindi probes including बेटे से बात करनी है, बत्ती जला दो and अवाज कम कर. Some appear in older versions or as aliases. Missing literal strings are not proof of failure. Add human-reviewed contrasts for indirect speech, negation, deletion, family ambiguity, ASR and corrections. These probes are now exposed.
Reproduce with Python 3.11+ in Billu-Nano/Workspace/H008. Restore indexed desktop sources first. Run python -B historical.py then python -B lineage.py then python -B review.py. Uses audited local model preparation code, no training. Use candidate.jsonl.xz once, LZMA, original SHA256 50057666f8925da7fbb04ab968c16406331e016e22259d25e6bf0d0b05099dda. NFKC, case fold, punctuation and nukta removal. Vocabulary counts differ from H007 normalization. Different templates, unobserved dialogue and slot correctness need independent review. Earlier failed reader path and duplicate clock tests were corrected. No benchmark promotion.

Billu-Android main 02bfafff5493089f397f7561339e1be904ed89a6
Billu-Nano master f5ca7baa6616c934e7b575365e645e5731efefaa
Billu-Character-Engine master f8b00db4bc0f4355651a2dee2d6af0e66463aa77
Billu-Voice-Assets main 5b51d0f1572c5bba06ff5be3482ac11afd0b1b11


# H009 | 14 December 2026 | Samsung CP046b | CP05 partial

Public clean source https://github.com/hullashoo6/Billu is a separate history. Read AGENTS.md and STATUS.md. Authorized writes only. Never expose private history, field data, credentials, weights or local paths. Keep public and private changes reviewed separately. 49 public engine JVM tests passed before the CP046b app-only update. Private repositories retain original histories. 35/35 Android JVM tests passed. No promotion or training.

Freshly installed CP046 then updated in place to CP046b on Samsung SM-M055F. USB staging SHA256 matched. Automatic Samsung delivery failed before transfer. Network probe interrupted by QA, root cause unresolved. Verification interruption test on boot 26 to 27 exposed missing job. CP046b schedules unfinished checks at boot, package replacement and launch. Recovered existing full partial file offline after update and launch. Checked corrupt digest, injected incompatible load and stale marker with fallback to prior file, rejected repeats and verified SHA of both copies. QA fixture, not full crash or production model promotion. No confirmed autonomous post-fix reboot pass. Lava was rebooted after real network interruption at 204789753 bytes, boot 34. Disconnected before verification. Reconnect and inspect no_backup/recovery46/result before running Recovery46#verify. Distinguish full file finalization from resuming a partial HTTP transfer. No unqualified recovery claim.
Accelerated vs standard median measured on matched generated questions, two repetitions each. Samsung 4.7895 vs 6.259 seconds, both 6/8. Lava 3.4565 vs 4.925 seconds, both 8/8. Timings are recognition stage only. Samsung 14 December was held both times in each mode. On-device hardware support is checked before attempting acceleration. Unknown real user latency. Do not claim 1.5s target. See 04/v06 and 05/v03.

CP05 qualitative estimate 8/10, not a formal score. Eight evidenced work areas: historical source inventory, projection reconstruction, Instinct and probe inventory, field index count, leakage and label checks, class and vocabulary distribution, everyday gap review, and baseline preservation with reproducible audit. Two outstanding gates: independent Hindi and provenance review, then approved clean foundation and regression freeze. Earlier experiment IDs E01/E02 remain provisional. No fresh training, no release. Never infer CP05 acceptance from a faster decoder.
Keep original v1.2. Separate proposal only. All 479 bystander rows lacking context parked for review, not all proven wrong. Retain SIT unavailable for a direct request. Mark the report of a command as NO_ACTION. Do not teach bystander status without evidence. Review coverage lost by quarantining the group. Added 216 authored Hindi and Roman examples across 21 labels including family calls, arithmetic and refusal contrasts. No row grants execution authority. The H008 limited synonym/context rule now has zero mixed signatures, previously one. This cannot establish all semantic conflicts resolved. Original 17 diagnostics, CP02 inputs and V5 benchmark excluded by normalized string matching. Check data lineage and held-out speaker leakage independently.
From Billu-Nano/Workspace/H009 run python -B data9.py then python -B qa9.py with original desktop assets. Files verification.json and audit9.json document results and digest. Review candidate is in Desktop Billu/14 Training data/CP05-H009-review. Do not append it to the original.
Next check fresh Samsung network transfer and live date interpretation with consent. Verify real partial recovery on Lava and automatic restart after the new fix, independently review context, use balanced everyday coverage and freeze the accepted CP05 basis. Keep CP02 to CP05 open. No personal speech used. Read STANDING-RULES.md, RESUME.txt, 01/Automatic-model-delivery.md and original roadmap. Preserve versions and verify an incremented portable handoff at every checkpoint or session end. Report improvement opportunities.

HindiPhoneAssistant main 6a7de1918dd2de6e06d2d7d4159728fd228bb2c6 untracked paths 0
Billu-Nano master 26412aa3d02d113fa8dc1213c55d196f288e179b untracked paths 248
Billu-Public main f6016241621526f186957b7140559c982b43aadf untracked paths 0
Billu-Character-Engine master f8b00db4bc0f4355651a2dee2d6af0e66463aa77 untracked paths 10
Billu-Voice-Assets main 5b51d0f1572c5bba06ff5be3482ac11afd0b1b11 untracked paths 10
Untracked items stay local. Use git status -suall. APKs under Desktop Billu/15 Diagnostics/CP04-v0.6. Excluded from transfer along with model weights and private assets.

