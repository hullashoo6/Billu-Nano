from get13 import *
for name in ['gooftagoo','fleurs','Rural_Women_Bhojpuri','muril-base-cased','Qwen2.5-1.5B-Instruct','oasst1']:
 info=json.loads((d/(name+'.json')).read_text())
 repo,rev=info['base'].removeprefix('https://huggingface.co/').rstrip('/').split('/resolve/')
 if not repo.startswith('datasets/'):repo='models/'+repo
 paths=[x['rfilename'] for x in info['files']]
 grab(repo,lambda x:x in paths,rev)
