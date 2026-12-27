const assert=require('node:assert/strict');
const nodes={sku:{value:'7'},gtin:{value:'00012345600012'},restore:{},result:{}};
const document={getElementById:id=>nodes[id]};
function compare(s,g,rows){
 const ids=(v,i)=>v===''?[]:rows.filter(r=>r[i]===v).map(r=>r[0]);
 const a=ids(s,1), b=ids(g,2);
 const status=a.length>1||b.length>1?'AMBIGUOUS':!s?(b.length?'REVIEW FALLBACK':'HOLD'):!a.length?'UNMATCHED SKU':!b.length?'HOLD':a[0]===b[0]?'AGREE':'CONFLICT';
 return [status,a,b]
}
const rows=[[101,'0007','00012345600012'],[102,'7','00012345600029']];
const byId=id=>document.getElementById(id);
function show(){
 const [status,a,b]=compare(byId('sku').value,byId('gtin').value,rows);
 const fr={'AGREE':'Concordance','CONFLICT':'Conflit','HOLD':'Suspendre','UNMATCHED SKU':'SKU introuvable','REVIEW FALLBACK':'Vérifier le recours au GTIN','AMBIGUOUS':'Ambigu'};
 byId('result').textContent=status+' / '+fr[status]+' — SKU → '+(a.join(', ')||'∅')+' · GTIN → '+(b.join(', ')||'∅');
}
byId('sku').oninput=byId('gtin').oninput=show;
byId('restore').onclick=()=>{byId('sku').value='0007';byId('gtin').value='00012345600012';show()};
show();
const initial=nodes.result.textContent;
assert.match(initial,/CONFLICT.*102.*101/);
nodes.restore.onclick();
const corrected=nodes.result.textContent;
assert.match(corrected,/AGREE.*101.*101/);
nodes.sku.value=' 7';nodes.sku.oninput();assert.match(nodes.result.textContent,/UNMATCHED SKU/);
nodes.gtin.value='';nodes.gtin.oninput();assert.match(nodes.result.textContent,/GTIN → ∅/);
const cases=[{"row": {"ID": "", "SKU": "0007", "GTIN": "00012345600012", "Regular price": "12.50"}, "reference": [[101, "0007", "00012345600012"], [102, "7", "00012345600029"]], "sku_matches": [101], "gtin_matches": [101], "decision": "AGREE"}, {"row": {"ID": "", "SKU": "7", "GTIN": "00012345600012", "Regular price": "12.50"}, "reference": [[101, "0007", "00012345600012"], [102, "7", "00012345600029"]], "sku_matches": [102], "gtin_matches": [101], "decision": "CONFLICT"}, {"row": {"ID": "", "SKU": "7", "GTIN": "00012345600012", "Regular price": "12.50"}, "reference": [[101, "0007", "00012345600012"]], "sku_matches": [], "gtin_matches": [101], "decision": "UNMATCHED SKU"}, {"row": {"ID": "", "SKU": "", "GTIN": "00012345600012", "Regular price": "12.50"}, "reference": [[101, "0007", "00012345600012"], [102, "7", "00012345600029"]], "sku_matches": [], "gtin_matches": [101], "decision": "REVIEW FALLBACK"}, {"row": {"ID": "", "SKU": "", "GTIN": "", "Regular price": "12.50"}, "reference": [[101, "0007", "00012345600012"], [102, "7", "00012345600029"]], "sku_matches": [], "gtin_matches": [], "decision": "HOLD"}, {"row": {"ID": "", "SKU": "0007", "GTIN": "00012345600012", "Regular price": "12.50"}, "reference": [[101, "0007", "00012345600012"], [102, "7", "00012345600029"], [103, "0007", ""]], "sku_matches": [101, 103], "gtin_matches": [101], "decision": "AMBIGUOUS"}];
for(const c of cases)assert.deepEqual(compare(c.row.SKU,c.row.GTIN,c.reference),[c.decision,c.sku_matches,c.gtin_matches]);
console.log(JSON.stringify({initial,corrected,cases:cases.length,whitespace:true,blank:true}))