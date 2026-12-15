from pathlib import Path as P
import json,csv,sys,hashlib,collections,random
D=P(__file__).parent
b=P('14 Training data')
out=b/'CP08-review-v03'
def read(f):return f.read_text(encoding='utf-8-sig')
def rows(f):return map(json.loads,f.open(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(f,data):
 with f.open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['id','previous_user','text','route','mode','natural_yes_no','comment','reviewer_code'])
  for r in data:w.writerow([r['id'],' '.join(r['inputs']['prior_user']),r['inputs']['text'],'','','','',''])
def run():
 result=json.loads(read(D/'report.json'))
 assert result['historical_gap']==0 and result['current']==71709
 assert len(set(read(out/'recovered.sha256').splitlines()))==1085
 manifest={}
 for version,p in [('v01',b/'CP08-pilot-v01/pilot.jsonl'),('v02',b/'CP08-review-v02/candidates.jsonl')]:
  blocked=set(json.loads(read(D/(version+'-hold.json'))))
  data=list(rows(p));ids={r['id'] for r in data}
  assert blocked<=ids and len(blocked)==result[version]['hold'] and len(data)==len(ids)
  allowed=ids-blocked
  assert all(r['execute'] is False for r in data)
  (out/(version+'-retained.ids')).write_text('\n'.join(sorted(allowed))+'\n')
  manifest[version]=dict(source_sha=sha(p),hold_sha=sha(D/(version+'-hold.json')),kept=len(allowed),held=len(blocked),status='review only' if version=='v02' else 'offline pilot subset only')
 assert not set(json.loads(read(b/'CP08-v01/excluded.json')))&allowed
 pred=json.loads(read(out/'predictions.json'))
 groups=collections.defaultdict(list);prioritized=[];other=[];rand=random.Random(2112)
 for r in data:
  if r['id'] in allowed:groups[r['family'],r['script']].append(r)
 def mismatch(r):return pred[r['id']]!=[r['labels']['route'],r['labels']['mode']]
 for group in groups.values():
  rand.shuffle(group);group.sort(key=lambda r:not mismatch(r))
  prioritized.append(group[0]);other.extend(group[1:])
 rand.shuffle(prioritized);rand.shuffle(other)
 assert {r['id'] for r in prioritized+other}==allowed
 assert len(prioritized)+len(other)==len(allowed)
 (out/'blank').mkdir(exist_ok=True)
 save(out/'blank/first-pass.csv',prioritized)
 for i in range(0,len(other),500):save(out/'blank'/('batch-%03d.csv'%(1+i//500)),other[i:i+500])
 assert set(r['id'] for f in (out/'blank').glob('*.csv') for r in csv.DictReader(f.open(encoding='utf-8-sig')))==allowed
 manifest['review']=dict(pattern_script_pairs=len(groups),first_pass=len(prioritized),other=len(other),disagreements=sum(map(mismatch,prioritized+other)),native_accepted=0)
 cases=list(csv.DictReader(read(D/'companion.psv').splitlines(),delimiter='|'))
 assert len(cases)==26 and all((not x['example_reply'])==(x['expected']=='silent_end') for x in cases)
 assert all(x['user'] and x['avoid'] for x in cases)
 manifest['companion_evaluation_only']=len(cases)
 manifest['v02_counts_after_hold']=dict(collections.Counter(r['labels']['route'] for r in prioritized+other))
 (D/'manifest.json').write_text(json.dumps(manifest,indent=2))
 print(manifest)
if __name__=='__main__':run()