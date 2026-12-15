# Billu | CP08 | 250,000 candidates

Open Billu-CP08-250000.jsonl. This is the only input pool. Do not append the old CP03 file, H023, pilot subsets, extra.jsonl, legacy.jsonl or retained.jsonl. Those would reintroduce overlaps or quarantined rows. All examples are private research candidates. Native-speaker acceptance and approval for training and distribution remain pending. No model or APK is included.

## Accounting
The 116,430-row CP03 v1.2 file and the 100,000-row H023 file have no matching IDs or normalized user-turn sequences across files. Including repeated inputs inside CP03 gives 216,430 raw rows. Ignoring device state and prior assistant replies gives 214,976 distinct user sequences. From CP03, 101,898 rows remain. Preserve its 14,532 excluded IDs in excluded-legacy-ids.json. All H023 rows are included once. Another 48,102 new bilingual synthetic rows complete the pool.

reconciliation.json lists mutually exclusive exclusion reasons in the order applied. Prior holds include review deferrals and are not all proven errors. The connected-session rule excludes the rest of a session when one of its turns is flagged. Matching uses frozen CP08 checks including benchmark text, one-token substitutions and character n-gram cosine at 0.85. Coverage is lexical. Similar meanings and repeated frames can remain.

## Format and use
Each UTF-8 line is one JSON object. Use only inputs.text and inputs.history as model inputs. The history pairs user and billu turns. A missing assistant reply is represented as null. The source, track, split_group, id, script and locale_hint are metadata. A locale hint is not proof of native speech. Keep related session, template, story and translation families together. Do not use a random row split to claim generalization.

For routing examples use labels.route and labels.mode. Source-specific slots, draft responses and guard annotations are supervision. For dialogue examples use labels.act and labels.reply. Empty replies represent intentionally quiet turns. Never treat a candidate as proof of device success. All records have execute=false and persist=false. The rules do not enable device actions.

Legacy context stays in legacy_metadata for audit only. Some responses depend on a prior device state. Rows with nonempty legacy context need reconstruction of approved observable inputs before training. All original source restrictions remain. Names and scenarios in new examples are synthetic. Some turns vary only by entities, context, quantities or script. Review gender agreement, regional phrasing, arithmetic, privacy, refusal and tone. Absolute row count is not a measure of natural-language diversity.

## Integrity
counts.json contains measured counts. sample.csv contains up to 40 proposed examples per track for qualitative inspection. The archive includes SHA256SUMS. After extracting, use Get-FileHash .\Billu-CP08-250000.jsonl -Algorithm SHA256 in PowerShell to verify the JSONL against the first line.
