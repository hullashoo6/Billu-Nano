# H023 | CP08 100,000-candidate milestone complete | independent acceptance pending
Desktop/Billu/14 Training data/CP08-100K-v05/Billu-CP08-100000.zip is the verified standalone dataset. Its JSONL contains 24,291 routing and 75,709 dialogue examples. Prior candidates retained once, 65,149 new. Separate pilot excluded. Do not merge with other files.
Independent native acceptances 0. Original 500,000 reviewed target still open. No training, app changes or phone actions. Review repeated patterns, regional meaning, response tone and name substitutions. Use the H021 blind process for adjudication. Handoff excludes local datasets and models. See 08/v05/DATASET.md.

## Reproduction
Use a separate working copy of Desktop/Billu including the local benchmark and candidate folders. Keep the original user profile paths for V5, V6, H008, field and the original 100K source archive. Run from Desktop/Billu in PowerShell.
    $py = Join-Path $HOME 'Billu-Nano\.venv\Scripts\python.exe'
    & $py -B '14 Training data/CP08-v05/build.py'
    python -B '14 Training data/CP08-v05/assemble.py'
Use a fresh CP08-100K-v05 output directory. screen-cache.json is a derived local cache. Verify counts.json and artifacts.json. The final JSONL digest should match. ZIP timestamp metadata may differ after rebuilding. No installs or training required. Use archived scripts with original frozen H022 assets. No private benchmark texts belong in Git.
## Limitations
The screen checks new final prompts against old text, blocked IDs, historical exclusions, and new dialogue history against benchmark references. All combined sequences were verified unique after NFKC case and whitespace normalization of user turns. It does not purge repeated patterns, named-entity variants or common responses. Regional examples are synthetic language hypotheses. A balanced 1000-row sample is included. No human or device performance claim.
