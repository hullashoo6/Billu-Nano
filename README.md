# Readme

Billu Nano v0.1 E02-r1 is a Hindi command research prototype. Open Billu.html offline. The Android demo is Billu-Nano-debug.apk. Both contain the same trained network. No execution bridge exists. Only use fictional examples.

The portable model is billu.bin. The JS interface lives in engine.js. The standalone Python classifier in predict.py requires only Python. Run python -X utf8 predict.py "पंजे साफ करो". It returns the raw label, logit gap and vocabulary coverage. Use the full JS router for policy-aware proposals. Read ANDROID_INTEGRATION and SECURITY before integrating.

The older nano.js and Open-Billu.html are a separate phrase baseline with 95 references. Its tests do not establish model quality. No production repository files were changed.
