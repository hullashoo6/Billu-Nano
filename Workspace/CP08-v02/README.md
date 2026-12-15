# H020 | 15 December 2026 | CP08 partial
25,000 NEW synthetic review candidates across 25 intent classes. Exactly 500 Devanagari and 500 Roman examples each. 103 bilingual patterns. 20,091 distinct base phrases before optional greetings. Separate from the hash-locked H019 pilot. No new examples approved for training. No device, model or deployment changes.
Rule-based text-only route and mode check matched 25000/25000 after rule corrections. Independent native review 0/25000. No accuracy claim. CP02 and H019 holds enforced. TF-IDF screen against 70624 available normalized references. Legacy 71693-reference collection not reconstructed fully.
Next obtain blinded native review of 14 Training data/CP08-review-v02/blind.csv, resolve disagreements and restore legacy exclusions before training. Keep CP05, CP049b and regional testing open. See 08/v02/README.md.

## Scope and reproducibility
This separate review pool uses newly authored paired Hindi and Roman templates with synthetic slots. No source from the CP06 hold list or previously parked candidates is imported for training. All rows are non-executing and training is blocked. H019 remains the only scoped pilot. Do not combine the two files without a separate deduplication, coverage and authorization review. The local candidates and form are outside Git and the portable ZIP. Preserve previous outputs.
Copy 08/v02 to a fresh directory. From that directory with Billu-Nano's existing Windows virtual environment and the full desktop inputs run the following in PowerShell.
    $root = Join-Path ([Environment]::GetFolderPath('Desktop')) 'Billu'
    $py = Join-Path $HOME 'Billu-Nano\.venv\Scripts\python.exe'
    & $py -B screen.py $root ./new-review
    python -B blind.py ./new-review
    python -B score.py ./new-review ./new-review/blind.csv
Use screen.py as the entry point, never generate.py alone. The held reference files remain on the original desktop. Compare the results against the original manifest and screen.json. The scoring tool enforces the frozen candidate digest. Different environments can change borderline floating point results. Do not overwrite completed forms.
## Exclusions
Check pinned CP02 inputs and gold, CP03 candidate, H019 pilot and all CP05 additions. Enforce CP07 one-token mask on sequences of four or more words, punctuation-normalized exact exclusions and H019 blocked, held and quarantined IDs by text. Screen user phrases, base prompts and prior turns. Cosine screen uses normalized word-boundary character 3-4 grams and smoothed IDF. Exclude scores >=0.85. 68 normalized forms replaced in two rounds. Maximum retained score 0.848770. Available CP02, prior diagnostics, H008, V5 and V6 reference files are listed in screen. Original patch files including dialogue and instinct evaluation files remain missing. Do not infer full semantic independence or merge into a benchmark.
## Review protocol
Give a native reviewer a copy of blind.csv and the label vocabulary below only. Record a pseudonymous reviewer code, predicted route and mode, and whether wording sounds natural (yes/no). Flag ambiguity, slot errors, unsuitable name choices and regional differences in comment. Score a copy with score.py. Adjudicate disagreements and comments separately. No automated promotion. Keep sibling patterns and slot variants together during splitting. No region or speech coverage inferred from place names or Roman script.
Routes
APP_INFO APP_NOTIFICATION_SETTINGS BILL_SHARE CALCULATE CALENDAR_DAY CALL_CONTACT CORRECT_CONTACT CORRECT_TIME CREATE_REMINDER DATE_SHIFT DISCOUNT_PRICE FIND_APP_IN_STORE NEWS_SEARCH NO_ACTION OPEN_APP SEND_SMS SEND_WHATSAPP SET_ALARM SHOW_CONTACT SOCIAL_FEELINGS SOCIAL_NAME START_TIMER TIME_AFTER TIP_AMOUNT WEATHER_SEARCH
Modes
candidate, clarify, reply, resolve_contact, revise_pending, withhold
## Interpretation
The second pass consumes only visible text and prior user history. Its rules were developed with access to the template design and corrected after inspection for Hindi name boundaries and Roman place names. Agreement does not measure independent human judgments, generalization, risk accuracy or slot completeness. Risk is a proposed tier. Mentions are surface strings for app (a), person (p), previous person (q), city (c), body or clause (b), time (t), old time (u), numeric variables (n,m) and date. Treat these as review fields only. They are not complete device arguments. Phone and message requests still need live consent and contact resolution.
