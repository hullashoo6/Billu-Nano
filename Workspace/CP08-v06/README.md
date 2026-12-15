# H024 | CP08 250,000 candidate milestone | review pending
Use Desktop/Billu/14 Training data/CP08-250K-v06/Billu-CP08-250000.zip alone. Contains H023 100000 + retained CP03 101898 + new 48102. Exclusion log accounts for all 14532 other CP03 rows. No training, deployment or changes to previous pools. Independent native acceptance and source clearance pending. No automatic continuation.
Next review context-dependent routing and regional tone, increase independent language variety and retain benchmark and hold exclusions. See 08/v06/DATASET.md. Do not append other files to the combined corpus.

Use a fresh copy of Desktop/Billu containing the original data and H023 inputs. Use the same user profile with the V5 and V6 benchmarks, Instinct, diagnostics and source archive. Reproduction in PowerShell from Desktop/Billu
    $py = Join-Path $HOME 'Billu-Nano\.venv\Scripts\python.exe'
    foreach ($script in 'merge.py','conflicts.py','expand.py','package250.py') {
        & $py -B (Join-Path '14 Training data/CP08-v06' $script)
        if ($LASTEXITCODE -ne 0) { throw $script }
    }
Use an empty output directory for a fresh run. The score caches are derived, and not needed for reproduction. merge.json is preliminary. reconciliation.json supersedes it with the final ambiguity exclusions. Verify the JSONL against artifacts.json. ZIP timestamps may vary. No raw corpus, local reference files or private field data are included in the handoff. Existing H023 build and CP08 scripts for imports are required.
