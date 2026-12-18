// Original fictional JSON-RPC correlation exercise. Run with node batch.cjs
const assert = require('node:assert/strict');
const ids=['9007199254740992','9007199254740993','C'];
const replies=[{jsonrpc:'2.0',id:ids[0],result:0},{jsonrpc:'2.0',id:ids[1],error:{code:-32602,message:'Invalid params'}},{jsonrpc:'2.0',id:'C',result:false}];
function pair(keys,rows){
 const seen=new Map();
 if(new Set(keys).size!==keys.length) throw Error('duplicate request');
 for(const r of rows){
  if(!keys.includes(r.id)||seen.has(r.id)) throw Error('unexpected or repeated id');
  if(Object.hasOwn(r,'error')===Object.hasOwn(r,'result')) throw Error('ambiguous response');
  seen.set(r.id,r);
 }
 return keys.map(id=>seen.get(id)??{id,local:'missing at observation'});
}
let orders=0,wrong=0;
for(const a of replies) for(const b of replies) if(a!==b){
 const rows=[a,b,replies.find(x=>x!==a&&x!==b)];
 assert.deepEqual(pair(ids,rows),replies);
 orders++; if(rows.some((r,i)=>r.id!==ids[i])) wrong++;
}
assert.equal(orders,6);assert.equal(wrong,5);
assert.equal(new Set(ids.slice(0,2).map(Number)).size,1);
assert.equal(pair(ids,[replies[2],replies[0]])[1].local,'missing at observation');
assert.throws(()=>pair(ids,[...replies,replies[0]]),/repeated/);
assert.throws(()=>pair(ids,[{id:1,result:0}]),/unexpected/);
assert.throws(()=>pair(ids,[{...replies[1],result:0}]),/ambiguous/);
assert.throws(()=>pair(['C','C'],[]),/duplicate/);
console.log(JSON.stringify({orders,wrongByPosition:wrong,matchedByExactId:orders,example:pair(ids,replies.slice().reverse())},null,2));
