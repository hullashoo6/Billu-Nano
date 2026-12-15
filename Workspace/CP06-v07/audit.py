import csv,json,hashlib,wave,collections,sys
from pathlib import Path
out=Path(__file__).parent
def require(ok):
    if not ok:raise ValueError('evidence mismatch')
def read(p):return p.read_text(encoding='utf-8-sig')
def table(p):return list(csv.DictReader(p.open(encoding='utf-8-sig')))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def audit(e):
    a,b,c=[e/('CP06-v0'+str(i)) for i in (1,2,3)]
    rows=table(b/'results.csv')[9:54]
    require(len(set(x['text'] for x in rows))==45)
    models=['V5 head','V5 nearest','MiniLM nearest','muril-base-cased','Qwen2.5-1.5B-Instruct']
    for m in models[3:]:
        saved=json.loads(read(c/(m+'-results.json')))
        require(len(saved)==45)
        for r,s in zip(rows,saved):
            require((r['text'],r['expected'],r['set'])==(s['text'],s['goal'],s['group']))
            r[m]=s['prediction']
    scores={}
    for row in table(c/'comparison.csv'):
        sub=[r for r in rows if row['style'] in ('all',r['set'])]
        hits=[sum(r[m]==r['expected'] for r in sub) for m in models]
        require([len(sub)]+hits==list(map(int,list(row.values())[1:])))
        scores[row['style']]=hits
    require(len(scores)==6)
    clips=e/'CP06-v03-local/FLEURS-hi'
    hashes=json.loads(read(c/'sample-digests.json'))
    for name,digest in hashes.items():
        require(sha(clips/name)==digest)
        with wave.open(str(clips/name)) as f:require(f.getnframes()>0)
    require(len(hashes)==7)
    assets={}
    for name in ['CP06-v02/hi-train.jsonl','CP06-v03-local/dialogue-review.jsonl','CP06-v04-local/conversation-review.jsonl','CP06-v02/family-review.jsonl']:
        p=e/name
        assets[name]=[sum(bool(json.loads(l)) for l in read(p).splitlines()),sha(p)]
    register={}
    for x in table(a/'register.csv'):
        register[x['source']]=[x['purpose'],x['revision'],x['terms'],x['card URL'],x['card SHA256'],x['review']]
    for name,purpose in [('Rural_Women_Bhojpuri','Bhojpuri speech benchmark only'),('oasst1','No Hindi tagged train pairs accepted'),('gooftagoo','Dialogue review only. Screen derivative sources and privacy.')]:
        data=json.loads(read(c/(name+'.json')))
        url=data['base'];source=url.split('datasets/')[1].split('/resolve')[0]
        register[source]=[purpose,url.split('/')[-2],str(data['license']),url,sha(c/(name+'.json')),'See CP06-v03/REPRODUCE.md and local notices']
    register['sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2']=['Retrieval baseline','e8f8c211226b894fcb81acc59f3b34ba3efd5f42','Apache','https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2','','See CP06-v02/download12.py']
    register['AmazonScience/massive'][1:5]=['c5a3e1060891642996c20cd710b8e707f3fbff32','BY','https://huggingface.co/datasets/AmazonScience/massive/resolve/c5a3e1060891642996c20cd710b8e707f3fbff32/hi-IN/train/0000.parquet','b12732fe7be6a30a08700df8fa5996086d24685f2b41175d022ca2d512478fb9']
    register['ai4bharat/IndicVoices'][2]='BY gated'
    register['ai4bharat/Aksharantar'][2]='Mixed'
    register['ai4bharat/IndicVoices'][1]='c96f9088f138cf89d419da7e8e643e1f05c00a87'
    register['ai4bharat/IndicVoices'][3]='https://huggingface.co/datasets/ai4bharat/IndicVoices'
    register['google/hinglish_top'][1]='fdd3998a6573130659bfa1ce4b1ebe698df2bf3a'
    register['google/hinglish_top'][3]='https://github.com/google-research-datasets/Hinglish-TOP-Dataset'
    with (out/'register.csv').open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f);w.writerow(['source','scope','revision','declared','url','card_manifest_or_parquet_sha256','legacy_review','commercial_terms','attribution_redistribution','decision','training','ship'])
        for name,values in register.items():
            term=values[2].lower()
            rule=('conditional','credit, link license, identify changes, retain notices')
            if 'apache' in term:rule=('conditional','include license, preserve notices and mark modifications')
            elif 'sa-4' in term:rule=('conditional','credit, license link, note changes, share adaptations alike')
            elif term=='zero':rule=('CC0 scope only','retain provenance and check underlying rights')
            elif term in ('mixed','unknown'):rule=('unresolved','hold for component-level review')
            scope='HOLD'
            if name=='AmazonScience/massive':scope='Hindi text research only'
            if name in ('google/fleurs','Tensoic/gooftagoo','google/muril-base-cased','Qwen/Qwen2.5-1.5B-Instruct') or name.startswith('sentence-'):scope='local evaluation only'
            w.writerow([name,*values,*rule,scope,'NO','NO'])
    return dict(models=models,scores=scores,clips=len(hashes),assets=assets,sources=len(register),prediction_files={p.name:sha(p) for p in [b/'results.csv',*c.glob('*-results.json')]})
if __name__=='__main__':
    if len(sys.argv)>1:
        result=audit(Path(sys.argv[1]))
        (out/'report.json').write_text(json.dumps(result,indent=2))
        print(result)
    else:
        reg=table(out/'register.csv')
        require(len(reg)==15 and all(x['training']==x['ship']=='NO' for x in reg))
        print('15 sources blocked for training and shipping')