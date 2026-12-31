const fs=require('fs'),assert=require('assert/strict'),crypto=require('crypto')
const html=fs.readFileSync('products/research/attendance-inbound-dec31/invoice-live.html','utf8'),sha=crypto.createHash('sha256').update(html).digest('hex')
assert.equal(sha,'f228c57ec732ff1c766a0d9df767eca2ba8234fde76b4f3dbe1caa3725448f62')
const src=html.split('<script>')[1].split('document.getElementById')[0]
const check=Function(src+';return check')()
const broken='session,status,status\nA,Present,0\nB,Absent\nC,Present,4'
const fixed='session,status,score\nA,Present,0\nB,Absent,\nC,Present,4'
const cases=[broken,fixed,fixed.replace('Absent,','Absent,0')].map(csv=>({csv,...check(csv)}))
assert.deepEqual(cases[0].errors,['Row 3 has 2 columns; expected 3','Duplicate header: status'])
for(const c of cases){assert.equal(c.columns,3);assert.equal(c.dataRows,3)}
for(const c of cases.slice(1))assert.deepEqual(c.errors,[])
console.log(JSON.stringify({sha,cases},null,2))