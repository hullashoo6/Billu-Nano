'use strict'
const stop=new Set('का की के को में करो कर दे दो कराना करना लगाना रखना बताना है हैं से पे पर खोलो और वाला वाली दिखाना करने चाहिए मेरे मुझे जरा एक please kar do karo ka ki ko me pe ke hai'.split(' '));
const nums='शून्य एक दो तीन चार पांच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस'.split(' ');
function normalize(t){return t.normalize('NFKC').toLowerCase().replace(/[०-९]/gu,x=>x.charCodeAt(0)-2406).replace(/पाँच/g,'पांच').replace(/[।?!,]/g,' ').replace(/\s+/g,' ').trim()}
function grams(t){
 const out=new Set();
 for(const s of normalize(t).split(' ')){
  if(!s||stop.has(s)||/^\d+$/.test(s)||nums.includes(s))continue;
  const a=Array.from('^'+s+'$');
  for(let i=0;i<a.length-2;i++)out.add(a.slice(i,i+3).join(''));
 }
 return out
}
function validateCard(c){
 if(!c||c.version!==1||!/^[a-z][a-z_0-9]*\.[a-z][a-z_0-9]*$/.test(c.id)||!['LOW','MEDIUM','HIGH'].includes(c.risk)||typeof c.hi!=='string'||!c.hi.trim()||c.hi.length>160||!Array.isArray(c.examples)||c.examples.length>12||c.examples.some(x=>typeof x!=='string'||x.length>160)||!Array.isArray(c.prerequisites)||!c.prerequisites.length||c.verification!=='host_required'||c.available!==false)throw Error('Invalid capability '+c?.id);
 const s=c.schema;
 if(s.type!=='object'||s.additionalProperties!==false)throw Error('Schema must be closed');
 if(c.decoder==='native_reparse'&&c.key&&c.prerequisites.includes('native_registry')&&c.prerequisites.includes('native_policy'))return;
 if(c.decoder!=='single_integer'||c.contract!=='PROPOSAL_ONLY'||s.required.length!==1||Object.keys(s.properties).length!==1||!c.prerequisites.includes('registered_module'))throw Error('Unsupported contract');
 const k=s.required[0],p=s.properties[k];
 if(!/^[a-z][a-z0-9_]*$/.test(k)||p.type!=='integer'||!Number.isSafeInteger(p.minimum)||!Number.isSafeInteger(p.maximum)||p.minimum>p.maximum||p.enum&&!p.enum.every(Number.isSafeInteger))throw Error('Invalid integer schema')
}
function extract(t,c){
 if(c.decoder!=='single_integer'||/[-+−./:]|\d,\d/u.test(t))return null;
 const k=c.schema.required[0],p=c.schema.properties[k];
 const numbers=normalize(t).split(' ').map(w=>/^\d+$/.test(w)?Number(w):nums.indexOf(w)).filter(x=>x>=0);
 if(numbers.length!==1||!Number.isSafeInteger(numbers[0])||numbers[0]<p.minimum||numbers[0]>p.maximum||p.enum&&!p.enum.includes(numbers[0]))return null;
 return {[k]:numbers[0]}
}
function dot(a,b){let n=0;for(let i=0;i<a.length;i++)n+=a[i]*b[i];return n}
function index(encode,documents){
 const seen=new Set(),cards=[];
 for(const doc of documents){
  if(doc.version!==1||!Array.isArray(doc.cards))throw Error('Registry version');
  for(const c of doc.cards){
   validateCard(c);if(seen.has(c.id))throw Error('Duplicate ID');seen.add(c.id);
   cards.push({card:c,prototypes:[c.hi,...c.examples].map(t=>({h:encode(t).h,g:grams(t)}))})
  }
 }
 const counts=new Map();
 for(const {prototypes} of cards)for(const term of new Set(prototypes.flatMap(p=>[...p.g])))counts.set(term,(counts.get(term)||0)+1);
 const weight=x=>Math.log((cards.length+1)/(1+(counts.get(x)||0)))+1;
 function norm(g){let a=0;for(const x of g)a+=weight(x);return a||1}
 for(const c of cards)for(const p of c.prototypes)p.norm=norm(p.g);
 function rank(t){
  const q=encode(t),g=grams(t),gn=norm(g);
  const raw=cards.map(({card,prototypes})=>{
   let semantic=0,lexical=0;
   for(const p of prototypes){
    semantic=Math.max(semantic,dot(p.h,q.h));let overlap=0;
    for(const x of p.g)if(g.has(x))overlap+=weight(x);
    lexical=Math.max(lexical,overlap/Math.sqrt(gn*p.norm))
   }
   const fixed=card.key?q.logits[card.key]??-Infinity:-Infinity;
   const retrieval=.72*lexical+.28*semantic;
   const hybrid=retrieval+(card.key===q.key?.toString()?Math.min(.4,.10+.05*q.gap):0);
   return {card,semantic,lexical,fixed,retrieval,hybrid}
  });return {raw,q}
 }
 return {rank,cards,vectorBytes:cards.reduce((n,c)=>n+c.prototypes.length*4000,0)}
}
function ranked(result,mode){return result.raw.filter(r=>Number.isFinite(r[mode])).sort((a,b)=>b[mode]-a[mode])}
module.exports={index,ranked,normalize,extract,validateCard}
