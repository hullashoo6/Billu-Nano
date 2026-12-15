# H017 | 15 December 2026 | CP07 v1.0 started | CP06 partial
07/contract.py migrated and validated 116430/116430 CP03 v1.2 candidate rows and 50000/50000 CP02 v0.4 input/gold pairs in memory. 14/14 negative cases rejected. Zero evaluation rows matched candidate text after NFC and whitespace normalization. No semantic or session independence claim. Source files unchanged. No training, deployment or phone interaction.
Next review historical context keys before allowing context into features. Review missing annotations and test session/family separation and near duplicates before training. CP049b speech retest and CP06 remain open. See 07/README.md and STATUS.txt.

## Reproduce
From Desktop/Billu run python "14 Training data/CP07-v1.0/contract.py" . and compare JSON against report.json. From the extracted handoff run python 07/contract.py for self-contained fixtures. Full audit needs the original desktop datasets. No migrated corpus stored.
## Contract
Use migrate(candidate) or migrate(input,gold). The latter requires identical id, text and context. ID uniqueness is per split. Raw text is retained. The only approved model input from features(record) is normalized text. Do not feed the entire record to a model. Historical context and device metadata remain quarantined. This baseline cannot evaluate contextual recall alone.
Candidate label maps to goal, mode to expected outcome, slots to arguments, say to response. Evaluation goal, route and slots map to goal, expected outcome and arguments. Category comes from benchmark section. Outcome is an expectation, never proof of device success. Execution disabled.
Unknown annotations are null or empty collections. Language, region, ASR alternatives, device state, entities, polarity, correction, direction and risk need independent review. Legacy slots stay intact. No license clearance implied. v1.0 is a structural contract, with open nested metadata. Semantic validation and downstream loader integration remain pending.
