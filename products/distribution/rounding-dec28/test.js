const fs=require('fs'),assert=require('assert'),vm=require('vm'),hash=s=>require('crypto').createHash('sha256').update(s).digest('hex'),read=p=>fs.readFileSync(p,'utf8')
const html=read('products/sites/invoice-rounding/index.html'),live=read('products/research/rounding-dec28/live.html'),fixture=JSON.parse(read('products/services/rounding-dec28/result.json'))
assert.equal(hash(live),'f228c57ec732ff1c766a0d9df767eca2ba8234fde76b4f3dbe1caa3725448f62')
assert(html.includes(fixture.csv)&&fixture.valid.errors.length===0&&live.includes('one mapping')&&live.includes('site:invoice-preflight')&&live.includes('Ordering and payment are not available'))
const links=Array.from(html.matchAll(/href="([^"]+)"/g),m=>m[1]);assert(links.length===2&&links.every(x=>x==='https://globalland-invoice-preflight.global-land.workers.dev/'))
let d={reset:{},result:{}};for(let [,k,value] of html.matchAll(/<input id="(\w+)" value="([^"]+)"/g))d[k]={value}
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document:{getElementById:id=>d[id]}},{timeout:500})
let result=()=>d.result.textContent,initial=result();assert(initial.includes('= 2 ¢')&&initial.includes('= 3 ¢')&&initial.endsWith('-1 ¢'))
function run(a,r){d.lines.value=a;d.rate.value=r;d.rate.oninput();return result()}
let valid=[]
for(let [a,r,l,i] of [['1,1','0.5',2,1],['3','1.5',5,5],['1','0.4999',0,0],['1,2','1',3,3],[Array(20).fill('999999999').join(','),'9999.9999',199999997800000,199999997800000]]){let s=run(a,r);assert(s.includes('ligne = '+l+' ¢ · Invoice / Facture = '+i+' ¢'));valid.push(s)}
const invalid=[['','1'],['-1','1'],['0','1'],['1,,2','1'],['1','1,4'],['1','0'],['1','1e5'],['1','1.00001'],['1.5','1'],[Array(21).fill('1').join(','),'1']]
for(let x of invalid)assert(run(...x).startsWith('Use positive'))
d.reset.onclick();assert.equal(result(),initial)
console.log(JSON.stringify({mode:'Node DOM stubs, no browser or mail delivery',initial,valid,invalid:invalid.length,reset:true,links,live:hash(live),index:hash(html)},null,2))