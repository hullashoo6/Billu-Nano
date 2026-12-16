from pathlib import Path
import hashlib,json,re,io,sys,collections,unicodedata
import duckdb,numpy as np,soundfile as sf
root=Path.home()/'Billu-CP10-private-v04'
here=Path(__file__).resolve().parent
def norm(s):
 return re.sub(r'[\W_]+','',unicodedata.normalize('NFKC',s).casefold(),flags=re.UNICODE)
def rows(p):
 with p.open(encoding='utf-8-sig') as fd:
  for line in fd:yield json.loads(line)
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def load_exclusions():
 prev=list(rows(Path('15 Diagnostics/CP10-v01/combined-private-inventory.jsonl')))
 assert len(prev)==1086
 excluded={i['pcm_sha256'] for i in prev}
 gold=list(rows(Path('02 Benchmarks/CP02-v0.4/gold.jsonl')))
 texts={norm(i['text']) for i in gold}|{norm(i['transcript']) for i in prev}
 assert len(texts)>1000
 return excluded,texts,len(gold)
def prepare(key):
 p=root/(key+'.parquet')
 meta=json.loads(p.with_suffix('.json').read_text())
 assert digest(p)==meta['sha256'] and '/train-' in meta['file']
 old,blocked,total=load_exclusions()
 stats=collections.Counter()
 is_m=key.startswith('m')
 fields='speaker_id,ratio_english_words' if is_m else 'state,languages'
 db=duckdb.connect()
 db.execute("set threads=2")
 cur=db.execute(f"select audio.bytes,transcript,{fields} from read_parquet(?)",[str(p)])
 output=root/key
 output.mkdir(exist_ok=True)
 with (output/'index.tmp').open('w',encoding='utf8') as f:
  for idx,(blob,text,group,value) in enumerate(iter(cur.fetchone,None)):
   stats['scanned']+=1
   text=(text or '').strip()
   clean=re.sub('<[^>]+>',' ',text)
   token=norm(clean)
   if not token or token in blocked or len(clean.split())<4 or re.search(r'\d{6}|@|https?://',clean):
    stats['text_reject']+=1;continue
   if is_m and not (group and re.search('[A-Za-z]{2}',clean) and re.search('[ऀ-ॿ]',clean) and 0.02<float(value or 0)<0.95):
    stats['not_mixed']+=1;continue
   try:
    x,sr=sf.read(io.BytesIO(blob),dtype='int16')
   except Exception:
    stats['decode_error']+=1;continue
   if sr!=16000 or x.ndim!=1 or not 1.5<=len(x)/sr<=30:
    stats['format_duration']+=1;continue
   y=x.astype(float)/32768
   rms=float(np.sqrt(np.mean(y*y)))
   if rms<.002 or np.mean(abs(y)>.999)>.01:
    stats['level_reject']+=1;continue
   sig=sha(x.astype('<i2').tobytes())
   if sig in old:stats['existing_pcm']+=1;continue
   if token in blocked:continue
   old.add(sig);blocked.add(token)
   tags=re.findall(r'<([^>]+)>',text.lower())
   noise=any(re.search(r'noise|horn|traffic|vehicle|wind|music|background|motor|siren',t) for t in tags)
   item=dict(source_key=key,row=idx,pcm_sha256=sig,transcript=text,seconds=len(x)/sr,
    state=None if is_m else group,speaker_hint=sha(str(group).encode()) if is_m else None,
    english_ratio=value if is_m else None,noise_tag=noise,tags=tags,
    review_status='QUARANTINE',training_cleared=False)
   sf.write(output/(sig+'.wav'),x,sr,subtype='PCM_16')
   f.write(json.dumps(item,ensure_ascii=False)+'\n')
   stats['passed']+=1
   stats['noise']+=int(noise)
 (output/'index.tmp').replace(output/'index.jsonl')
 counts=collections.Counter((i['state'] or i['speaker_hint']) for i in rows(output/'index.jsonl'))
 print(key,stats,len(counts),counts.most_common(6) if not is_m else sorted(counts.values())[-4:])
 (output/'stats.json').write_text(json.dumps(stats))
if __name__=='__main__':
 for key in sys.argv[1:]:prepare(key)
