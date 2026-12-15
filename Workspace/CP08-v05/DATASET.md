# Billu CP08 | 100,000 candidate examples

This private review dataset combines 24,291 functional routing examples and 75,709 dialogue examples. It preserves the earlier 34,851 records once and adds 65,149 new ones. The separate 3,261-example offline pilot is excluded. Use Billu-CP08-100000.jsonl alone. Do not concatenate earlier pools, new.jsonl or extracts with it.

## Reading the file

Each UTF-8 line is one JSON object. Use task to choose the objective. For inputs use only inputs.text and inputs.history. History is chronological with user and billu fields. A null Billu turn means an earlier reply was unavailable. History may contain a reference response. Evaluate separately on generated histories and real ASR.

For routing, labels.route and labels.mode describe intended handling. Preserve guard restrictions. For dialogue, labels.act describes the goal, labels.reply is a suggested response, and labels.gesture describes an animation cue. An empty reply with quiet or silence indicates intentional silence. Session state is a target, never an input. Every row has execute and persist set to false. No candidate authorizes actions or permanent storage. Never treat a suggested reply as a verified phone result.

## What the counts mean

A record is a distinct normalized sequence of user turns. Some final prompts recur with different histories. Counts do not measure independent speakers or unique scenario designs. Fictional names, slot substitutions and recurring story structures are deliberate. Script describes the final prompt. Regional cues include quotation and code mixing. They require native assessment. No user recordings are packaged.

The 65,149 new examples cover emotional requests, helping a friend, shared experiences, social reasoning, regional interpretation, playful stories, privacy and returning to a previous topic. Negative examples include reported speech, declining to send or call, and not guessing an unknown name. Humour is invited by the user. Review sensitive and mixed-emotion cases for tone.

## Review and evaluation

All records remain pending independent review. review-sample.csv contains 50 examples per track per script, with proposed labels visible. It is a spot-check sample. Use blinded prompts for independent scoring. Check naturalness, gender agreement, context, quoted speech, regional usage, safety and false assumptions. Track corrections by id. Do not train from reviewer columns.

Keep related split_group families together, including translated variants and related earlier examples. Group by underlying pattern as well for held-out tests. Do not use random row splits or this pool as a blind benchmark. The new prompt screen uses the restored H021 exclusions, additional diagnostic turns, earlier quarantines, normalized matching, one-token substitutions and character TF-IDF. Semantic independence is unproven. counts.json documents the actual distribution. The dataset is synthetic and uneven across categories. Reweight before experimentation.

## Verification

Extract the ZIP, then in PowerShell run Get-FileHash .\Billu-CP08-100000.jsonl -Algorithm SHA256 and compare the result with SHA256SUMS. All checksums refer to the files as packaged. The archive is a candidate dataset, and does not contain trained weights or the Android application.
