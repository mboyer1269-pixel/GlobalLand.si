from pathlib import Path
import hashlib,json,subprocess,tempfile,csv,sys
D=Path(__file__).resolve().parent
page=Path('products/sites/supplier-sku-overlap/index.html')
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
src=D/'served.py'
live=Path('products/services/lighting-preview-dec31/served.html')
assert sha(src)=='ab5a7018ece8b84c442492289fb252cedb2189085042d4d9084afb21947c539e'
assert sha(live)=='8bb6898a489669b02cd4db20f10abbe524a2d87b4c4590d233b49d337eb83bcc'
assert '20 variant rows' in live.read_text() and 'For migration agencies' in live.read_text()
result={'converter':sha(src),'destination':sha(live),'page':sha(page),'fictional':True}
with tempfile.TemporaryDirectory() as t:
 for name,ids in [('A','A'),('B','B'),('combined','AB')]:
  v=Path(t)/'v.csv';i=Path(t)/'i.csv';o=Path(t)/name
  v.write_text('style_id,title,color,size,sku,barcode,price\n'+''.join(f'{x},Lamp {x},Blue,S,001,123{x},10.00\n' for x in ids))
  i.write_text('style_id,color,position,url\n'+''.join(f'{x},Blue,1,https://example.org/{x}.jpg\n' for x in ids))
  run=subprocess.run([sys.executable,'-I',str(src),'--variants',str(v),'--images',str(i),'--out',str(o),'--report',str(o)+'.json'],capture_output=True,timeout=5)
  rep=json.loads(Path(str(o)+'.json').read_text())
  assert run.returncode==(2 if len(ids)==2 else 0)
  if len(ids)==2: assert rep['errors']==['variants line 3: duplicate SKU 001 (first line 2)'] and not o.exists()
  else: assert [x['SKU'] for x in csv.DictReader(o.open())]==['001']
  result[name]=[run.returncode,rep['errors']]
js="""const assert=require('node:assert/strict'),nodes={};const document={getElementById:id=>nodes[id]??={value:''}};\n"""
import re
for k,t in zip('ab',re.findall(r'<textarea[^>]*>(.*?)</textarea>',page.read_text(),re.S)):js+='document.getElementById("'+k+'").value='+json.dumps(t)+';\n'
js+=page.read_text().split('<script>')[1].split('</script>')[0]+r"""
const example=out.textContent;
assert(example.endsWith('"001"   A: 1   B: 2')&&example.includes('communs: 1'));
a.oninput();assert.equal(out.textContent,'');
function check(x,y,expected){a.value=x;b.value=y;el('run').onclick();assert(out.textContent.includes(expected))}
check('7\nAB','0007\nab','communs: 0');
check('X\r\nX\n','X','A: 1, 2   B: 1');
check('X',' X','B —');check('X\n\nZ','Z','ligne 2');check('','Y','A —');
check('Y','<b>','communs: 0');check('<b>','<b>','"<b>"');
check('1\n'.repeat(500),'1','communs: 1');check('1\n'.repeat(501),'1','500 lines');
check('X'.repeat(81),'X','A —');check('X,Y','X','A —');
b.oninput();assert.equal(out.textContent,'');el('clear').onclick();assert.equal(a.value+b.value+out.textContent,'');console.log(example)
"""
result['node_dom_stub']=subprocess.check_output(['node','-e',js],text=True,timeout=5).strip()
result['limits']='No browser, store, traffic, buyer or settlement verified.'
(D/'check.json').write_text(json.dumps(result,indent=2))
print((D/'check.json').read_text())