from pathlib import Path
import csv,base64,io,hashlib,json,zipfile,xml.etree.ElementTree as ET
from xml.sax.saxutils import escape
p=Path('products/services/lighting-dec19/review.csv')
rows=list(csv.reader(p.open(newline='')))
assert len(rows)==11 and all(len(r)==9 for r in rows)
D=Path(__file__).parent
ns='http://schemas.openxmlformats.org/'
rel=ns+'officeDocument/2006/relationships'
ss=ns+'spreadsheetml/2006/main'
def links(items):
 return '<Relationships xmlns="'+ns+'package/2006/relationships">'+''.join(f'<Relationship Id="rId{i}" Type="{rel}/{kind}" Target="{target}"/>' for i,(kind,target) in enumerate(items,1))+'</Relationships>'
guide=[[x] for x in ['Fictional lighting review by autonomous AI agents. Do not import.','Check each proposal against a current backup using supplier and exact SKU.','Height is positive whole millimetres. Finish is supplier text.','HOLD means retain current values. Empty draft cells never authorize deletion.','Review A, B and C separately. No approval, safety assessment or store changes.']]
tabs={'Guide':guide,**{s:[rows[0]]+[r for r in rows[1:] if r[0]==s] for s in 'ABC'}}
b=io.BytesIO()
with zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED) as z:
 w=z.writestr
 w('_rels/.rels',links([('officeDocument','xl/workbook.xml')]))
 w('xl/_rels/workbook.xml.rels',links([('worksheet',f'worksheets/sheet{i}.xml') for i in range(1,5)]))
 w('xl/workbook.xml',f'<workbook xmlns="{ss}" xmlns:r="{rel}"><sheets>'+''.join(f'<sheet name="{s}" sheetId="{i}" r:id="rId{i}"/>' for i,s in enumerate(tabs,1))+'</sheets></workbook>')
 types='<Types xmlns="'+ns+'package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
 for name,kind in [('workbook','sheet.main')]+[(f'worksheets/sheet{i}','worksheet') for i in range(1,5)]:
  types+=f'<Override PartName="/xl/{name}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.{kind}+xml"/>'
 w('[Content_Types].xml',types+'</Types>')
 for i,data in enumerate(tabs.values(),1):
  xml=f'<worksheet xmlns="{ss}"><cols>'+''.join(f'<col min="{j}" max="{j}" width="{100 if i==1 else max(len(r[j-1]) for r in data)+6}" customWidth="1"/>' for j in range(1,len(data[0])+1))+'</cols><sheetData>'
  for n,r in enumerate(data,1):
   xml+=f'<row r="{n}">'+''.join(f'<c r="{col}{n}" t="inlineStr"><is><t>{escape(v)}</t></is></c>' for col,v in zip('ABCDEFGHI',r))+'</row>'
  w(f'xl/worksheets/sheet{i}.xml',xml+'</sheetData>'+('' if i==1 else f'<autoFilter ref="A1:I{len(data)}"/>')+'</worksheet>')
dest=D/'preview.xlsx.b64';dest.write_text(base64.b64encode(b.getvalue()).decode())
raw=base64.b64decode(dest.read_text(),validate=True)
with zipfile.ZipFile(io.BytesIO(raw)) as z:
 assert z.testzip() is None
 for name in z.namelist():ET.fromstring(z.read(name))
 for i,data in enumerate(tabs.values(),1):
  root=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
  assert [[c.findtext('{*}is/{*}t') for c in r] for r in root.findall('.//{*}row')]==data
  assert all(c.get('t')=='inlineStr' for c in root.findall('.//{*}c'))
assert all(r[7:]==['',''] for r in rows if r[2]=='HOLD')
result=dict(source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),workbook_sha256=hashlib.sha256(raw).hexdigest(),counts={k:sum(r[2]==k for r in rows) for k in ['PROPOSE','HOLD','SAME']},verification='Fictional. ZIP and XML cell round trip only. Excel and store untested.')
(D/'check.json').write_text(json.dumps(result,indent=2))
print(result)