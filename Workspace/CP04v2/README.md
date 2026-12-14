# CP04 v0.2 | Lava development build

Use the current Android checkout and the Workspace/CP04v2 directory. Changes are already applied. delta.patch records differences against the working H003 tree, including untracked files. Do not reapply apply.py to a changed checkout. Keep prior uncommitted work. No weights changed.

## Repeat the device run

Run .\verify.ps1 -Serial <authorized-Lava-serial> from PowerShell on the test PC for each compact build. This installs both debug packages in place and runs just Probe. Instrumentation interrupts the app. Never run a destructive suite on an owner's profile. The launcher and permissions remain under user control. A new run overwrites lava.tsv in the working directory. Archive it with the matching APK and log. Use a separate test profile for system actions.

Cases come from CP02 v0.4 gold in file order, keeping empty context and a nonempty registry native enum, deduplicating by literal text then sampling 400 with Python Random(42). These are development cases, including related synthetic phrasings. No training. Compare only raw top intent to the mapped goal, without rewarding a mode, argument, permission or task result. Probe records microseconds inside predict after model self-test. Rows are case ID, reference, prediction/mode, microseconds. A passing instrumentation test certifies the probe ran, not correct answers.

## Consent and speech

A facilitator must first explain the purpose verbally and obtain freely given consent. Pause wake listening. In privacy settings choose आवाज़ का नमूना दें. Each tap after consent captures a six-second repetition, not the historical failure. Losing focus stops recording. Discard or explicitly save to a local folder only. Never export names, contacts or bystander speech. A saved WAV is separate from history. Delete it and its reference on withdrawal or after review. Do not sync private recordings or commit them. Check denial, interruptions, silence, cancellation and export on a test profile before recruiting anyone.

On the PC use Python in Billu-Nano/.venv. Run compare.py with the CP03-v1.1 speech directory. For explicitly approved local research samples use compare.py PRIVATE_DIRECTORY private with consent.jsonl rows such as {"file":"01.wav","consent":true,"transcript":"बत्ती जला दो"}. Only use anonymised local WAV, 16 kHz mono PCM16. Both decoders read the same clip. paired.csv records only hashes, counts and times. Keep the private directory off sync. Vosk small Hindi 0.22 is warm. whisper.cpp v1.9.2 Windows x64 runs a fresh process for each clip with ggml-tiny-q5_1.bin, forced hi. Do not compare those timings as equivalent. WER follows CP03 normalization. Public Hindi recordings are spontaneous speech, not Billu tasks. The engine and model stay outside the APK and portable archive.
Whisper binary ZIP SHA256 49dcc16de826f20bd53d44f947a1ae49dfa81f86cad67a64d80820cb192d674a from github.com/ggml-org/whisper.cpp/releases/download/v1.9.2/whisper-bin-x64.zip. Model SHA256 818710568da3ca15689e31a743197b520007872ff9576237bda97bd1b469c3d7 from huggingface.co/ggerganov/whisper.cpp.

## Failure evidence

Run python test42.py then python evidence.py REPORT.tsv observations.json using the original CP04 schema. Add stream media, ring, notification, system or alarm only when explicitly known. Pair each attempt ID with expected native enum, heard_correct and slots_correct from independent review, verified from observing the real end state. Omit unknown fields. Compare before/after Android levels or cached torch state against expected direction independently of executor status. Cached torch is weaker evidence than physical observation. Conflicts require review. Unchanged levels may reflect limits. Proposal disagreement is a signal, not attribution of blame. Ordered single-dispatch traces only. Never count absence of logs as proof of a miss.

The same Probe also performs 200 synthetic note create/read/delete and history insert/read cycles, reopens the disposable database, checks the newest 100 and clears only the test copy. It checks the random cache path before any repository operation. This excludes UI toggle wiring and popup service behaviour.
