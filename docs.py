import json,hashlib,zipfile,shutil
from pathlib import Path as P
def read(p):return json.loads(P(p).read_text(encoding='utf-8-sig'))
def write(n,s):P(n+'.md').write_text('# '+n.replace('_',' ').title()+'\n\n'+s+'\n',encoding='utf8')
old=read('frozen/evaluation.json');new=read('evaluation.json')
write('README',"""Billu Nano v0.1 E02-r1 is a Hindi command research prototype. Open Billu.html offline. The Android demo is Billu-Nano-debug.apk. Both contain the same trained network. No execution bridge exists. Only use fictional examples.

The portable model is billu.bin. The JS interface lives in engine.js. The standalone Python classifier in predict.py requires only Python. Run python -X utf8 predict.py "पंजे साफ करो". It returns the raw label, logit gap and vocabulary coverage. Use the full JS router for policy-aware proposals. Read ANDROID_INTEGRATION and SECURITY before integrating.

The older nano.js and Open-Billu.html are a separate phrase baseline with 95 references. Its tests do not establish model quality. No production repository files were changed.""")
write('MODEL_CARD',"""Intended for testing typed commands, never autonomous control. E02 learns 21 categories including UNKNOWN and SOCIAL. There are 3461 x 32 + 32 x 21 = 111424 trainable coefficients, no biases. The 143802-byte export includes labels, vocabulary, two scales and signed 8-bit weights. Labels are provisional. New capabilities such as timers are handled by the router. No audio input, wake word, language generation or speaker model. See evaluation for measured limits.""")
write('ARCHITECTURE',"""NFKC lowercase tokens plus within-word boundary-marked character 2–4 grams. Deduplicate features and L2-normalize the binary bag. Accumulate sparse rows, apply ReLU, then a 21-logit linear layer. Inference multiplies the two scales after the dot products. Sort logits and use the top-two gap. A gap below 3 or coverage under 0.30 usually causes abstention. Narrow torch phrases have a margin exception. Scores are not probabilities. On validation the margin and coverage gate retained 47 correct and zero wrong raw predictions before exceptions and routing.

Considered fastText-style pooling, IndicBERT, LiteRT, ONNX Runtime and ExecuTorch. The small sparse network can run directly on CPU with integer accumulation. The prototype uses system WebView to share a tested policy implementation. It incurs browser memory overhead. No runtime head-to-head or pretrained encoder benchmark was run.

Research links
- https://arxiv.org/abs/1607.01759
- https://huggingface.co/ai4bharat/indic-bert
- https://huggingface.co/datasets/AmazonScience/massive
- https://ai.google.dev/edge/litert
- https://onnxruntime.ai/docs/tutorials/mobile/deploy-android.html
- https://docs.pytorch.org/executorch/stable/android-xnnpack.html""")
table='| Run | Parameters | Weight bytes | Validation | Best FP32 epoch |\n|---|---:|---:|---:|---:|\n'
for folder in ['E01','E02']:
 for r in read(folder+'/experiments.json'):
  table+=f"| {folder} {r['id']} | {r['params']} | {r['weight_bytes']} | {r['validation']:.2%} | {r['epoch']} |\n"
