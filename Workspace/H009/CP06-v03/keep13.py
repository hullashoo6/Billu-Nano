from get13 import *
import duckdb
assets=P.home()/'OneDrive/Desktop/Billu/17 External resources/CP06-v03-local/FLEURS-hi'
assets.mkdir(parents=True,exist_ok=True)
db=duckdb.connect(config={'memory_limit':'1400MB','threads':1})
db.execute("create view clips as select * from 'tmp13/fleurs/*.parquet'")
recs=json.loads((d/'clips.json').read_text(encoding='utf8'))
files={x['source']:x['file'].replace('pcm','wav') for x in recs}
info={}
for src,wav in db.execute('select path,audio.bytes from clips where path in ('+','.join(['?']*len(files))+')',list(files)).fetchall():
 assert wav[:4]==b'RIFF'
 out=assets/files[src]
 out.write_bytes(wav);info[out.name]=hashlib.sha256(wav).hexdigest()
assert len(info)==7
(d/'sample-digests.json').write_text(json.dumps(info,indent=1))
(assets/'ATTRIBUTION.txt').write_text('Google FLEURS, Conneau et al., Hindi validation. CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ . Seven audio members extracted from original parquet, renamed. Sources and transcriptions in clips.json. '+json.loads((d/'fleurs.json').read_text())['base'])
shutil.copy2(d/'clips.json',assets/'clips.json')
print('Verified samples',len(info))
