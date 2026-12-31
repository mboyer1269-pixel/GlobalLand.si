const fs=require('fs'),vm=require('vm'),assert=require('assert'),crypto=require('crypto');
const live=fs.readFileSync('products/research/attendance-inbound-dec31/invoice-live.html','utf8'),cases=JSON.parse(fs.readFileSync('products/distribution/educator-dec31/results.json')).cases;
const fix=`const csvBox=document.getElementById('csv'), choice=document.getElementById('file'), runCheck=document.getElementById('run'), report=document.getElementById('result');
let revision=0;
const pending='Run the check on this text. / Vérifiez ce texte.';
csvBox.oninput=()=>{revision++;choice.value='';runCheck.disabled=false;report.textContent=pending};
runCheck.onclick=()=>{if(!runCheck.disabled)report.textContent=JSON.stringify(check(csvBox.value),null,2)};
choice.onchange=async e=>{
 const file=e.target.files[0], id=++revision;
 if(!file){runCheck.disabled=false;report.textContent=pending;return}
 csvBox.value='';runCheck.disabled=true;report.textContent='Reading file… / Lecture du fichier…';
 try{const value=await file.text();if(id!==revision)return;csvBox.value=value;report.textContent=pending}
 catch{if(id!==revision)return;choice.value='';report.textContent='Read failed. Choose again or paste CSV. / Échec de lecture. Réessayez ou collez le CSV.'}
 finally{if(id===revision)runCheck.disabled=false}
};`;
const start=live.indexOf('document.getElementById("run").onclick'),end=live.indexOf('</script>',start);assert(start>0&&end>start);
const candidate=live.slice(0,start)+fix+live.slice(end);
async function test(html){
 const d={csv:{},file:{},result:{},run:{}};
 vm.runInNewContext(html.slice(html.lastIndexOf('<script>',start)+8,html.indexOf('</script>',start)),{document:{getElementById:id=>d[id]}},{timeout:500});
 const edit=v=>{d.csv.value=v;d.csv.oninput?.()},load=text=>d.file.onchange({target:{files:[{text}]}}),bad=cases[0].csv,good=cases[1].csv;
 for(const c of cases){edit(c.csv);d.run.onclick();const {csv,...expected}=c;assert.deepStrictEqual(JSON.parse(d.result.textContent),expected)}
 edit(good);d.run.onclick();const before=d.result.textContent;edit(bad);const staleEdit=d.result.textContent===before;
 edit(good);d.run.onclick();await load(async()=>bad);const staleLoad=d.result.textContent===before;
 let release;const slow=()=>load(()=>new Promise(r=>release=r));let p=slow();const locked=!!d.run.disabled;await load(async()=>bad);release(good);await p;const lostFile=d.csv.value!==bad;
 p=slow();edit(bad);release(good);await p;const lostEdit=d.csv.value!==bad;
 try{await load(async()=>{throw Error('fictional')})}catch{}
 return {staleEdit,staleLoad,locked,lostFile,lostEdit,errorShown:d.result.textContent.includes('Échec')&&!d.run.disabled&&d.csv.value===''};
}
(async()=>{const baseline=await test(live),patched=await test(candidate);assert(baseline.staleEdit&&baseline.staleLoad);assert.deepStrictEqual(patched,{staleEdit:false,staleLoad:false,locked:true,lostFile:false,lostEdit:false,errorShown:true});
const result={method:'Node DOM stubs, fictional CSV only',sha256:crypto.createHash('sha256').update(live).digest('hex'),baseline,patched};
fs.writeFileSync(__dirname+'/handlers.js',fix);fs.writeFileSync(__dirname+'/results.json',JSON.stringify(result,null,2));console.log(result)})().catch(e=>{console.error(e);process.exitCode=1})