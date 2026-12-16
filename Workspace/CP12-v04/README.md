# H037 | 16 December 2026 | CP12 and CP13 partial. Samsung SM-M055F API 36. Archived WER run37_vosk 47.48%, run37_pipe 56.65%, run37_vaani 62.05%. Generated WER cmd37_vosk 28.97%, cmd37_pipe 31.78%. No training, release, app change or production switch. Next verify natural commands with independent speakers in airplane mode and retain negation controls.

The Android on-device Hindi pack checks passed. The previous 0/0/0 run was inconclusive. Waking the Samsung and checking the mode and first PCM checksum recovered Vosk and standard Vaani tests. The regular file descriptor returned empty on the first archive clip. Replaced that experiment with a separate segmented recognition pipe using on-device only, mono PCM16 16 kHz. The first pipe launcher selected the earlier diagnostic APK by mistake. Verified its hash, removed it and corrected package validation before retrying. No microphone or Internet permission in diagnostic APKs. Airplane mode was off, provider network isolation was not independently verified. Both temporary apps removed. No caller actions, no device commands dispatched, no production ASR change.

Each row uses 30 fixed inputs. Archived clips are a deterministic 10 per bucket from H034 sorted by PCM hash, 556 words, overlapping the pilot, including lecture speech. Generated means 20 singles and two greeting pairs with 0/300/600/900/1200 ms inserted silence, 107 words, one synthetic voice. No human task-completion or population inference. Empty and error outcomes scored as deletions. Exact refers to normalized transcription. Device ms measures processing of prerecorded clips from decoder start, excluding Vosk model load. Android includes recognizer creation and pipe handling. Sampled PSS is app memory after clips and excludes external provider memory. Standard JNI Vaani differs from the fast path in Billu. Desktop candidates are separate research conversions and need provenance, rights and phone testing.

| Set | Engine | Word edits | WER | CER | Exact | Empty | Median ms | p95 ms | Missing mat |
|---|---|---|---|---|---|---|---|---|---|
|archive|run37_vosk|264/556|47.48%|39.88%|0/30|0|5555|11542|0/0|
|archive|run37_vaani|345/556|62.05%|58.03%|0/30|1|10242|14023|0/0|
|archive|run37_pipe|315/556|56.65%|46.79%|0/30|1|2306|5405|0/0|
|archive|sra|184/556|33.09%|29.84%|0/30|0|929|2307|0/0|
|archive|stream|264/556|47.48%|38.54%|0/30|0|761|1583|0/0|
|archive|indic|207/556|37.23%|31.92%|0/30|0|705|2030|0/0|
|archive|vaani|223/556|40.11%|32.32%|0/30|0|12444|19632|0/0|
|synthetic|cmd37_vosk|31/107|28.97%|13.02%|12/30|0|1289|1977|1/3|
|synthetic|cmd37_pipe|34/107|31.78%|27.15%|9/30|1|996|1192|1/3|
|synthetic|sra|40/107|37.38%|27.7%|9/30|0|200|314|1/3|
|synthetic|stream|38/107|35.51%|22.71%|6/30|0|259|347|2/3|
|synthetic|indic|31/107|28.97%|16.34%|10/30|0|189|376|1/3|
|synthetic|vaani|36/107|33.64%|15.24%|10/30|0|7360|8546|1/3|

run37 and cmd37 are Samsung. Pipe is Android Hindi. Unprefixed rows are desktop. sra is an experimental Sravaani conversion, indic a third party IndicConformer conversion and stream a Salesken streaming conversion. On desktop the N-best reranker changed zero selections and the narrow grammar produced nonempty guesses on 27/30 unrelated clips. Do not trust constrained results alone. Agreement is a descriptive comparison across correlated models, never action authorization. Preserve all CP11 holds. No raw speech, individual transcripts, model weights or APKs in Git. Failing to hear a refusal could reverse a command. Require independent review of mistakes before changing routing.

Gap experiment. Shortened internal quiet spans over 300 ms to 160 ms using 20 ms RMS frames on generated clips. Samsung Android edits over 40 words changed from 21 to 15. Exact last-two-token matches changed from 0/10 to 0/10. Repeated waveforms may collapse after compression. No production adaptation justified. Desktop Indic edits 15 to 15 and stream 16 to 15. No holdout.

Reproduction from Desktop Billu/17 CP10-20 implementation/CP12-v04 on the original Windows host. Use the local CP12 env Python 3.12, run scripts with -B. Existing private H034 manifest hash is checked by paired.py. Preserve original local WAV and JSON under Billu-CP12-local. For new independent runs use fresh output folders. Original desktop runners paired.py, sra_eval.py, sherpa.py indic stream, bias.py and compare.py rely on matching local assets and pinned checksums. Generate via synth37.py with PYTHONPATH set to the isolated tts37 sherpa-onnx 1.12.40 environment. Default 2.0.4 lacked the phonemizer. Synthesis may vary. Preserve exact generated WAVs and manifest. Unset PYTHONPATH. Run commands37.py computer and commands37.py vaani. Build the existing isolated probe with Android Studio JBR and Android project gradlew.bat --offline assembleDebug, then generate pipe37.py project and build similarly. Use authorized idle Samsung only. Set ANDROID_SERIAL to the intended device. Check the device and diagnostic package identities and hashes before running phone.py, provider37.py, commands37.py phone, pause37.py and short37.py sequentially. Use measure37.py, regression.py -v and audit37.py -v for scoring. See manifests and phone reports. All speech assets stay private. Retain H036. Future sessions must update documentation, defects, decisions, experiments, Git and a verified portable handoff. Include improvement opportunities.
