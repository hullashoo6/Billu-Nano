function loadModel(bytes){
 const j=bytes.indexOf(10),s=JSON.parse(new TextDecoder().decode(bytes.subarray(0,j))),H=s.hidden,W=s.width,C=s.classes,D=C.flat().length
 if(s.version!==6||H!==128||![520,780,1040].includes(W))throw Error("Billu V6 weights required")
 let offset=j+1
 function take(type,n){
  const pos=bytes.byteOffset+offset
  offset+=type.BYTES_PER_ELEMENT*n
  return new type(bytes.buffer.slice(pos,bytes.byteOffset+offset))
 }
 function layer(n,m,bias=true){
  const w=take(Int8Array,n*m),scale=take(Float32Array,n),b=bias?take(Float32Array,n):new Float32Array(n)
  function evalLayer(x,y=new Float32Array(n)){
   for(let i=0;i<n;i++){let sum=0;for(let k=0;k<m;k++)sum+=x[k]*w[i*m+k];y[i]+=sum*scale[i]+b[i]}
   return y
  }
  return {w,scale,evalLayer}
 }
 const E=layer(Object.keys(s.vocab).length+1,W,false),A=layer(H,W),R=layer(H,H,false),O=layer(D,W+H)
 if(offset!==bytes.length)throw Error("Bad size")
 function score(t,ctx={}){
  const a=t.toLowerCase().normalize('NFKC').replace(/़/gu,'').replace(/[।,?!]/gu,' ').trim().split(/\s+/).filter(Boolean)
  if(!a.length||t.length>160)return {intent:'ABSTAIN',execute:false}
  const u=Array.from({length:4},()=>new Float32Array(W)),n=[0,0,0,0]
  function add(i,g){
   const id=s.vocab[g]
   if(!Number.isInteger(id))return
   for(let k=0;k<W;k++)u[i][k]+=E.w[id*W+k]*E.scale[id]
   n[i]++
  }
  for(let k of Object.keys(ctx).sort()){
   let v=ctx[k];if(k==='age_seconds'){k='age';v=v<=30?'fresh':'expired'}
   if(typeof v==='boolean')v=v?'True':'False'
   for(let r=0;r<3;r++)add(0,'@'+k+'='+v)
  }
  a.forEach((x,i)=>{
   const p=Math.floor(4*i/a.length),y=Array.from('^'+x+'$')
   add(p,'#'+x);add(p,'#'+x)
   if(!i)add(p,"first:"+x);if(i===a.length-1)add(p,"last:"+x)
   if(i)add(p,'~'+a[i-1]+' '+x)
   for(let l=3;l<=4;l++)for(let k=0;k+l<=y.length;k++)add(p,y.slice(k,k+l).join(''))
  })
  let h=new Float32Array(H),z=new Float32Array(W+H)
  u.forEach((v,i)=>{
   const norm=Math.sqrt(n[i]||1)
   for(let k=0;k<W;k++){v[k]/=norm;z[k]+=v[k]/2}
   h=R.evalLayer(h,A.evalLayer(v)).map(Math.tanh)
  })
  z.set(h,W);const out=O.evalLayer(z)
  let pos=0
  const sorted=C.map(labels=>labels.map(k=>[k,out[pos++]]).sort((x,y)=>y[1]-x[1]))
  const [intent,mode,relation,direction,first,second]=sorted.map(l=>l[0][0])
  const r={intent,mode,execute:false}
  if(intent==='COMPOUND')r.order=[first,second]
  if(intent==='FOLLOW_UP')r.direction=direction
  if(!n.some(Boolean))return {intent:'ABSTAIN',execute:false}
  r.scores=sorted[0].slice(0,3).map(([k,v])=>[k,+v.toFixed(3)])
  return r
 }
 return {score,params:s.params}
}
if(typeof module!=='undefined')module.exports=loadModel
