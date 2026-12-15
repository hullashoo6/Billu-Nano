## CP048 | 15 December 2026

Billu is a conversational tomcat with phone abilities. Common conversational turns and direct dance and run requests get a separate route on ordinary non-pending turns. Short context expires after 45 seconds. Local authored vocabulary includes 298 forms across 30 topics. No model retraining. Keep automatic contact selection disabled.
Volume-up and max requests now target media, ringtone, voice call, alarm and system, with notification exclusion and readback. One Lava physical test reached the requested levels and restored the original settings. Linked controls and other phones require separate validation.
43 JVM tests and two instrumented tests passed on the corresponding private build. Generated speech route counts in order volume /6, tricks /4, social /4 and control cases /4 were [5, 3, 3, 4] then [6, 4, 4, 4]. Control cases score route classification only. Reused development phrases, no human recognition rate implied. Main character stage 94 to 126 dp, quick view 64 to 84 dp. Revised lighting, posture and motion. No commercial release.

Lava installed UI screenshots verified typed dance, run (distinct poses and Hindi replies) and billu kya kr rhe ho (responded about talking with you, asked back). Rapid ADB keyboard injection lost words before submission and produced a fallback for ho. Word-by-word injection preserved the full prompt and passed. Investigate fast keyboard entry separately. No live microphone or continuous animation quality score.

Owner-requested volume forms passed the text checks. Result order for the Lava device was media, ringtone, voice call, alarm, system and notifications:
media ring call alarm system notification

before=[15, 15, 7, 12, 15, 10] target=[15, 15, 7, 15, 15, 15]

prepared=[13, 13, 5, 13, 13, 10]

result=[15, 15, 7, 15, 15, 10] complete=true

restored=[15, 15, 7, 12, 15, 10]
APK SHA256 3ea1c9d91624b766d5b2cfbb7dd29afa260f7d22a57f51f2ed2266b9e81a6786. APKs and internal visual checks in Desktop Billu/15 Diagnostics/CP048. Keep prior CP047. No uninstall. No new permissions. No sit behavior added. A test rejected a change to the listening angle, which was reverted. Before direct character routing a low-confidence V5 decision could prevent existing animation from running. Spoken failures included a short dance word recognized as a different word, incorrect phone noun and plural agreement. Keep first, intermediate and final synthetic predictions. The four controls check route tags only. No real user fallback-rate improvement measured. Speaker IDs still missing on regional benchmark.

Added 416 review conversations, 1368 user-assistant exchanges separate from H013 by index and content. See dialogue14.json. Regenerate with more14.py from Workspace/H009 using the original CP06-v03 manifest and private 100-row subset. Desktop 17 External resources/CP06-v04-local has the local material. Tensoic/gooftagoo Apache 2.0, underlying content, permissions and privacy still need review. No imported text drives actions. Original authored.jsonl is a diagnostic export, never train on acceptance fixtures. A story and riddle can continue within 45 seconds. Local authored rules are finite. No unrestricted dialogue claim.

Reproduce on the authorized Lava test device from the private Android commit using Android Studio JBR, gradlew --offline --console=plain --max-workers=2 -PlavaCompact=true :app:testDebugUnitTest :app:assembleDebug :app:assembleDebugAndroidTest. Install matching APK and test APK with -r. Instrument app.sahayak.ui.Companion48Device via app.sahayak.test/androidx.test.runner.AndroidJUnitRunner on an idle test device only. It temporarily changes volume, restores levels and uses generated audio. Read app-private cache levels48.txt and voice48.tsv. Never use personal audio or contacts. Preserve the CP05 and CP06 holds and all H013 evidence. Next assess spontaneous Hindi with independent speakers, measure actual generic fallback rate and protect against false loudness changes. No other device or Bluetooth claims.
