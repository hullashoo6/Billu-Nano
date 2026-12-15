from get13 import *
import csv,sys,time,torch
from transformers import AutoTokenizer,AutoModel,AutoModelForCausalLM
torch.set_num_threads(3)
r=list(csv.DictReader(open('CP06-v02/results.csv',encoding='utf-8-sig')))[:54]
labels=[x['expected'] for x in r[:9]]
assert len(set(labels))==9
texts=[x['text'] for x in r]
name=sys.argv[1]
p=tmp/name
m=json.loads((d/(name+'.json')).read_text())
for x in m['files']:
 if 'lfs' in x:assert hashlib.file_digest((p/x['rfilename']).open('rb'),'sha256').hexdigest()==x['lfs']['sha256']
tok=AutoTokenizer.from_pretrained(p,local_files_only=True)
start=time.time()
with torch.inference_mode():
 if name.startswith('muril'):
  model=AutoModel.from_pretrained(p,local_files_only=True,weights_only=True).eval()
  batch=tok(texts,padding=True,return_tensors='pt')
  mask=batch.attention_mask.unsqueeze(-1)
  v=torch.nn.functional.normalize((model(**batch).last_hidden_state*mask).sum(1)/mask.sum(1))
  pred=(v[9:]@v[:9].T).argmax(-1).tolist()
 else:
  model=AutoModelForCausalLM.from_pretrained(p,local_files_only=True,torch_dtype='auto').eval()
  prompt='Select the closest intent for a Hindi or Hinglish command. Reply with one digit only.\n'+'\n'.join(str(i)+' '+labels[i]+' '+texts[i] for i in range(9))+'\nCommand: '
  ids=[tok.encode(str(i),add_special_tokens=False)[0] for i in range(9)]
  pred=[]
  tok.padding_side='left'
  for j in range(9,54,5):
   msgs=[tok.apply_chat_template([dict(role='user',content=prompt+t)],tokenize=False,add_generation_prompt=True) for t in texts[j:j+5]]
   batch=tok(msgs,padding=True,return_tensors='pt')
   y=model(**batch,logits_to_keep=1,use_cache=False).logits[:,0,ids]
   pred.extend(y.argmax(1).tolist());print('finished',len(pred),flush=True)
ans=[dict(group=t['set'],text=t['text'],goal=t['expected'],prediction=labels[i],correct=labels[i]==t['expected']) for t,i in zip(r[9:],pred,strict=True)]
(d/(name+'-results.json')).write_text(json.dumps(ans,ensure_ascii=False,indent=1),encoding='utf8')
print(name,sum(a['correct'] for a in ans),[sum(a['correct'] for a in ans[i:i+9]) for i in range(0,45,9)],time.time()-start)
