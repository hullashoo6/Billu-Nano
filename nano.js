'use strict';
// Billu Nano v0.1. Text in, proposal out. No permissions, network or execution.
const examples={
 dance:'dance|dance karo|naacho|nach ke dikhao|naach|नाचो|डांस करो|नाच के दिखाओ',
 run:'run|run around|daudo|bhaago|daud lagao|दौड़ो|भागो|दौड़ लगाओ',
 groom:'groom yourself|clean your paws|panje saaf karo|khud ko saaf karo|पंजे साफ करो|खुद को साफ करो',
 meow:'meow|meow karo|myaun bolo|miau karo|म्याऊं करो|म्याऊँ बोलो',
 knock:'knock|tap the glass|knock on the screen|screen pe knock karo|स्क्रीन पर दस्तक दो|खटखटाओ',
 sleep:'sleep|go to sleep|so jao|so ja|सो जाओ|सो जा',
 hide:'hide|go away|chup jao|chhup jao|छुप जाओ|गायब हो जाओ',
 show:'come here|appear|aa jao|wapas aao|आ जाओ|वापस आओ',
 stop:'stop|cancel|ruk jao|ruko|bas karo|रुको|बस करो',
 torch_on:'torch on|turn on the flashlight|torch chalao|torch jala do|टॉर्च चालू करो|टॉर्च जलाओ',
 torch_off:'torch off|turn off the flashlight|torch band karo|torch bujha do|टॉर्च बंद करो|टॉर्च बुझाओ',
 volume_up:'volume up|increase volume|volume badhao|awaaz badha do|आवाज बढ़ाओ|वॉल्यूम बढ़ाओ',
 volume_down:'volume down|decrease volume|volume kam karo|awaaz ghata do|आवाज कम करो|वॉल्यूम घटाओ',
 pause:'pause music|pause the song|gaana roko|music rok do|गाना रोको|संगीत रोको',
 resume:'resume music|play music|gaana chalao|music chala do|गाना चलाओ|संगीत चलाओ'
};
function clean(s){
 return s.normalize('NFKC').toLowerCase().replace(/[’']/gu,'').replace(/[^\p{L}\p{M}\p{N}]+/gu,' ').trim()
 .split(' ').filter(w=>!['please','plz','zara','jara','thoda','ज़रा','जरा','प्लीज'].includes(w)).join(' ')
 .replace(/^(billu|बिल्लू|बिलू)( |$)/u,'').trim();
}
function features(s){
 const out=new Set();
 for(const word of s.split(' ')){
  const w='^'+word+'$';
  for(let i=0;i<w.length-1;i++)for(let n=2;n<=3&&i+n<=w.length;n++)out.add(w.slice(i,i+n));
 }
 return out;
}
const index=Object.entries(examples).flatMap(([label,row])=>row.split('|').map(s=>[label,features(clean(s)),clean(s)]));
function predict(text){
 const reject={intent:'clarify',slots:{},execute:false};
 if(typeof text!=='string'||text.length>160)return reject;
 const s=clean(text);
 if(!s||/(^| )(mat|nahi|nahin|na|dont|dont|never|no|not|and|then|aur|phir|or|या|और|फिर|मत|नहीं|नही|ना|अगर|if|can|how|why|what|kaise|कैसे)( |$)/u.test(s)||/[?;]/.test(text))return reject;
 const result=(intent,slots={})=>({intent,slots,execute:false});
 const app=s.match(/^(?:open|launch|खोलो) (whatsapp|youtube|camera|settings|कैमरा|यूट्यूब|व्हाट्सएप|सेटिंग्स)$/u)
 ||s.match(/^(whatsapp|youtube|camera|settings|कैमरा|यूट्यूब|व्हाट्सएप|सेटिंग्स) (?:open karo|kholo|khol do|खोलो|खोल दो)$/u);
 if(app)return result('open_app',{app:({'कैमरा':'camera','यूट्यूब':'youtube','व्हाट्सएप':'whatsapp','सेटिंग्स':'settings'})[app[1]]||app[1]});
 if(/[-−+]/u.test(text))return reject;
 const digits=s.replace(/[०-९]/gu,c=>c.charCodeAt(0)-2406);
 const timer=digits.match(/^(?:set (?:a )?|)(\d{1,3}) (minutes?|seconds?|min|minute|मिनट|सेकंड) (?:(?:ka|का) )?timer(?: lagao| laga do)?$/u)
 ||digits.match(/^(\d{1,3}) (मिनट|सेकंड) का टाइमर लगाओ$/u);
 if(timer&&+timer[1]>0)return result('timer',{seconds:+timer[1]*(/^(sec|से)/u.test(timer[2])?1:60)});
 const f=features(s), scores={};
 for(const [label,g,phrase] of index){
  if(s===phrase)return result(label);
  if(s.split(' ').length!==phrase.split(' ').length)continue;
  let hits=0;for(const x of f)if(g.has(x))hits++;
  scores[label]=Math.max(scores[label]||0,hits/Math.sqrt(f.size*g.size));
 }
 const [[label,score]=['',0],[,runner]=['',0]]=Object.entries(scores).sort((a,b)=>b[1]-a[1]);
 return score>=0.72&&score-runner>=0.14&&['dance','run','meow','knock','groom'].includes(label)?result(label):reject;
}
if(typeof module!=='undefined')module.exports={predict,examples};
