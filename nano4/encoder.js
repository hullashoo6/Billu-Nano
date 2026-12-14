function loadV4(bytes){
 const split=bytes.indexOf(10),s=JSON.parse(new TextDecoder().decode(bytes.subarray(0,split)))
 let off=split+1
 function read(type,n){const out=new type(bytes.buffer.slice(bytes.byteOffset+off,bytes.byteOffset+off+n*type.BYTES_PER_ELEMENT));off+=out.byteLength;return out}
 const H=256,V=Object.keys(s.vocab).length+1,D=s.classes.flat().length
 const E=read(Int8Array,V*H),es=read(Float32Array,V),A=read(Int8Array,H*D),as=read(Float32Array,D),b=read(Float32Array,D)
 if(off!==bytes.length||V*H+H*D+D!==s.parameters)throw Error('Invalid model')
 function score(t,c={}){
  if(typeof t!=='string'||t.length>160||!t.trim())throw Error('Enter 1–160 characters')
  const words=t.toLowerCase().normalize('NFKC').replace(/़/gu,'').replace(/[।,?!]/gu,' ').trim().split(/\s+/).filter(Boolean)
  const g=Object.keys(c).sort().filter(k=>['pending','last_target','player','question','audio','verified_matches','resolved','age'].includes(k)).map(k=>'@'+k+'='+(typeof c[k]==='boolean'?(c[k]?'True':'False'):c[k]))
  if('age_seconds' in c)g.push('@age='+(c.age_seconds<=30?'fresh':'expired'))
  g.push(...g.map(x=>'@'+x),...words.map(x=>'#'+x),'$'+words.slice(-2).join(' '))
  for(let i=1;i<words.length;i++)g.push('~'+words[i-1]+' '+words[i])
  for(const w of words){
   const a=Array.from('^'+w+'$')
   for(let n=2;n<=5;n++)for(let i=0;i+n<=a.length;i++)g.push(a.slice(i,i+n).join(''))
  }
  const h=new Float32Array(H);let count=0
  for(const x of g){const id=s.vocab[x];if(!Number.isInteger(id))continue;count++;for(let j=0;j<H;j++)h[j]+=E[id*H+j]*es[id]}
  const norm=Math.sqrt(count||1)
  for(let j=0;j<H;j++)h[j]=Math.max(0,h[j]/norm)
  let row=0;const out={execute:false,coverage:count/g.length}
  for(let i=0;i<s.classes.length;i++){
   const a=s.classes[i].map(label=>{let z=0;for(let j=0;j<H;j++)z+=h[j]*A[row*H+j];return [label,z*as[row]+b[row++]]}).sort((x,y)=>y[1]-x[1])
   out[s.names[i]]=a[0][0];if(!i){out.top=a.slice(0,3);out.gap=a[0][1]-a[1][1]}
  }
  if(!count)out.intent='UNKNOWN'
  if(out.intent!=='COMPOUND'){delete out.first;delete out.second}
  if(!/CONTACT|SEND_|CORRECT_CONTACT/.test(out.intent))delete out.relation
  if(!/COMPLAINT|VOLUME|BRIGHTNESS|FOLLOW_UP/.test(out.intent))delete out.direction
  return out
 }
 return {score,spec:s}
}
if(typeof module!=='undefined')module.exports=loadV4