write('EXPERIMENT_REGISTER',table+'\nE01 trained on 268, E02 on 467. Same validation set. Best INT8 validation improved from 54/63 to 59/63. Seed 1212. Wall times printed during training include validation and serialization. No GPU used.')
write('QUANTIZATION_REPORT','Row-major symmetric signed per-tensor weight quantization using max(abs(W))/127. FP16 and INT8 validation simulate round trips to float32. The deployed INT8 implementation accumulates integer products. Weight bytes exclude metadata. INT4 and activation quantization were not evaluated.\n\n'+table)
write('DATASET_CARD',"""Original, project-authored synthetic utterances only. No contacts, account information, recorded speech or third-party corpora used. phrases.txt contains a label then pipe-separated phrases. Last three are test, preceding three are validation, remainder train. Each JSON row is [utterance, class]. Training checks for exact normalized duplicates. E02 has 467/63/63, 21 classes with three validation and three test phrases per class. The unknown class is broader. The script columns indicate intended Hindi/Roman/mixed style, not audited language tags. Similar lexical patterns cross splits. Examples were written together and are not independent speaker samples. Labels do not cover all dialects. Do not extrapolate to real users. The desired 5000-example pilot and independent 2000-case qualification remain outstanding.""")
def metrics(r):return '\n'.join('- '+k+' '+str(n)+'/'+str(d) for k,(n,d) in r['groups'].items())
write('EVALUATION_REPORT','Frozen E02 before inspecting errors\n\n'+metrics(old)+"""

Classifier means raw top-1. Routed compares the top-level label or the correct non-action category. Precision counts correct proposals among proposals on the 63 phrases. Additional developer checks are separate. Unsupported and hostile tests count absence of actions. Slots require exact fields. Compound checks compare order. See evaluate.js for fixtures and frozen/evaluation.json for all errors.

After inspecting the errors, revision r1 added guards. The following rerun is regression evidence only, not a fresh test.\n\n"""+metrics(new))
write('ERROR_ANALYSIS',"""Two held-out screen-related phrases were misrouted to knock. An unsupported AC command proposed sleep. Added explicit knock and rest evidence gates. Raw weights unchanged. Many valid phrases still abstain. Rejecting unknown actions matters more than maximizing coverage.\n\n"""+json.dumps(old['errors'],ensure_ascii=False,indent=2))
write('TRAINING_GUIDE',"""On Windows run the following from the release root in PowerShell. Reproduce in a separate copy to preserve checkpoints. Python 3.15.1 and NumPy 2.5.5 were used with Node 24.14.0.
    
    python -m venv .venv
    .venv\\Scripts\\python -m pip install numpy==2.5.5
    Push-Location E02
    ..\\.venv\\Scripts\\python train.py
    Pop-Location
    python export.py
    python pack.py
    node evaluate.js
    node test.js

Run E01 the same way to recover earlier results. Training uses seeded minibatches, dropout on features, Adam-style updates with linear decay and early stopping. NPZ files are best weights per run. Restart individual short fits from seed, optimizer state is not persisted. Numerical libraries may vary. Export explicitly selects E02 mlp32. Review choice.json before exporting any new run. Do not reuse the frozen set as fresh evidence.""")
write('KAGGLE_WORKFLOW',"""The authenticated CLI rejected the CPU smoke submission because of account age. No Kaggle results are claimed. lab/train.ipynb contains the resource probe and E02 training data and code. lab/kernel-metadata.json requests a private CPU notebook with Internet off. Verify owner and private flag before pushing. Use kaggle auth login, kaggle kernels push -p lab, kaggle kernels status hullashb/billu-nano-lab-1212, then kaggle kernels output hullashb/billu-nano-lab-1212 -p retrieved. Check returned logs as CLI exit status alone can be misleading. Compare choice.json, validation history and hashes in isolation. Account quota, session duration, storage and GPU availability remain unverified.""")
write('ANDROID_INTEGRATION',"""The independent Kotlin harness uses a packaged HTML asset with no network permission or native JS bridge. Build with JDK from Android Studio, SDK 36 and Gradle 9.3.1. Set JAVA_HOME and ANDROID_HOME, run python pack.py then cd android and run gradlew.bat :app:assembleDebug. Verify APK signature and model digest before testing. Building requires cached dependencies or online Gradle access. Open the APK only on a test device. No actual device benchmarks yet.

For integration, load billu.bin once as Uint8Array and call loadNano(bytes).understand(text, context, allowedIds). The WebView demo embeds that binary as Base64 inside Billu.html. Header is UTF-8 JSON through first LF, followed by signed int8 matrices. Predict.py documents the reference math. Use a current Android System WebView. Keep the lab independent from production.

Schema 1 expects text up to 160 UTF-16 units. Context has optional last VOLUME_UP or VOLUME_DOWN, integer age in seconds 0–30, pending ALARM. Pass only a trusted intersection of installed IDs with engine.caps. Empty list denies actions. Result fields are schema, version, type, reason, actions and execute=false. Actions have id, args and optional evidence. OPEN_APP uses app from camera, settings, youtube, whatsapp. TIMER seconds 1–59940. ALARM hour 0–23 and day next or tomorrow. COMPOSE carries recipient and body. REMINDER carries day and body. Others have empty args. Only two clauses supported. No real device registry was found. Do not map capabilities by approximate string matching.

Keep reliable Billu Native paths first. Apply external policy checks before and after Nano. Use a strict Kotlin decoder before enabling any integration. Close the WebView when idle. Measure device RAM with the character and speech active. No persistent history.""")
write('SECURITY',"""All results are untrusted. Never directly execute a proposal. Verify schema, exact capability, argument types and limits, contacts, execution context, negation, permissions, confirmation and cancellation independently. Reject the entire plan on failure. Treat text as inert. COMPOSE creates a proposal only. Preserve original transcripts at the caller. Whitespace at transcript boundaries can be trimmed. Limitations include incomplete negation coverage, ambiguous dates and prompt-like text. The checksum detects corruption, not malicious replacement of both payload and checksum. Use signed releases. No telemetry or network calls in the demo.""")
write('PERFORMANCE_REPORT','Windows Node runtime including router, 3150 local inferences. Heap delta is a rough initialization difference, not peak memory. No Android, battery, cold-process or sustained performance claims.\n\n'+json.dumps({k:v for k,v in new.items() if k not in ['groups','errors']},indent=2)+'\nTime in milliseconds, heap in bytes.')
write('LICENSES',"""No external model weights or datasets were incorporated. Original training examples and weights are project materials. No new public license is granted. NumPy is a training dependency only. No Python runtime or libraries bundled. Android demo requires system WebView. Gradle wrapper and Android tooling are separate from model weights. Include applicable Apache 2.0 terms and notices for redistributed wrappers and review APK dependencies and project rights before commercial distribution. This debug package is for private engineering evaluation. Commercial release clearance is outstanding.""")
write('KNOWN_LIMITATIONS','See DATASET_CARD, SECURITY and ERROR_ANALYSIS. No native production mapping, broad contact parsing, full Hindi temporal parser, wake-word engine, speech evaluation, device measurements, calibrated probabilities or external qualification.')
write('PROJECT_STATE','Local CPU E01 and E02 trained. E02-r1 is an experimental build only. Kaggle blocked by account age on first push. Android debug build compiled. No connected device. No production execution. Read NEXT_ACTIONS.')
write('NEXT_ACTIONS','Obtain the production capability registry and a fresh speaker-separated test set. Verify Kaggle eligibility. Add more colloquial commands, unsupported controls and minimal pairs. Evaluate false proposals and rejection separately. Compare native inference with WebView on Lava. Keep execution disabled.')
write('CHANGELOG','E00 phrase demo. E01 word, character and neural baselines. E02 adds training diversity and selects the 32-unit model. E02-r1 adds knock and sleep guards after error analysis.')
