const fs=require('fs'),vm=require('vm'),assert=require('assert'),html=fs.readFileSync('products/sites/price-restore/index.html','utf8'),boxes=Array.from(html.matchAll(/<textarea[^>]*>([^<]*)<\/textarea>/g),m=>({value:m[1]})),result={},run={};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document:{querySelectorAll:()=>boxes,getElementById:k=>({run,result})[k]}});
const [a,b,c,d]=boxes.map(x=>x.value),results={};
function trial(name,values){boxes.forEach((x,i)=>{x.value=values[i];x.oninput();assert(result.textContent.startsWith('Run again'))});run.onclick();return results[name]=result.textContent}
const ok=trial('clean',[a,b,c,a]);assert.equal(ok.split('Match / Conforme').length,3);
assert(trial('swap',[a,b,'001 45.00\n002 120.00',a]).includes('-75.00'));
assert(trial('partial_undo',[a,b,c,d]).includes('002 40.00 → 45.00 (+5.00)'));
assert(trial('lost_zero',[a,b,c,a.slice(2)]).includes('001 missing'));
for(const [k,v] of Object.entries({duplicate:[a,b,c.replace('002','001'),a],extra:[a,b,c,a+'\n003 5.00'],bad:[a,b,'',a],baseline:[a,b.slice(2),c,a],precision:[a,b,c+'0',a]}))assert(trial(k,v).startsWith('STOP'));
assert.equal(trial('reorder',[a,b,c.split('\n').reverse().join('\n').replaceAll('.',','),a]),ok);
console.log(JSON.stringify({sha256:require('crypto').createHash('sha256').update(html).digest('hex'),runtime:process.version,mode:'Node DOM stubs',results},null,2))