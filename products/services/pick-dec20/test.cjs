const fs=require('fs'),assert=require('assert/strict'), elements={},log=[];
global.document={createElement:()=>({}),getElementById:id=>elements[id]??={focus(){},replaceChildren(...rows){this.rows=rows.map(x=>x.textContent)}}};
require('vm').runInThisContext(fs.readFileSync('pick.html','utf8').split('<script>')[1].split('</script>')[0]);
for(const [value,expected] of [[null,'Nothing to undo · 3 remaining'],['07','Unknown SKU · 3 remaining'],['007','Recorded 007 · 2 remaining'],['007','Recorded 007 · 1 remaining'],['007','Already filled 007 · 1 remaining'],['7','Recorded 7 · Order complete'],[null,'Removed 7 · 1 remaining'],['7','Recorded 7 · Order complete']]){
 elements.sku.value=value;if(value===null)elements.undo.onclick();else elements.form.onsubmit({preventDefault(){}});
 assert.equal(elements.status.textContent,expected);log.push([value,elements.status.textContent,elements.lines.rows])}
assert.deepEqual(elements.lines.rows,['007 — 2 of 2','7 — 1 of 1']);console.log(JSON.stringify(log,null,2))