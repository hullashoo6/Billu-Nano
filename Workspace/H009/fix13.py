from final9 import *
import io
base=old
new=h/'H013'
archive=h/'Billu-Transfer-H013.zip'
receipt=read(h/'H013-verification.txt').strip()
assert sha(archive) in receipt
verify=run(new,sys.executable,'pack.py')
code=read(q/'close13.py').replace("s.index(':csv.writer(fp).writerow')","s.index(':csv.writer(fp).writerow([')")
put(q/'close13.py',code)
exec(code[:code.index('for name in [\'regional.json\'')])
new=h/'H013'
assert len(measurements)==23
reg=b/'06 Experiments/REGISTER.csv'
payload=reg.read_bytes()
tracker=(new/'TRACKER.csv').read_bytes()[3:]
previous=payload[:5200]
assert payload==previous+tracker*len(measurements)
assert previous.endswith(b'H012/06/v02\r\n')
(h/'REGISTER-before-H013.csv').write_bytes(previous)
out=io.StringIO(newline='')
csv.writer(out).writerows(['2026-12-15','CP06','H013',task,x,y,'H013/06/v03'] for task,x,y in measurements)
tmp=reg.with_suffix('.repaired')
tmp.write_bytes(previous+out.getvalue().encode())
assert tmp.read_bytes().startswith(previous) and read(tmp).count('H013/06/v03')==23
tmp.replace(reg)
print('Restored all original bytes and appended 23 measurement rows',flush=True)
note='H013 register repair verified. The pack helper accidentally appended 23 full trackers to the experiment register. Verified the suffix byte for byte, preserved all 5200 original bytes, replaced only the erroneous suffix with 23 measurements and corrected the helper.'
append(b/'05 Decisions/LOG.md',note)
append(q/'RESTORE.md',note)
shutil.copy2(reg,q/'REGISTER-H013.csv')
git(q,'add','-f','--','REGISTER-H013.csv','fix13.py')
s=read(q/'close12.py')
s=s[s.index("start=b/'00 START"):].replace('H012','H013').replace('06/v02','06/v03').replace('close12.py','close13.py')
exec(s)
