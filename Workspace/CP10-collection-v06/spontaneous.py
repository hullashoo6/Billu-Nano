from prepare import *
def extract(key):
 source=root/(key+'.parquet')
 assert digest(source)==json.loads(source.with_suffix('.json').read_text())['sha256']
 out=root/key
 out.mkdir(exist_ok=True)
 old,blocked,_=load_exclusions()
 db=duckdb.connect()
 db.execute('set threads=1')
 db.execute("set preserve_insertion_order=true")
 cur=db.execute("""select audio.bytes,hinglish_mixed_scripts,age_group,scenario,task_name,state,speaker_id,verbatim,unsanitized_verbatim from read_parquet(?)""",[str(source)])
 stats=collections.Counter()
 with (out/'index.tmp').open('w',encoding='utf8') as index:
  for n,(audio,text,age,mode,task,state,speaker,vt,raw) in enumerate(iter(cur.fetchone,None)):
   stats['scanned']+=1
   text=(text or '').strip()
   markers=re.findall(r'<([^>]{1,40})>|\[([^\]]{1,40})\]',str(raw or vt).casefold())
   tags=list(set((x or y).strip() for x,y in markers))
   clean=re.sub(r'<[^>]+>|\[[^\]]+\]',' ',text)
   token=norm(clean)
   if not speaker or len(clean.split())<4 or token in blocked or not re.search('[ऀ-ॿ]',clean) or not re.search('[a-zA-Z]{2}',clean):continue
   if re.search(r'\d{5}|@|https?://|<pii|redact|phone_number|person_name',text,re.I):continue
   try:x,sr=sf.read(io.BytesIO(audio),dtype='int16')
   except Exception:stats['decode_fail']+=1;continue
   if x.ndim!=1 or sr!=16000 or not 1.5<=len(x)/sr<=30:
    stats['duration_or_format']+=1;continue
   y=x.astype(float)/32768
   if np.sqrt(np.mean(y*y))<.002 or (abs(y)>.999).mean()>.01:continue
   sig=sha(x.astype('<i2').tobytes())
   if sig in old:continue
   old.add(sig);blocked.add(token)
   item=dict(source_key=key,row=n,pcm_sha256=sig,transcript=text,seconds=len(x)/sr,state=state,
    age_group=age,scenario=mode,task=task,speaker_hint=sha(str(speaker).encode()),tags=sorted(tags),
    review_status='QUARANTINE',training_cleared=False)
   sf.write(out/(sig+'.wav'),x,sr,subtype='PCM_16')
   index.write(json.dumps(item,ensure_ascii=False)+'\n')
   stats['passed']+=1
 (out/'index.tmp').replace(out/'index.jsonl')
 (out/'stats.json').write_text(json.dumps(stats))
 print(key,stats,flush=True)
if __name__=='__main__':
 import time
 for key in ['i46','i21','i3']:
  for _ in range(240):
   if (root/(key+'.json')).exists():break
   time.sleep(5)
  extract(key)