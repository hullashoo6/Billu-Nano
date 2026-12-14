from wrap import *
import lzma
base=b/'14 Training data/CP03-v1.2'
def pack():
 original=base/'candidate.jsonl'
 assert sha(original)=='50057666f8925da7fbb04ab968c16406331e016e22259d25e6bf0d0b05099dda'
 assert not secret.search(original.read_bytes())
 z=P('candidate.jsonl.xz')
 z.write_bytes(lzma.compress(original.read_bytes(),preset=4))
 assert hashlib.sha256(lzma.decompress(z.read_bytes())).hexdigest()==sha(original)
 print('candidate bytes',z.stat().st_size)
 for folder,items in [('candidate-tools',base.glob('*')),('rules',(b/'04 Release rules').glob('*')),('bench-tools',(b/'02 Benchmarks/CP02-v0.4').glob('*'))]:
  P(folder).mkdir(exist_ok=True)
  for src in items:
   if not src.is_file() or src.suffix not in ('.py','.md','.csv') or src.stat().st_size>500000:continue
   if folder=='bench-tools' and src.suffix=='.csv':continue
   if secret.search(src.read_bytes()):continue
   shutil.copy2(src,P(folder)/src.name)
 for x in ['00 GPT PROMPT.txt','01 Requirements/Automatic-model-delivery.md','03 Handoffs/H007/STANDING-RULES.md','03 Handoffs/H007/RESUME.txt']:
  shutil.copy2(b/x,P('rules')/P(x).name)
 files='backup.py native.py CMakeLists.txt bridge.cpp restart.py historical.py lineage.py review.py history.json lineage.json coverage.csv clusters.csv benchmark-review.csv instinct.json candidate.jsonl.xz candidate-tools rules bench-tools paired.txt selective.txt change.md'.split()
 git(q,'add','--',*files)
 git(q,'commit','-m','Archive CP05 reproducible lineage audit, synthetic candidate, native build and comparison evidence')
 print(git(q,'rev-parse','HEAD'),flush=True)
 publish(n,'Billu-Nano','master')
if __name__=='__main__':pack()
