const fs=require('fs'),assert=require('assert/strict'),vm=require('vm'),hash=s=>require('crypto').createHash('sha256').update(s).digest('hex');
const src='products/services/date-entry-dec26/',dir='products/distribution/date-column-dec26/',site='products/sites/date-column-check/',read=p=>fs.readFileSync(p,'utf8');
const page=read(site+'index.html'),expected=JSON.parse(read(src+'date-lines.json')),dest=read(dir+'destination.html');
assert.equal(hash(dest),'f228c57ec732ff1c766a0d9df767eca2ba8234fde76b4f3dbe1caa3725448f62');
assert(dest.includes('you may mention interest in your email'));assert(page.includes(read(src+'date-lines.js')));
const el={};for(const [,id] of page.matchAll(/ id="(\w+)"/g))el[id]={value:'',focus(){this.focused=true}};
vm.runInNewContext(page.split('<script>')[1].split('</script>')[0],{document:{getElementById:id=>el[id]}},{timeout:1000});
function test(value){el.dates.value=value;el.dates.oninput();assert.equal(el.report.textContent,'');el.run.onclick();return el.report.textContent}
const raw=expected.map(x=>x.value).join('\r\n'),report=test(raw);
assert.equal(expected.length,14);assert.equal(test(raw+'\r\n'),report);assert.equal(report.split('\n')[0],'OK 3 · Review / À revoir 11');
const labels={calendar:'Check day',missing:'Supply date',format:'Use YYYY','year outside scope':'Check year'};
for(const r of expected){let line=report.split('\n').find(l=>l.startsWith('#'+r.line+' '));if(r.result==='ok')assert(!line);else assert(line.includes(JSON.stringify(r.value)+' → '+labels[r.result]))}
assert.equal(test(''),'Paste dates / Coller des dates');assert(test('<b>abc</b>').includes('"<b>abc</b>"'));assert(!page.includes('innerHTML'));el.demo.onclick();assert(el.report.textContent.startsWith('OK 1 · Review / À revoir 2'));el.reset.onclick();assert(el.dates.focused&&!el.dates.value&&!el.report.textContent);
const result={environment:'Node DOM stubs only',site_sha256:hash(page),destination_sha256:hash(dest),cases:14,report,extra:['empty','CRLF terminator','literal markup','edit clears','demo','reset and focus'],measurement:'14 days after verified publication. Count explicit date customization inquiries only when supported by permitted evidence. Unknown coverage or attribution stays unknown. Track accepted orders and Treasury receipts separately.'};
fs.writeFileSync(dir+'check.json',JSON.stringify(result,null,2));console.log(read(dir+'check.json'))