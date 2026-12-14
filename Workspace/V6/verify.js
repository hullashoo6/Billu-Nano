const fs=require('fs'),loader=require('./voice_encoder')
for (const n of process.argv.slice(2)){
 const b=loader(fs.readFileSync('m'+n+'.bin'),require('./guard'+n+'.json'))
 let rows=require('./voiceReport'+n+'.json').details
 const wrong=rows.filter(([group,t,k,c,q])=>{let y=b.score(t,c);return y.intent!==q.intent||y.route!==q.route||y.execute!==false})
 console.log(n,rows.length,wrong.length,wrong.slice(0,1))
 if(wrong.length)process.exitCode=1
}
