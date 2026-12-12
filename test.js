const {predict,examples}=require('./nano.js');
const assert=require('node:assert/strict');
let n=0;
function check(s,intent,slots={}){
 assert.deepEqual(predict(s),{intent,slots,execute:false},s); n++;
}
for(const [label,row] of Object.entries(examples))for(const s of row.split('|'))check(s,label);
console.log(n,'reference phrases');
const base=n;
for(const [s,label] of Object.entries({'Billu zara dance karo!':'dance','बिल्लू ज़रा नाचो':'dance','dancce karo':'dance','Billu meoww':'meow','please run around':'run','बिल्लू पंजे साफ करो':'groom','Billu torch off':'torch_off','please volume up':'volume_up','बिल्लू गाना रोको':'pause'}))check(s,label);
check('बिल्लू कैमरा खोलो','open_app',{app:'camera'});
check('WhatsApp khol do','open_app',{app:'whatsapp'});
check('open YouTube','open_app',{app:'youtube'});
check('५ मिनट का टाइमर लगाओ','timer',{seconds:300});
check('30 second ka timer lagao','timer',{seconds:30});
check('set a 3 minute timer','timer',{seconds:180});
for(const s of ['','Billu',null,'dance mat karo','do not dance',"don't run",'टॉर्च बंद मत करो','meow and dance','run aur dance','delete my photos','send money','call mom','open bank','torch','volume','torch on off','what is dance','0 minute ka timer lagao','-5 minute ka timer lagao','1.5 minute ka timer lagao','dance?','play music tomorrow','naacho phir so jao','a'.repeat(200)])check(s,'clarify');
console.log(n-base,'additional checks, total',n);
