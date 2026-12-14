# Billu • CP02 v0.4 | 13 December 2026
Open pending independent collection. This is an exposed engineering test pack. Never train on it or use it to certify a release. No installed app or weights changed.

## What the numbers mean
50,000 generated rows, 47,622 normalized texts. 15k language, 10k functional, 8k conversation, 10k safety, 5k context fixtures, 2k reused dynamic probes. Repeated patterns are correlated. Conversation covers only seven template families across two scripts. Context fixtures do not establish memory across live turns. Dynamic results in prior are the earlier retrieval baseline, not evidence of learned generalization.

Against 131,556 reference strings, zero exact matches and 1,206 character TF-IDF cosine matches at or above 0.85. Exclude all 28,300 cases across their 26 families. The remaining 21,700 still need semantic checks. All language families were excluded. See family_audit.csv. Full downloadable archive adds row-level overlap and quarantine.

summary.csv covers raw modes on 43k rows per model before exclusion. filtered.csv excludes affected families. Intent hits measure only first labels for comparable goals. Flags count possible action paths including confirmations, never actual device effects. No reply quality, slot success, speech accuracy or end-to-end completion inferred. No model promoted.
60 unrelated Hindi test excerpts from Google FLEURS https://huggingface.co/datasets/google/fleurs under CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ were clipped to at most seven seconds and transcribed locally. See real.jsonl and speech.csv. No raw recordings included. These are separate negative controls. Speaker independence unknown.

## Reproduce
From this folder run python -X utf8 build.py, python collection.py and python grade.py. Check gold.jsonl against GOLD.sha256. rejected.txt only reproduces the frozen exclusions for this generator. Rebuild exclusions from original corpora for any changed generator. Expose only inputs.jsonl and appropriate registry cards to candidates, never probes.json or gold. Grade controls use simulated outputs. report.py and filtered.py reproduce summaries from the full archive. near.py, eval.py and speech.py require original sibling project data, model modules and weights. collect_real.py requires Windows speech assets and source audio access.
## Handoff
Keep v0.1 through v0.3. Follow RULES.md. Start with ten consenting adults, one per target variety, twenty uncoached goals each. Reserve the pilot for development if prompts or scoring change. Obtain independent text and double labels, separate households, audit semantic overlap and freeze unseen items. The 500 device scripts await physical runs. Highest priorities are unintended dispatch, polarity, wrong recipient, context recovery and spoken dialogue. No release decision before independent evidence.
