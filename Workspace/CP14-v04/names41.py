from pathlib import Path as P
import sys,json,os
here=P(__file__).resolve().parent
v=here.parent/'CP12-v04'
sys.path.insert(0,str(v))
from paired import *
here=P(__file__).resolve().parent
names='राहुल शर्मा|राहुल वर्मा|नेहा|रीमा|रिमा|सीमा|सिमा|शिवानी|वंदना|विकास|कमला|ज़ोया|आरव|निखिल|ऋषि|सौरभ|गौरव|श्रेया|लक्ष्मी|मोहम्मद आरिफ़|अमन|अमित|अमिता|सुमित|स्मिता|अनुष्का|प्रिया|प्रियांका|गुरप्रीत|कार्तिक'.split('|')
assert len(set(names))==30
if __name__=='__main__':
 assert os.environ.get('ANDROID_SERIAL')
 synth=(v/'synth37.py').read_text(encoding='utf8')
 synth=synth[:synth.index('items=')]+synth[synth.index('def pcm'):synth.index('for t in items:')]
 exec(synth.replace('generated37','names41'))
 for name in names:add(name+' को फोन करो',pcm(name+' को फोन करो'),'name')
 sample=data
 assert len({x['pcm_sha256'] for x in sample})==30
 (out/'manifest.json').write_text(json.dumps(sample))
 def wav(x):return out/(x['pcm_sha256']+'.wav')
 runner=(v/'mobile2.py').read_text(encoding='utf8').replace('from paired import *','').replace("['platform','vosk','vaani']","['vosk','vaani']").replace("'phone_'","'names41_'")
 runner=runner.replace('for _ in range(120):',"""assert sha(apk)==json.loads((v/'device.json').read_text())['apk']
assert 'mMode=MODE_NORMAL' in shell('dumpsys','audio')
assert 'READ_CONTACTS' not in perm and 'CALL_PHONE' not in perm
shell('input','keyevent','KEYCODE_WAKEUP')
for _ in range(1):""").replace("time.sleep(3)\ncheck()","raise RuntimeError('probe in use')\ncheck()")
 exec(runner)

