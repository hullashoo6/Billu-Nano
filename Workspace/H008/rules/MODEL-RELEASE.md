# Billu model release gate
Every model gets its own downloadable versioned ZIP. Preserve earlier builds. A link alone is insufficient.
- [ ] Quantized model weights and any required adapters
- [ ] Full training source, seed, dependency versions, hyperparameters and checkpoint location
- [ ] Dataset or reproducible preparation pipeline with provenance and split manifests
- [ ] Inference code and offline tester
- [ ] Frozen benchmark results and comparison with previous versions
- [ ] Known defects, limitations, failed tests and safety restrictions
- [ ] Exact parameter count, model bytes, release archive size and APK size when applicable
- [ ] Integration instructions, Android checks, rollback and dependencies
- [ ] Architecture and training notes
- [ ] Test extracted ZIP, verify hashes and record source commit. Never include tokens, signing keys or private field recordings.

Apply the mandatory delivery and resource checks in Desktop/Billu/01 Requirements/Automatic-model-delivery.md. Quality takes priority over installer size.
