from speech_commands import *
with open('spoken.jsonl','w',encoding='utf8') as out:
 for l in open('pairs.tsv',encoding='utf8'):
  k,a,t,*ctx=l.rstrip().split('\t')
  pcm=synth(t,165)
  print(json.dumps([k,a,t,json.loads(ctx[0]) if ctx else {},decode(pcm)],ensure_ascii=False),file=out,flush=True)
