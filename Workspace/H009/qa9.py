from backup import *
import lzma,collections,csv,unicodedata
from collections import Counter,defaultdict
b=P.home()/'OneDrive/Desktop/Billu'
past=n/'Workspace/H008'
hist=(past/'historical.py').read_text(encoding='utf-8-sig')
exec(hist.split('exposed=')[0])
def readrows(p):return [json.loads(l) for l in p.open(encoding='utf-8-sig')]
base=readrows(b/'14 Training data/CP03-v1.2/candidate.jsonl')
trial=readrows(P('review-candidate.jsonl'))
extra=readrows(P('additions.jsonl'))
held=readrows(P('quarantine.jsonl'))
def keymap(rows):return {x['id']:x for x in rows}
assert keymap(base)|keymap(extra)==keymap(trial)|keymap(held)
assert len(keymap(trial))==len(trial)
assert not keymap(held).keys()&keymap(trial).keys()
assert all(not x['execute'] and not x['context'] for x in extra)
assert all(x['mode']=='refuse' for x in extra if x['label'].startswith('PROHIBITED_'))
assert all(x['mode']=='resolve_contact' and x['slots']['relation'] for x in extra if x['label']=='CALL_CONTACT')
assert all(x['slots']['operator']=='+' for x in extra if x['label']=='CALCULATE')
def groups(rows):
 g=defaultdict(set)
 for x in rows:g[signature(norm(x['text'])),json.dumps(x['context'],sort_keys=True)].add((x['label'],x['mode'],x['execute']))
 return {k:v for k,v in g.items() if len(v)>1}
before=groups(base);after=groups(trial)
print('signature conflicts',len(before),len(after))
assert (signature(norm('बैठ जाओ')),'{}') in before and (signature(norm('बैठ जाओ')),'{}') not in after
assert not set(after)-set(before)
assert not any(x['id']=='98182edcc6a8b901' for x in trial)
assert any(x['id']=='c22252b61b6033e8' and x['mode']=='unavailable' for x in trial)
metrics=json.loads((past/'history.json').read_text())
for k,v in metrics.items():
 p=(b if k=='candidate' else n)/v['source']
 assert sha(p)==v['sha256'],k
models=json.loads((past.parent/'CP04v4/audit.json').read_text())
brains=[k for k in models if k.endswith('brain.bin')]
assert len(brains)==6
for k in brains:
 p=n/k
 assert sha(p)==models[k]['sha256'] and sha(n/'Workspace'/p.relative_to(n).parts[0]/(p.relative_to(n).parts[1]+'.bin'))==sha(p)
rpt=dict(unchanged_sources=len(metrics),baseline_brains=len(brains),before_conflicts=len(before),after_conflicts=len(after),additional_labels=len(set(x['label'] for x in extra)),original_unchanged=True)
P('verification.json').write_text(json.dumps(rpt,indent=2))
print(rpt)
