const fs=require('fs'),loader=require('./encoder')
for(const n of process.argv.slice(2)){
 const model=loader(fs.readFileSync('m'+n+'.bin'))
 const ref=require('./pred'+n+'.json')
 let hit=0,total=0,errors=[]
 for(const [name,rows] of Object.entries(require('./baseline.json'))){
  rows.forEach(([t,k,c],i)=>{
   let p=model.score(t,c).intent
   total++
   if(p===ref[name][i])hit++;else errors.push([t,p,ref[name][i]])
  })
 }
 console.log(n,hit,total,errors.slice(0,2))
}
