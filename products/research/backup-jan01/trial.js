const fs=require('fs'),assert=require('assert'),vm=require('vm'),html=fs.readFileSync('products/sites/price-restore/index.html','utf8');
assert.equal(require('crypto').createHash('sha256').update(html).digest('hex'),'16e45ab291d15a251ab9cb46dd305efba0ae05d97ac2dda32a628f5fbcf61796');
const boxes=Array.from(html.matchAll(/<textarea[^>]*>([^<]*)<\/textarea>/g),m=>({value:m[1]})),run={},result={};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document:{querySelectorAll:()=>boxes,getElementById:k=>({run,result})[k]}},{timeout:1000});
const original=[['001','P1','V1','S','110.00'],['002','P1','V2','M','40.00']];
function test(key,value){
 const rows=structuredClone(original);rows[0][key]=value;
 boxes[3].value=rows.map(r=>r[0]+' '+r[4]).join('\n');run.onclick();
 const changes=rows.flatMap(r=>{const b=original.find(x=>x[0]===r[0]);return r.flatMap((v,i)=>v===b[i]?[]:[{sku:r[0],field:['sku','product','variant','size','price'][i],before:b[i],after:v}])});
 assert.equal(result.textContent.split('Match / Conforme').length===3,key!==4);
 assert.equal(changes.length,value==='V1'?0:1);
 return {worksheet:result.textContent,changes}
}
console.log(JSON.stringify({mode:'fictional two unique SKUs, Node DOM stubs only',clean:test(2,'V1'),replacement:test(2,'V9'),option:test(3,'L'),parent:test(1,'P2'),price:test(4,'111.00')},null,2))