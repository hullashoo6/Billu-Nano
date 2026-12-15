from get13 import *
name='datasets/ai4bharat/Rural_Women_Bhojpuri'
r=json.load(u.urlopen('https://huggingface.co/api/'+name+'?blobs=true'))
files=sorted((i['size'],i['rfilename']) for i in r['siblings'] if 'synthetic' not in i['rfilename'] and i['rfilename'].endswith('.parquet'))
print(files[:5],flush=True)
if files and files[0][0]<650000000:grab(name,lambda f:f==files[0][1],r['sha'])
