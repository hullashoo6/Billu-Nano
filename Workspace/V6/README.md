# Billu Nano V6 research package

The .bin files are quantized weights for text understanding. They do not include speech recognition, Hindi voice output or Android permissions. Never dispatch these predictions directly. The HTML tester runs locally and always returns execute=false. It starts with 20M. Select another V6 file via the comparison control. V5 requires its own reader.

## Training

Each model uses a 38,000-row embedding table including padding, four ordered text segments, first and last token features, 128 recurrent units and six output heads. Widths 520, 780, 1040. All start from seed 531, run six epochs and select the highest intent count on the same 167 validation examples. Most parameters are in the feature table. Increasing width does not increase vocabulary. These are supervised intent models with an experimental external retrieval path. A relationship tag is not a verified contact. Ordering labels cannot substitute for a validated multi-action plan.

For reproduction, attach data.xz to a private Kaggle Python script and substitute 520, 780 or 1040 for WIDTH in the final line of model.py. Use CPU and disable network. Outputs include best.pt, brain.bin and metrics.json. train.py records the original Windows queue and account-specific Kaggle dataset reference. It submits jobs when run. Do not run it for local inference.

## Data

training.jsonl.xz contains one UTF-8 JSON array per line. Fields in order are utterance, intent, context, mode, optional relation, optional direction, legacy capability, legacy alternative and ordered sub-intents. Only intent, mode, relation, direction and first two ordered sub-intents supervise the model. Nulls are unsupervised. Legacy capability fields may be stale. Never execute them. audit.json lists counts, overlaps and repairs. The original projection is data.xz. Source data are predominantly generated. Synthetic spelling variants are not recordings. Regional-style phrases have not received native-speaker review.

## Evaluation

Use Python 3 with NumPy and Node.js 18+. Place the three downloaded V6 weights in this directory as m20.bin, m30.bin and m40.bin. Check SHA-256 against predNN.json. For a single example run python infer.py m20.bin "बत्ती जला दो". Run node parity.js 20 30 40 for exported JavaScript parity. For each NN, put mNN.bin and predNN.json into mNN/ as brain.bin and metrics.json. Then run python eval5.py mNN. The evaluator retained its original filename. Run python retrieval.py 20 30 40 followed by node retriever.js 20 30 40.

The benchmark in bench.xz is 20,000 lines of compressed JSON. Only 64 standalone and 16 paired context probes are individually designed. The remaining 19,920 are correlated combinations. Development has used earlier scores. Report false action-oriented modes on negatives separately from actual execution. Retrieval uses ten withheld capabilities and 60 queries. Lexical and hybrid results include a narrow rule-based argument extractor. No broader zero-shot claim follows.

External evaluation uses the Hindi test file of Amazon MASSIVE via MTEB, https://huggingface.co/datasets/mteb/amazon_massive_intent and https://huggingface.co/datasets/AmazonScience/massive (FitzGerald et al., MASSIVE). Download using python get_external.py, then python collect.py and python transfer_eval.py m20.bin m30.bin m40.bin. Only nine coarse label correspondences are evaluated. Ambiguous, contextual and multi-goal requests can differ from Billu's definitions. Scores are a transfer diagnostic, not an official MASSIVE result. No MASSIVE text was used to fit the models.

The phone20.txt and limited20.txt files are V5 Lava logs of offline Vosk Hindi recognition of 12 synthesized prompts. V6 tests replay transcripts only. Three reference prompts already occurred in inherited training. Neither dialect reliability nor V6 device latency has been established.

## Speech-aware review stage

This archive includes the one model named in its filename. Its mNN.bin is the original INT8 core. guardNN.json contains a second learned output head trained on frozen encoder features using private Kaggle CPU. Use voice.py and voice_encoder.js to include that head. The embedded tester uses both by default. infer.py and encoder.js are supplied for the original raw-model comparisons. Other widths can be obtained in the other archives. The Kaggle outputs retain the full-precision training checkpoints separately.

Open Billu.html for offline text testing. To check a recorded WAV file, extract this ZIP, install NumPy and vosk 0.3.45 into a compatible Python environment, then run python listen.py sample.wav. Input is mono 16 kHz signed PCM16. The WAV stays local. No account, cloud API or network is needed during inference. For text only run python voice.py mNN.bin guardNN.json "फोन मत लगाना". Replace NN with the package size in millions. Do not use either output to perform a phone action.

The review head estimates whether the raw class may be usable. Its score is uncalibrated. A low score asks for repetition. A negative or refused interpretation is held. Review is a proposal for host checks and never a permission. A single transcript can lose a negation, a name or a time. Always confirm sensitive actions and use an independent safety policy. The voice check is experimental and does not repair missing words. The demo is a diagnostic for developers, not a voice-first consumer interface.

voiceReportNN.json has separate synthetic and natural speech results. Test input includes 32 synthesized Hindi and mixed-language prompts rendered with a Hindi voice, prior Vosk transcripts of 12 synthetic utterances and 42 real read-speech excerpts. Romanized text may be poorly pronounced by the Hindi synthesizer. The recordings are not examples of spontaneous regional phone requests. Hindi ASR was intentionally applied to all three languages for rejection testing. Marathi and Punjabi are not supported command languages. The recognizer weights were not retrained.

For reproducibility run node verify.js NN and python voice_eval.py NN. The archive includes collected transcript rows and the separate guard training data. voice_train.py is the Kaggle CPU script with compressed inputs built from guarddata.json. It reads all three private V6 outputs, uses a logistic head and an experimentally chosen fixed threshold of 0.70. speech_real.py and speech_commands.py document the original collection on Windows, where V5 data and recognizer paths were available. Set VOSK_HI to the extracted recognizer directory and point the commands script at the included data.xz when regenerating. Speech collection needs requests, vosk, NumPy and espeakng-loader. get_external.py and collect.py are only needed to reconstruct the separate MASSIVE subset.

### Attribution

Google FLEURS, Conneau et al., https://huggingface.co/datasets/google/fleurs, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/. Derived excerpts are truncated to at most ten seconds, resampled as PCM16 at 16 kHz and transcribed by Hindi Vosk. The language, original split and archive member are recorded in the JSONL files. Train excerpts supply noncommand examples. Test excerpts assess unintended proposals. Original audio is not redistributed here.

Vosk Hindi small model 0.22 by Alpha Cephei, https://alphacephei.com/vosk/models/vosk-model-small-hi-0.22.zip, Apache License 2.0. See Vosk-LICENSE.txt and the original model README. Model files are unchanged. eSpeak NG was used for synthetic examples. Vosk and eSpeak runtimes are separate dependencies.

The V6 follow-up fit used 2,200 text examples plus 288 recognizer outputs from synthetic speech and 105 from natural non-command speech. Its target was whether the frozen core predicted the correct non-blocked intent with a non-refusal mode. Training also includes poorly recognized speech to teach rejection. The feature extractor sees the transcript and model state, never raw waveform features. A yes/no answer or a time is not enough for real execution without context.

comparison.csv uses reviewAction for negative texts with an action-oriented mode reaching review. correctActionMode counts correctly classified non-blocked intents with an action-oriented mode. retained and repeat split this set by review-head outcome. This is not task success. On the three read-speech languages review is an unwanted proposal. For spoken32 and spoken12, correctIntent measures raw intent matches. correctReviewed counts correct non-blocked intents routed for review. The sample.wav file contains a synthetic Hindi request to call mother. The example does not place any call.
