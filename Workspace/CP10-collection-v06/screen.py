from prepare import *
import csv,wave,concurrent.futures as cf
pilot=root/'pilot-5000'
review=root/'review-v06'
review.mkdir(exist_ok=True)
def normal(s):
 return ''.join(c for c in unicodedata.normalize('NFC',re.sub('<[^>]+>',' ',s).casefold()) if unicodedata.category(c)[0] in 'LMN')
def audit(i):
 sig=i['pcm_sha256']
 assert re.fullmatch('[0-9a-f]{64}',sig)
 with wave.open(str(root/i['source_key']/(sig+'.wav')),'rb') as f:
  assert (f.getnchannels(),f.getsampwidth(),f.getframerate())==(1,2,16000)
  pcm=f.readframes(f.getnframes())
 assert sha(pcm)==sig
 a=np.frombuffer(pcm,dtype='<i2').astype(float)/32768
 sec=len(a)/16000
 assert abs(sec-i['seconds'])<.001 and i['training_cleared'] is False
 power=np.sqrt((a[:len(a)//320*320].reshape(-1,320)**2).mean(1))
 flags=[]
 if (power<.003).mean()>.35:flags.append('quiet_over_35pct')
 if (abs(a)>.999).mean()>.001:flags.append('peak_over_0.1pct')
 if max(power)<.03:flags.append('low_peak_frame')
 if sec<2:flags.append('under_2s')
 if not 2<=len(normal(i['transcript']))/sec<=24:flags.append('text_rate')
 return sig,flags
def screen(key):
 src=root/key/'index.jsonl'
 target=review/(key+'.json')
 if target.exists():return
 with cf.ThreadPoolExecutor(2) as pool:result=dict(pool.map(audit,rows(src)))
 tmp=target.with_suffix('.tmp')
 tmp.write_text(json.dumps(result));tmp.replace(target)
 print(key,len(result),sum(not x for x in result.values()),flush=True)
if __name__=='__main__':
 for key in sys.argv[1:]:screen(key)
