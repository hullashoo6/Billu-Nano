from recover import *
import shutil,tempfile
def freeze():
 report=json.loads((D/'report.json').read_text());full=set(norm(x) for x in held(root) if x)
 for k,texts in recovered():full.update(norm(t) for t in texts if t)
 assert digest('\n'.join(sorted(full)))==report['set_hash'] and len(full)==71709
 b=root/'14 Training data';out=b/'CP08-review-v03'
 cases=list(csv.DictReader((D/'companion.psv').open(encoding='utf8'),delimiter='|'))
 extra={norm(r[key]) for r in cases for key in ('prior','user') if r[key]}
 (out/'exclude.sha256').write_text('\n'.join(sorted(map(digest,full|extra)))+'\n')
 combined=full|extra
 manifest=json.loads((D/'manifest.json').read_text())
 for ver,source in [('v01','CP08-pilot-v01/pilot.jsonl'),('v02','CP08-review-v02/candidates.jsonl')]:
  keep=set((out/(ver+'-retained.ids')).read_text().split())
  blocked=set(json.loads((D/(ver+'-hold.json')).read_text()))
  assert not keep&blocked and len(keep)==manifest[ver]['kept']
  p=b/source
  assert hashlib.sha256(p.read_bytes()).hexdigest()==manifest[ver]['source_sha']
  with (out/(ver+'-filtered.jsonl')).open('w',encoding='utf8',newline='\n') as f:
   for line in p.open(encoding='utf8'):
    r=json.loads(line)
    if r['id'] in keep:
     assert not ({norm(r['inputs']['text']),*map(norm,r['inputs']['prior_user'])}&combined)
     f.write(line);keep.remove(r['id'])
  assert not keep
 print('reserved plus companion',len(full|extra))
if __name__=='__main__':freeze()