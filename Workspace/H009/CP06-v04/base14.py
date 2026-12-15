from final9 import *
import re,csv
src=q/'CP06-v04'
src.mkdir(exist_ok=True)
ui=a/'app/src/main/java/app/sahayak/ui'
dialogs=read(ui/'BilluDialogue.kt')
forms=[]
for key,expressions,answers in re.findall(r'Triple\("([^"]*)","([^"]*)","([^"]*)"\)',dialogs):
 for t in expressions.split('|'):forms.append(dict(text=t,topic=key,replies=answers.split('|'),execute=False,source='H014 authored companion',training=False))
assert len(forms)>100 and len({r['text'] for r in forms})==len(forms)
put(src/'authored.jsonl',''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in forms))
print('authored',len(forms),len({r['topic'] for r in forms}),len({s for r in forms for s in r['replies']}))
assets=b/'17 External resources/CP06-v04-local'
di=json.loads(read(q/'dialogue14.json'))
assert sha(assets/'conversation-review.jsonl')==di['sha256']
for f in ['dialogue14.json','more14.py','base14.py']:shutil.copy2(q/f,src/f)
print('review',di['records'],di['turnPairs'])
