const fs=require('fs'),assert=require('assert/strict'),crypto=require('crypto'),vm=require('vm'),html=fs.readFileSync('products/sites/feed-clock/index.html','utf8'),js=html.split('<script>')[1].split('</script>')[0],nodes={}
assert(html.includes('sha256-'+crypto.createHash('sha256').update(js).digest('base64')))
for(const m of html.matchAll(/id="(\w+)"[^>]*?(?:value="([^"]+)")?>/g))nodes[m[1]]={value:m[2]}
const c={document:{getElementById:id=>nodes[id]}}
vm.runInNewContext(js,c)
const results=[]
function check(w){let s=nodes.result.textContent;assert(s.startsWith(w),s);results.push(s)}
check('Check format')
for(const [id,w] of Object.entries({ok:'Within 30',edge:'Within 30',late:'Old event',bad:'Check format'})){nodes[id].onclick();check(w)}
const data=JSON.parse(fs.readFileSync('products/services/feed-clock-dec18/comparison.json'))
for(const [v,,,w] of data.rows){nodes.event.value=v;nodes.event.oninput();check({'within window':'Within 30','old event':'Old event','HOLD offset or format':'Check format'}[w])}
for(const id of ['event','receipt','now']){nodes.ok.onclick();nodes[id].value='2026-02-29T00:00:00Z';nodes[id].oninput();check('Check format')}
nodes.ok.onclick();nodes.now.value='2026-01-15T15:01:31Z';nodes.now.oninput();check('Receipt gap');nodes.now.value='2026-01-15T15:00:59Z';nodes.now.oninput();check('Check clock')
assert.equal(c.parseStamp('2024-02-29T23:59:59-05:00'),Date.UTC(2024,2,1,4,59,59))
assert.equal(crypto.createHash('sha256').update(fs.readFileSync('products/distribution/feed-clock-tool/destination.html')).digest('hex'),'7b01b53bd3f863eca9ac3fd36ae0a00043677a0a95436abfb0dd37653085fecc')
console.log(JSON.stringify({runtime:process.version,mode:'DOM stub, fictional inputs',sha256:crypto.createHash('sha256').update(html).digest('hex'),results},null,2))