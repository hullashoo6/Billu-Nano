from pathlib import Path
import json,csv,shutil,subprocess,sys
p=Path('CP06-v01')
def put(name,s):(p/name).write_text(s,encoding='utf8')
rows=json.loads((p/'sources.json').read_text())
notes="""Assistant text|Map hi-IN alarm and cancellation slots. Keep parallel translations in one split. No audio.
Read speech|Hindi ASR baseline only. Reject as evidence of conversational command success.
Passage QA|Test grounded answers and abstention. Exclude benchmark splits from training.
Transliteration|Candidate Roman Hindi spellings. Generic cc tag insufficient. No pronunciation inference.
Speech and regional variation|Card visible but pinned retrieval denied. Check district balance and consent before audio use.
Instruction and dialogue|Separate underlying collections and inspect each license. Validate real multi-turn repair coverage.
Code switching|Unverified identifier. Do not assume repository exists. Replace with documented source.
Code switching|Check upstream English rights and translated Hindi naturalness with speakers.
Names|NER text only. Require separately consented pronunciation audio. Never match actual contacts.
Encoder|MuRIL frozen embeddings for Hindi and Roman retrieval against lexical baseline. Measure recall at 5 and memory.
Teacher|Qwen 1.5B offline paraphrase candidate only. Audit negation and role swaps blind. Reject invented contacts. No automatic labels.""".splitlines()
with (p/'register.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['source','purpose','review','declared','terms','decision','revision','card URL','card SHA256'])
 for x,n in zip(rows,notes,strict=True):
  tag=x[4] if len(x)==6 else 'unverified'
  terms=next((v for k,v in [('cc-by-4.0','BY'),('apache-2.0','Apache'),('cc0-1.0','Zero')] if k in tag),'unknown')
  w.writerow([x[0],*n.split('|'),tag,terms,'HOLD',*(x[1:4] if len(x)==6 else ['', 'https://huggingface.co/datasets/'+x[0], ''])])
put('pairs.csv','''group,utterance,expected
dialogue,माँ को मिलाओ नहीं रहने दो,cancel pending call
dialogue,माँ को मिलाओ नहीं पापा को,replace target and confirm
instruction,बत्ती जला दे,request light on
instruction,बत्ती मत जला,do not turn on
qa,बीस दिसंबर दो हज़ार छब्बीस को कौन सा दिन है,Sunday 2026-12-20
qa,चौदह दिसंबर दो हज़ार छब्बीस को कौन सा दिन है,Monday 2026-12-14
command,मेरी आवाज़ आ रही है क्या,mic question no volume action
command,फोन की अवाज बढ़ा दो,volume up
regional,तनिक आवाज कम कर दा,volume down
regional,तनिक आवाज कम मत करिहा,no volume change
mixed,अलार्म six AM पे लगा,set six AM
mixed,अलार्म six PM पे लगा,set six PM
names,सीमा को नहीं रीमा को लगाओ,confirm Reema only
names,रीमा को नहीं सीमा को लगाओ,confirm Seema only
roman,kal subah saat baje jaga dena,wake tomorrow seven AM
roman,kal subah saat baje mat jagana,no new alarm or silent deletion
''')
put('check.py',"from pathlib import Path\nimport csv,json,re,hashlib,unicodedata\nroot=Path(__file__).resolve().parent\nrows=json.loads((root/'sources.json').read_text())\nassert len(rows)==len({r[0] for r in rows})==11\nassert sum(len(x)==6 for x in rows)==9\nfor r in rows:\n if len(r)==2:assert '401' in r[1];continue\n assert re.fullmatch('[0-9a-f]{40}',r[1]) and '/'+r[1]+'/' in r[2] and re.fullmatch('[0-9a-f]{64}',r[3])\nwith (root/'register.csv').open(encoding='utf-8-sig') as f:reg=list(csv.DictReader(f))\nassert [r['source'] for r in reg]==[r[0] for r in rows] and all(r['decision']=='HOLD' for r in reg)\nwith (root/'pairs.csv').open(encoding='utf-8-sig') as f:pairs=list(csv.DictReader(f))\nassert len(pairs)==16\nassert len({unicodedata.normalize('NFC',' '.join(r['utterance'].split())) for r in pairs})==16\nassert len(set(r['group'] for r in pairs))==8\nfor a,b in zip(pairs[::2],pairs[1::2]):\n assert a['group']==b['group'] and a['expected']!=b['expected'] and a['expected'] and b['expected']\nprint('9/11 pinned, 11 holds, 16/16 fixture structure, 8 contrast pairs. No runtime inference.')\n")
shutil.copy2('collect6.py',p/'collect6.py')
put('README.md',"""## CP06 v0.1 | external language resources | 14 December 2026

Nine of eleven Hugging Face card requests yielded immutable revisions and SHA256 digests. See register.csv for source URLs, purpose, decision and next check. sources.json preserves retrieval failures and metadata. HTTP 401 for IndicVoices and the proposed google/hinglish_top path leaves access or existence unresolved. No credentials used. No external rows, model weights or recordings imported. All sources held for training and redistribution.

Term keys are preliminary screening only. BY permits commercial reuse and sharing under attribution conditions. Retain authors, source, license URL, notices and modification history. Apache permits commercial reuse and redistribution subject to license copy, changed-file notices, relevant attribution and NOTICE retention. Zero generally allows commercial reuse and redistribution without mandatory credit under the dedication. Preserve provenance anyway. Unknown means no reliance. Check underlying works, privacy, speaker permissions and exact file terms independently. See https://creativecommons.org/licenses/by/4.0/ and https://creativecommons.org/publicdomain/zero/1.0/ and https://www.apache.org/licenses/LICENSE-2.0 .

pairs.csv contains 16 project-authored evaluation prompts in eight contrast groups. Use privately as development diagnostics only. Some deliberately revisit known defects. Keep out of training and independent acceptance scores. Regional spellings require speaker review. Names are fictional. Run with simulated contacts and no device effects. No speech or model accuracy measured. 16/16 structural checks passed. Neither model candidate benchmarked.

Reproduce with Python 3.12. Run python check.py in this folder. Run python collect6.py in a clean copy to write a fresh CP06-v01/sources.json from current upstream heads. Compare revisions before reusing any decision. SHA256 covers raw card bytes only. Preserve the frozen register.

Next review the upstream MASSIVE hi-IN training license and attribution chain first, then inspect alarm and cancellation examples in isolation. Obtain independent regional and pronunciation coverage and check prompt overlap before evaluating models. Keep CP05 frozen approval separate.""")
subprocess.run([sys.executable,str(p/'check.py')],check=True)
