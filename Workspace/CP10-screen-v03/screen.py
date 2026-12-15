"""CP10 full-ledger screening. Never grants permission to train."""
import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from consented_enrollment import eligibility

FLAGS = ('training_consent_verified training_rights_verified consent_for_audio_retention '
         'speaker_identity_verified household_identity_verified independent_transcript_reviewed '
         'language_verified directed_to_assistant').split()
DIMS = 'literacy age_band gender region speed disfluency noise topic'.split()


def codes(path, allow_empty=False):
    lines = path.read_text(encoding='utf-8-sig').splitlines()
    result = {s.strip().casefold() for s in lines if s.strip()}
    if not result and not allow_empty:
        raise ValueError('Missing CP02 exclusions')
    return result


def screen(rows, speakers, homes, revoked):
    if not speakers or not homes or revoked is None:
        raise ValueError('Exclusion and revocation ledgers required')
    rows = [dict(r) for r in rows]
    links = defaultdict(set)
    hashes = Counter()
    for r in rows:
        for k in ('id','speaker_code','household_code','training_consent_id'):
            if not isinstance(r.get(k), str) or not r[k].strip():
                raise ValueError('Missing identifier: '+k)
            r[k] = r[k].strip().casefold()
        if r.get('consent_expiry') is not None and not isinstance(r['consent_expiry'], str):
            raise ValueError('Invalid expiry type')
        links[r['speaker_code']].add(r['household_code'])
        hashes[str(r.get('pcm_sha256')).lower()] += 1
    normalize = lambda xs: {s.strip().casefold() for s in xs}
    decisions = list(eligibility(rows, normalize(speakers), normalize(homes), normalize(revoked)))
    coverage = {k: Counter() for k in DIMS}
    reasons = Counter()
    splits = Counter()
    for r, d in zip(rows, decisions, strict=True):
        bad = set(d['reason_codes'])
        for k in FLAGS:
            if r.get(k) is not True:
                bad.add('require_true_'+k)
        for k in ('bystander_present','contains_sensitive_data','augmented'):
            if r.get(k) is not False:
                bad.add('require_false_'+k)
        for k in ('source_license_url','transcript_auditor_identity','transcript','transcriber_code'):
            if not isinstance(r.get(k),str) or not r[k].strip():
                bad.add('missing_'+k)
        reviewer = str(r.get('transcript_auditor_identity')).strip().casefold()
        if reviewer in (r['speaker_code'],str(r.get('transcriber_code')).strip().casefold()):
            bad.add('reviewer_not_independent')
        if len(links[r['speaker_code']]) != 1:
            bad.add('multiple_households')
        digest = str(r.get('pcm_sha256')).lower()
        if not re.fullmatch('[0-9a-f]{64}',digest) or hashes[digest] != 1:
            bad.add('invalid_or_duplicate_pcm')
        if 'split' in r and r['split'] != d['provisional_split']:
            bad.add('split_mismatch')
        d.update(reason_codes=sorted(bad), eligibility='BLOCKED' if bad else 'REVIEW_ONLY',
                 training_cleared=False)
        if bad:
            reasons.update(bad)
            d['provisional_split'] = None
        else:
            splits[d['provisional_split']] += 1
            for k in DIMS:
                coverage[k][str(r.get(k) or 'unknown')] += 1
    return decisions, dict(submitted=len(rows), review_only=sum(splits.values()),
                           blocked=len(rows)-sum(splits.values()), training_cleared=0,
                           target=10000, splits=splits, reasons=reasons, coverage=coverage)


def run(root, output):
    rows = [json.loads(s) for s in (root/'full.jsonl').read_text(encoding='utf-8-sig').splitlines() if s.strip()]
    decisions, report = screen(rows, codes(root/'cp02-speakers.txt'),
                               codes(root/'cp02-homes.txt'), codes(root/'revoked.txt', True))
    output.mkdir(parents=True, exist_ok=False)
    (output/'private.jsonl').write_text(''.join(json.dumps(d)+'\n' for d in decisions),encoding='utf8')
    (output/'summary.json').write_text(json.dumps(report,indent=2),encoding='utf8')
    print({k:report[k] for k in ('submitted','review_only','blocked','training_cleared')})


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('root',type=Path)
    parser.add_argument('output',type=Path)
    args = parser.parse_args()
    run(args.root,args.output)
