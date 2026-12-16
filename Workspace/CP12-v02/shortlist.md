# Offline recognition shortlist | 16 December 2026

## First comparison
Keep Vosk small Hindi 0.22 as a local control. Its model listing states Apache 2.0 and 42M. Retain notices and verify the shipped binary and model independently. Billu's VoskHindi.kt already uses free and grammar recognizers. Compare free-only, constrained-only and dual hypotheses on identical consented commands and conversational negatives. Keep grammar disagreement visible. Compare phonetic reranking only inside the candidate list, preserve original scores and require clarification for ambiguous names. Never let a lexical match authorize actions.
https://alphacephei.com/vosk/models
https://alphacephei.com/vosk/adaptation

Test Android on-device recognition as challenger. SpeechInput.kt already probes support on API 31+. Check actual Hindi pack availability. Use the explicit on-device factory, refuse network fallbacks during offline measurements. Service terms and language packs depend on device. No platform models bundled.
https://developer.android.com/reference/android/speech/SpeechRecognizer

## Secondary candidates
Whisper.cpp tiny q5_1 stays diagnostic. Test multilingual base quantized only after checking phone memory. MIT runtime, retain separate model notices. Measure repetition and silence hallucinations. Reject repeated loops for action routing while logging raw recognition scores separately.
https://github.com/ggml-org/whisper.cpp
https://github.com/openai/whisper

AI4Bharat IndicConformer 600M multilingual is a research comparator. Model card lists MIT and gated access. No access agreement accepted. Inspect custom code, quantization and operator coverage before deploying. sherpa-onnx is a streaming runtime candidate, conditional on a supported Hindi checkpoint with verified offline distribution rights. No mobile score assigned to either.
https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
https://k2-fsa.github.io/sherpa/onnx/

## Device experiment
Use a budget phone in airplane mode after installing speech packs. Disable action dispatch. Freeze a speaker and household separated command set including accents, code switches, corrections, negation and TV speech. Record hardware, Android build, provider, settings, model hashes and cold and warm runs. Compare no VAD against local voice activity gating, sweep endpoint silence 300, 600 and 900 ms and retain pre-roll. Track truncated starts and ends, false wakes, wrong recipient suggestions, intent and slot accuracy, median and p95 end-of-speech delay, peak memory, battery and thermal behavior. Evaluate bias and endpointing separately. No model adaptation until CP11 and rights clearance. No live device measurements in this revision.
