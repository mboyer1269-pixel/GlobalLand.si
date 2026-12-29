const fs=require('fs'),assert=require('assert'),crypto=require('crypto');
const html=fs.readFileSync('served.html','utf8');
assert.equal(crypto.createHash('sha256').update(html).digest('hex'),'f228c57ec732ff1c766a0d9df767eca2ba8234fde76b4f3dbe1caa3725448f62');
const check=Function(html.split('<script>')[1].split('document.getElementById("run")')[0]+';return check')();
const src=[{issue_ref:'0007',amount:0},{issue_ref:'0008',amount:'12.50'}];
let results={};
for(const [name,keys] of Object.entries({obsolete:['title','reward'],correct:['issue_ref','amount'],partial:['issue_ref','reward']})){
const rows=src.map(x=>keys.map(k=>String(x[k]??'')));
const csv=['Reference,Amount',...rows.map(x=>x.join(','))].join('\n');
const structure=check(csv);
assert.deepStrictEqual(structure,{dataRows:2,columns:2,errors:[]});
const discrepancies=rows.flatMap((r,i)=>r.flatMap((v,j)=>{const k=['issue_ref','amount'][j],expected=String(src[i][k]);return v===expected?[]:[{record:i+1,key:k,expected,actual:v}]}));
assert.equal(discrepancies.length,{obsolete:4,partial:2,correct:0}[name]);results[name]={csv,structure,discrepancies};
}
console.log(JSON.stringify(results,null,2));