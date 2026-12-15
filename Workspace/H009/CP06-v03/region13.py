from get13 import *
import duckdb,io,numpy as np,soundfile as sf,scipy.signal,re,os,subprocess as sp,unicodedata
from score13 import score,norm
db=duckdb.connect(config={'threads':1,'memory_limit':'1600MB'})
k='Rural_Women_Bhojpuri'
m=json.loads((d/(k+'.json')).read_text())['files'][0]
f=tmp/k/P(m['rfilename']).name
assert 'benchmark' in f.name and hashlib.file_digest(f.open('rb'),'sha256').hexdigest()==m['lfs']['sha256']
db.execute(f"create view reg as select row_number() over() as rownum,* from '{f.as_posix()}'")
cols=[x[0] for x in db.execute('describe reg').fetchall()]
print(cols,flush=True)
print(db.execute('select language,lang,count(*),count(distinct speaker_id),count(distinct district) from reg group by all').fetchall(),flush=True)
known=set()
for file in [P('review-candidate.jsonl'),P('CP06-v02/hi-train.jsonl'),P('CP06-v02/family-review.jsonl')]:
 for l in file.open(encoding='utf-8-sig'):known.add(' '.join(norm(json.loads(l)['text'])))
pool=db.execute("select rownum,language,lang,speaker_id,district,text,duration from reg where duration between 2 and 7 order by md5(cast(rownum as varchar))").fetchall()
want=[];people=set();districts=set();refs=set()
for passnum in range(2):
 for i,language,lang,person,district,t,duration in pool:
  ref=' '.join(norm(t))
  if len(want)>=10:break
  if len(ref.split())<4 or ref in known or ref in refs or re.search(r'[0-9०-९@]',t):continue
  if person and person in people:continue
  if passnum==0 and district in districts:continue
  want.append((i,t));refs.add(ref);districts.add(district)
  if person:people.add(person)
assert len(want)>=3
print('selected',len(want),len(people),len(districts),flush=True)
audio=dict(db.execute('select rownum,audio.bytes from reg where rownum in ('+','.join(str(i) for i,t in want)+')').fetchall())
a=P.home()/'AndroidStudioProjects/HindiPhoneAssistant'
adb=str(P(os.environ['LOCALAPPDATA'])/'Android/Sdk/platform-tools/adb.exe')
def run(*args,raw=None):
 return sp.check_output([adb,*args],input=raw).decode('utf8').strip()
def shell(*args):return run('shell',*args)
assert shell('getprop','ro.product.model')=='SM-M055F'

def priv(*args):return shell('run-as','app.sahayak',*args)
priv('mkdir','-p','cache/fixture47')
assert not priv('ls','cache/fixture47')
records=[]
for idx,(i,ref) in enumerate(want):
 wave,sr=sf.read(io.BytesIO(audio[i]));assert wave.ndim==1
 if sr!=16000:wave=scipy.signal.resample_poly(wave,16000,sr)
 filename='sample%d.pcm'%idx
 pcm=(np.clip(wave,-1,1)*32767).astype('<i2').tobytes()
 (tmp/filename).write_bytes(pcm)
 remote='/data/local/tmp/billu47_'+filename
 run('push',str(tmp/filename),remote)
 try:shell('cat '+remote+' | run-as app.sahayak tee cache/fixture47/'+filename+' >/dev/null')
 finally:shell('rm',remote)
 assert priv('toybox','sha256sum','cache/fixture47/'+filename).split()[0]==hashlib.sha256(pcm).hexdigest()
 records.append(dict(file=filename,row=i,ref=ref))
(d/'regional.json').write_text(json.dumps(records,ensure_ascii=False),encoding='utf8')
print('ready',len(records),flush=True)
out=shell('am','instrument','-w','-e','class','app.sahayak.ui.Names47','app.sahayak.test/androidx.test.runner.AndroidJUnitRunner')
print(out[-400:],flush=True)
assert 'OK (1 test)' in out
score('regional')
for r in records:priv('rm','cache/fixture47/'+r['file'])
priv('rm','cache/names47.tsv')
print(shell('am','start','-W','-n','app.sahayak/.ui.MainActivity'))
