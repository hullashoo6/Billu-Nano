const fs=require('fs'),vm=require('vm'),els={}
let document={getElementById:id=>els[id]??={append(){},selectedIndex:0},createElement:()=>({})}
vm.runInNewContext(fs.readFileSync(process.argv[2],'utf8').split('<script>')[1].split('</script>')[0],{atob,document,TextDecoder})
for(let i of [0,1,2]){
 els.ctx.selectedIndex=i;els.ctx.onchange()
 console.log(els.model.textContent,i,els.label.textContent,JSON.parse(els.result.textContent).execute)
}
