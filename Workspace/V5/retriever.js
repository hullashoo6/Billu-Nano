const {index,ranked,extract}=require('./match'),fs=require('fs')
const [nat,ext,probes]=require('./probes.json')
for(const n of process.argv.slice(2)){
 const V=require('./vectors'+n+'.json')
 const metrics={}
 for (const k of [0,2]){
  const ix=index(t=>({h:V[t],logits:{}}),[{version:1,cards:nat},{version:1,cards:ext.map(c=>({...c,examples:c.examples.slice(0,k)}))}])
  const m=metrics[k]={}
  for(const [t,id,args] of probes){
   const r=ix.rank(t)
   for(const mode of ['lexical','semantic','retrieval']){
    const s=m[mode]??={top1:0,exact:0}
    const x=ranked(r,mode)[0].card
    if(x.id===id){s.top1++;if(JSON.stringify(extract(t,x))===JSON.stringify(args))s.exact++}
   }
  }
  if(m.semantic.top1!==require('./pred'+n+'.json')['novel'+k])throw Error('Embedding mismatch')
 }
 console.log(n,metrics)
 fs.writeFileSync('retrieval'+n+'.json',JSON.stringify(metrics,null,1))
}
