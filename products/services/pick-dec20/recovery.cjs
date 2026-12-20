const fs=require('fs'),assert=require('assert/strict'), elements={},log=[];
global.document={createElement:()=>({}),getElementById:id=>elements[id]??={focus(){},replaceChildren(...rows){this.rows=rows.map(x=>x.textContent)}}};
require('vm').runInThisContext(fs.readFileSync('pick.html','utf8').split('<script>')[1].split('</script>')[0]);

for(const value of ['07','007','007','007','7',null,null,'007','7']){
elements.sku.value=value;if(value===null)elements.undo.onclick();else elements.form.onsubmit({preventDefault(){}});
log.push([value,elements.status.textContent,elements.lines.rows])}
assert.deepEqual(log[6][2],['007 — 1 of 2','7 — 0 of 1']);assert.deepEqual(log[8][2],log[4][2]);assert.equal(log[8][1],'Recorded 7 · Order complete');console.log(JSON.stringify(log,null,2))
