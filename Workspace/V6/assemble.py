import json,base64,lzma
from pathlib import Path as P
s=P('model.py').read_text().split('def improve')[0]+P('model.py').read_text().split('return count\n')[1].split('def expand')[0]
s+=P('infer.py').read_text().split("if __name__")[0].replace('from model import feats','')
s+=P('voice.py').read_text().split("if __name__")[0].replace('from infer import Billu','').replace('from model import feats,norm','')
s+='\nrows=json.loads(lzma.decompress(__import__("base64").b64decode("'+base64.b64encode(lzma.compress(P('guarddata.json').read_bytes())).decode()+'")))\n'
s+=P('fit.py').read_text()
compile(s,'train','exec')
P('voice_train.py').write_text(s)
meta=dict(id='hullashb/billu-v6-voice-check',title='Billu V6 Voice Check',code_file='voice_train.py',language='python',kernel_type='script',is_private=True,enable_gpu=False,enable_internet=False,kernel_sources=['hullashb/billu-sequence-v6-'+str(n) for n in [20,30,40]],dataset_sources=[],competition_sources=[])
P('kernel-metadata.json').write_text(json.dumps(meta))
