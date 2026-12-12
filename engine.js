'use strict';
function loadNano(bytes){
 const p=bytes.indexOf(10), m=JSON.parse(new TextDecoder().decode(bytes.slice(0,p))), w=new Int8Array(bytes.slice(p+1)), v=new Map(m.vocab.map((g,i)=>[g,i])), C=m.labels.length;
 if(w.length!==32*(v.size+C)||C!==21||m.version!=='0.1-E02')throw Error('Invalid Billu model');
 function score(t){
  const set=new Set();
  for(const s of t.toLowerCase().normalize('NFKC').replace(/[।,?!]/gu,' ').split(/\s+/u).filter(Boolean)){
   set.add(s);const a=Array.from('^'+s+'$');
   for(let n=2;n<=4;n++)for(let i=0;i<=a.length-n;i++)set.add(a.slice(i,i+n).join(''));
  }
  let l=0;const h=new Int32Array(32);
  for(const g of set)if(v.has(g)){l++;for(let j=0;j<32;j++)h[j]+=w[v.get(g)*32+j]}
  if(!l)return ['UNKNOWN',0,0];
  const z=m.labels.map((k,i)=>h.reduce((a,b,j)=>a+Math.max(0,b)*w[v.size*32+j*C+i],0)*m.scales[0]*m.scales[1]/Math.sqrt(l));
  const [a,b]=[...z].sort((i,j)=>j-i);
  return [m.labels[z.indexOf(a)],+(a-b).toFixed(4),+(l/set.size).toFixed(4)];
 }
 const caps=[...m.labels.filter(k=>!['SOCIAL','UNKNOWN'].includes(k)),'OPEN_APP','TIMER','COMPOSE','REMINDER'];
 function understand(t,ctx={},allowed=caps){
  const answer=(type,reason,actions=[])=>({schema:1,version:m.version+"-r1",type,reason,actions,execute:false});
  const ask=r=>answer('CLARIFICATION_REQUIRED',r),no=r=>answer('UNSUPPORTED_REQUEST',r);
  const plan=(id,args={},evidence=null)=>allowed.includes(id)&&caps.includes(id)?answer('ACTION_PLAN','PROPOSAL_ONLY',[{id,args,evidence}]):no('UNAVAILABLE');
  if(typeof t!=='string'||!t.trim()||t.length>160||/[\p{C}<>{}\[\];_=\\]/u.test(t)||!Array.isArray(allowed)||allowed.length>64||!ctx||typeof ctx!=='object'||Array.isArray(ctx))return no('INVALID');
  let raw=t.trim().replace(/^(?:बिल्लू|billu)[ ,]+/iu,'');
  let a=raw.match(/^([\p{L}\p{M} ]{1,32}?) को (?:मैसेज|संदेश) (?:लिखो|लिख दो) कि (.+)$/u);
  if(a&&a[1].trim()&&a[2].trim()&&!/(?:मत|नहीं|और|फिर) /u.test(a[1]))return plan('COMPOSE',{recipient:a[1],body:a[2]});
  a=raw.match(/^(कल|आज) मुझे याद दिलाना कि (.+)$/u);
  if(a)return plan('REMINDER',{day:a[1],body:a[2]});
  const s=raw.toLowerCase().normalize('NFKC').replace(/[०-९]/gu,c=>c.charCodeAt(0)-2406).replace(/[।!,]/gu,' ').replace(/\s+/g,' ').trim();
  if(s==='कुछ दिख नहीं रहा')return ask('TORCH_OR_BRIGHTNESS');
  if(/^(नहीं )?सात नहीं आठ बजे$/.test(s)&&ctx.pending==='ALARM')return ask('CONFIRM_8_AM_OR_PM');
  if(/(^| )(नहीं|नही|मत|ना|न|नको|रुको|बस करो|रहने दो|गलत समझे|cancel|stop|ruko|ruk|mat|na|nahi|nahin|nhi|never|no|not|don.t|dont)( |$)/u.test(s))return answer('CANCELLATION','BLOCKED');
  if(/(download|video|वीडियो|फोटो|गीत के बोल|मैसेज|संदेश|याद दिला|message|remind|को फोन|कॉल|पासवर्ड|otp|password|कहा|कहता|बोला|अगर|कैसे करें|ignore|delete|send|transfer|reset|unlock|payment|पैसे|call |sms|whatsapp pe|what is|meaning|how to|https?:)/u.test(s))return no('UNSUPPORTED');
  if(/^(थोड़ी और( कम कर दो)?|थोड़ा और|aur kam karo|a little more)$/u.test(s)){
   if(!['VOLUME_UP','VOLUME_DOWN'].includes(ctx.last)||!Number.isInteger(ctx.age)||ctx.age<0||ctx.age>30)return ask('CONTEXT');
   return plan(/कम|kam/.test(s)?'VOLUME_DOWN':ctx.last)
  }
  const parts=s.split(/ (?:फिर|उसके बाद|phir|then|और|aur|and) /u);
  if(parts.length>1){
   if(parts.length!==2)return ask('SPLIT');
   const r=parts.map(x=>understand(x.replace(/^(पहले|pehle|first) /,''),{},allowed));
   if(r.some(x=>x.type!=='ACTION_PLAN'))return ask('INCOMPLETE_PLAN');
   const [u,b]=r.map(x=>x.actions[0]);
   if(u.id.split('_')[0]===b.id.split('_')[0])return ask('CONFLICT');
   return answer('ACTION_PLAN','ORDERED',[u,b]);
  }
  const apps={whatsapp:'whatsapp','व्हाट्सऐप':'whatsapp','व्हाट्सएप':'whatsapp',youtube:'youtube','यूट्यूब':'youtube',camera:'camera','कैमरा':'camera',settings:'settings','सेटिंग्स':'settings'};
  a=s.match(/^(?:open (.+)|(.+) (?:खोलो|खोल दो|kholo|khol do|open karo|चलाओ))$/u);
  if(a&&Object.prototype.hasOwnProperty.call(apps,a[1]||a[2]))return plan('OPEN_APP',{app:apps[a[1]||a[2]]});
  if(/(?:open |खोलो|kholo)/.test(s))return no('APP');
  if(/[-+−.]|[0-9०-९],[0-9०-९]/.test(raw))return no('NUMBER');
  const n=s.replace(/^(एक|दो|तीन|चार|पांच|पाँच|दस) /u,x=>({'एक':1,'दो':2,'तीन':3,'चार':4,'पांच':5,'पाँच':5,'दस':10})[x.trim()]+' ');
  a=n.match(/^(?:set a )?(\d{1,3}) (minutes?|मिनट|seconds?|सेकंड) (?:(?:का|ka) )?(?:टाइमर|timer)(?: लगाओ| lagao| लगा दो)?$/u);
  if(a&&+a[1])return plan('TIMER',{seconds:+a[1]*(/^(sec|से)/.test(a[2])?1:60)});
  a=n.match(/^(?:कल )?(सुबह|शाम|रात) (\d{1,2}) बजे (?:का अलार्म लगाओ|जगा देना|उठाना)$/u);
  if(a&&+a[2]>=1&&+a[2]<=12&&a[1]!=='रात')return plan('ALARM',{hour:+a[2]%12+(a[1]==='शाम'?12:0),day:s.startsWith('कल ')?'tomorrow':'next'});
  if(/\d|बजे|timer|टाइमर|प्रतिशत|%|बार |सेकंड|मिनट/.test(n))return ask('PARAMETERS');
  if(/कुछ दिख|अंधेरा|dark|dikh nahi/.test(s))return ask('TORCH_OR_BRIGHTNESS');
  if(new Set(s.split(' ')).size<s.split(' ').length&&!s.includes('खट खट'))return ask('REPEAT');
  const [id,margin,coverage]=score(s);
  if(id==='UNKNOWN'||coverage<.3)return no('OUT_OF_DOMAIN');
  if(id.startsWith('TORCH')&&!/टॉर्च|टार्च|फ्लैश|torch|flashlight/.test(s))return ask('TARGET');
  if(id.startsWith('VOLUME')&&!/आवाज|आवाज़|वॉल्यूम|शोर|ध्वनि|बज रहा|awaa?z|volume|sound/.test(s))return ask('TARGET');
  if((id==='PLAY'||id==='PAUSE')&&!/गाना|गाने|संगीत|म्यूजिक|gaa?n[ae]|song|music/.test(s))return ask('TARGET');
  if(id==='KNOCK'&&!/खट|नॉक|दस्तक|थपकी|tap|knock|khat|dastak/.test(s))return ask('GESTURE');
  if(id==='SLEEP'&&!/सो|नींद|झपकी|आराम|लेट|सुस्ता|sleep|nap|aaram|rest|^so | so /.test(s))return ask('REST');
  if(margin<3&&!/^(?:torch (?:band|on|off|jalao)(?: karo)?|टॉर्च (?:बंद करो|जलाओ))$/.test(s))return ask('LOW_MARGIN');
  if(id==='SOCIAL')return answer('CONVERSATIONAL_RESPONSE','SOCIAL');
  if(id==='ALARM')return ask('ASK_ALARM_TIME');
  if(s.includes('?')&&id!=='BATTERY')return ask('QUESTION');
  if(id.startsWith('TORCH')||id.startsWith('VOLUME')||id==='PLAY'||id==='PAUSE'){
   const plus=/चालू|जल|जला|ऑन|बढ़|बढ|ऊंच|तेज करो|बजा|चलाओ|सुनाओ|on\b|up\b|badha|chala|jala|play|resume|tez kar|louder|increase|bajao|chalu/.test(s);
   const minus=/बंद|बुझ|ऑफ|कम|घटा|नीचे|रोक|पॉज|तेज बज रहा|off\b|down\b|bujh|band|kam|ghat|pause|rok|lower|decrease/.test(s);
   if(plus===minus||plus!==['VOLUME_UP','TORCH_ON','PLAY'].includes(id))return ask('DIRECTION');
  }
  return plan(id,{}, {margin,coverage});
 }
 return {score,understand,caps}
}
if(typeof module!=='undefined')module.exports=loadNano;