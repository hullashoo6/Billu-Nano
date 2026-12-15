from merge import *
def main():
 variants=collections.defaultdict(set)
 for v in lines(cp):
  if not v['context'].get('recent'):variants[clean(v['text'])].add((v['label'],v['mode']))
 holds=json.loads(read(O/'legacy-holds.json'));removed=0
 with (O/'retained.jsonl').open('w',encoding='utf8',newline='\n') as f:
  for r in lines(O/'legacy.jsonl'):
   if len(variants[clean(r['inputs']['text'])])>1:
    holds[r['id']]='context_dependent_conflict';removed+=1
   else:print(json.dumps(r,ensure_ascii=False),file=f)
 check(removed==379)
 put(O/'excluded-legacy-ids.json',holds)
 info=json.loads(read(D/'merge.json'));info['legacy_kept']-=removed;info['needed']+=removed
 info['exclusions']=collections.Counter(holds.values())
 info['by_source']=collections.Counter(r['source'] for r in lines(O/'retained.jsonl'))
 check(sum(info['by_source'].values())+len(holds)==116430)
 put(D/'reconciliation.json',info);print(info)
if __name__=='__main__':main()