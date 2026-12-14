from pathlib import Path as P
s=P('encoder.js').read_text()
s=s.replace('function loadModel(bytes)','function loadModel(bytes,guard=null)').replace("  if(intent==='COMPOUND')","""  if(guard && guard.base===s.params){
   let count=0
   for(const k of Object.keys(ctx))count+=3
   for(let i=0;i<a.length;i++){
    const l=Array.from(a[i]).length
    count+=2+(i?1:0)+(i===0?1:0)+(i===a.length-1?1:0)+l+Math.max(0,l-1)
   }
   let norm=0,dot=0
   for(let i=0;i<z.length;i++){norm+=z[i]*z[i];dot+=z[i]*guard.weight[i]}
   const mx=sorted[0],f=[Math.min(a.length,15)/5,n.reduce((x,y)=>x+y,0)/Math.max(1,count),mx[0][1]/10,(mx[0][1]-mx[1][1])/5]
   let v=guard.bias+4*dot/Math.max(1e-7,Math.sqrt(norm))
   f.forEach((x,i)=>v+=x*guard.weight[z.length+i])
   const score=1/(1+Math.exp(-v))
   r.route=['NO_ACTION','STOP_CANCEL','UNKNOWN','AMBIGUOUS'].includes(intent)||['refuse','withhold'].includes(mode)?'hold':score<guard.threshold?'repeat':'review'
   r.voiceScore=+score.toFixed(5)
  }
  if(intent==='COMPOUND')""")
s=s.replace("intent:'ABSTAIN',execute:false","intent:'ABSTAIN',route:'repeat',execute:false")
s=s.replace("   for(let r=0;r<3;r++)","   if(!['age','player','question','audio','pending','last_target','resolved','verified_matches'].includes(k))continue;for(let r=0;r<3;r++)")
P('voice_encoder.js').write_text(s)
