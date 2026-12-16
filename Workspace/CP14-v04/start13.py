from names41 import *
assert os.environ.get('ANDROID_SERIAL')
exec((v/'mobile2.py').read_text().split('for _ in range(120):')[0].replace('from paired import *',''))
assert shell('getprop','ro.product.model')=='SM-M055F'
path=shell('pm','path',pkg).splitlines()[0].removeprefix('package:')
assert shell('sha256sum',path).split()[0]==sha(apk)==json.loads((v/'device.json').read_text())['apk']
rows=json.loads((work/'names41/manifest.json').read_text())
assert len(rows)==30 and get('mode')=='vaani'
rows=json.loads((work/'names41/manifest.json').read_text())
assert 'mMode=MODE_NORMAL' in shell('dumpsys','audio')
assert get('stage')=='vaani clip 17' and not get('vaani17.json')
assert all((work/('names41_'+m)/(x['pcm_sha256']+'.json')).exists() for m,n in [('vosk',30),('vaani',17)] for x in rows[:n])
shell('am','force-stop',pkg)
def private(s):return shell('run-as',pkg,'sh','-c',"'"+s+"'")
private('cd files && mkdir saved && mv *.pcm *.json saved/ && for i in $(seq 0 12); do cp saved/$((i+17)).pcm $i.pcm; done')
remote=private('sha256sum files/*.pcm')
checks={line.split()[1]:line.split()[0] for line in remote.splitlines()}
assert len(checks)==13 and all(checks['files/'+str(i)+'.pcm']==x['pcm_sha256'] for i,x in enumerate(rows[17:]))
shell('input','keyevent','KEYCODE_WAKEUP')
print(shell('am','start','-W','-n',pkg+'/.Main','--es','mode','vaani')[:100])
