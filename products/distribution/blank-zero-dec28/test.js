const fs=require('fs'),assert=require('assert'),vm=require('vm'),crypto=require('crypto');
const page=fs.readFileSync('products/sites/csv-blank-zero/index.html','utf8'),live=fs.readFileSync('products/research/rounding-dec28/live.html','utf8'),fixture=JSON.parse(fs.readFileSync('products/services/food-null-dec28/observed.json'));
const ui={a:{},b:{},go:{},fix:{},out:{}};
for(const [,id,v] of page.matchAll(/<textarea id="(.)"[^>]*>([^<]*)<\/textarea>/g))ui[id].value=v;
const src=ui.a.value;assert.equal(src,'id,value\n'+fixture.clean.map(r=>r[0]+','+(r[2]??'')).join('\n'));
assert(live.includes('one mapping')&&live.includes('20 data rows')&&live.includes('site%3Ainvoice-preflight'));
vm.runInNewContext(page.split('<script>')[1].split('</script>')[0],{document:{getElementById:id=>ui[id]}});
const swapped=ui.out.textContent;assert.equal(swapped,'0007   [blank/vide] → 0\n0008   0 → [blank/vide]');
ui.fix.onclick();assert.equal(ui.out.textContent,'Match / Identique');
function check(v){ui.b.value=v;ui.b.oninput();assert.equal(ui.out.textContent,'');ui.go.onclick();return ui.out.textContent}
const changed=check(src.replace('0007','7'));assert(changed.includes('0007   [blank/vide] → [ID absent]')&&changed.includes('7   [ID absent] → [blank/vide]'));
for(const bad of [src+'\n0007,0',src+'\n1,2,3',src.replace('120',' 120'),'id,value\n'+Array.from({length:21},(_,i)=>i+',0').join('\n')])assert(check(bad).startsWith('Check format'));
assert(check('id,value\n0009,120\n0008,0\n0007,').startsWith('Match'));
console.log(JSON.stringify({swapped,changed,clean:true,reordered:true,invalidHeld:4,scope:'Node DOM stubs, fictional rows, saved destination wording only',sha256:crypto.createHash('sha256').update(page).digest('hex')},null,2))