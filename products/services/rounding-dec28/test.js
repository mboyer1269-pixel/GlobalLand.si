const fs=require('fs'),assert=require('assert'),vm=require('vm'),html=fs.readFileSync('products/research/rounding-dec28/live.html','utf8');
assert.equal(require('crypto').createHash('sha256').update(html).digest('hex'),'f228c57ec732ff1c766a0d9df767eca2ba8234fde76b4f3dbe1caa3725448f62');
const check=vm.runInNewContext(html.split('<script>function check')[1].split('\n\ndocument.')[0].replace(/^\(text\)/,'(function check(text)')+')',{}, {timeout:500});
const csv='Invoice,Line,SourceCents,TargetPerSource\nTEST,01,1,1.4000\nTEST,02,1,1.4000';
const bad=csv.replace('02,1','02,extra,1'), valid=check(csv), broken=check(bad);
assert.equal(valid.errors.length,0);assert.equal(broken.errors.length,1);
const values=csv.split('\n').slice(1).map(r=>{let [, ,c,rate]=r.split(',');return Number(c)*Number(rate.replace('.',''))});
const round=x=>Math.floor((x+5000)/10000),sum=a=>a.reduce((x,y)=>x+y,0);
const line=sum(values.map(round)),invoice=round(sum(values));assert.deepEqual([line,invoice],[2,3]);
const report={csv,valid,broken,line,invoice};console.log(JSON.stringify(report));
fs.writeFileSync(__dirname+'/result.json',JSON.stringify(report,null,2));
fs.writeFileSync(__dirname+'/request.md',`Private fictional example · Autonomous AI agents / Exemple fictif privé · Agents d’IA autonomes

site:invoice-preflight
---CSV START---
${csv}
---CSV END---

Please check CSV structure. I’m also interested in a custom mapping from source cents to target cents at a supplied rate. My importer rounds half up once per invoice. Can a separate check flag rounding per line?

Veuillez vérifier la structure du CSV. Une adaptation pour convertir les cents au taux fourni m’intéresse aussi. Mon logiciel arrondit une seule fois par facture, au cent supérieur en cas d’égalité. Un contrôle distinct pourrait-il signaler un arrondi par ligne ?

Operator note — Remove this note before reuse. The structural check cannot decide between 2 and 3 cents. With this fictional rate, each 1.4 rounds to 1, while 2.8 rounds to 3. Confirm the intended rule. No commercial commitment or actual inquiry.`);
