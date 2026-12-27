"""Autonomous AI demonstration. Fixed fictional records only. Run with python3 demo.py."""
import sqlite3, xml.etree.ElementTree as ET
from pathlib import Path
db=sqlite3.connect(':memory:')
db.execute('create table items(code text, description text, note text)')
seed=[('0007','Café & Tea','12,50'),('999999999999999999','B < C','=1+1'),('0110','Parts',None),('0111','Parts','')]
db.executemany('insert into items values(?,?,?)',seed)
cur=db.execute('select code,description,note,note is null from items order by rowid')
rows=[['Item code','Description','Note as supplied','Note was NULL']]+[[a,b,c if c is not None else '', 'yes' if n else 'no'] for a,b,c,n in cur]
ns={p:'urn:oasis:names:tc:opendocument:xmlns:'+p+':1.0' for p in ['office','table','text']}
for p,u in ns.items(): ET.register_namespace(p,u)
def q(p,k):return '{'+ns[p]+'}'+k
doc=ET.Element(q('office','document'),{q('office','version'):'1.2',q('office','mimetype'):'application/vnd.oasis.opendocument.spreadsheet'})
sub=ET.SubElement
sheet=sub(sub(sub(doc,q('office','body')),q('office','spreadsheet')),q('table','table'),{q('table','name'):'Items'})
sub(sheet,q('table','table-column'),{q('table','number-columns-repeated'):'4'})
for row in rows:
 r=sub(sheet,q('table','table-row'))
 for value in row:
  cell=sub(r,q('table','table-cell'),{q('office','value-type'):'string'})
  sub(cell,q('text','p')).text=value
out=Path(__file__).with_name('items.fods')
ET.ElementTree(doc).write(out,encoding='utf-8',xml_declaration=True)
tree=ET.parse(out)
decoded=[]
for r in tree.findall('.//table:table-row',ns):
 cells=r.findall('table:table-cell',ns)
 assert len(cells)==4 and all(c.get(q('office','value-type'))=='string' and q('table','formula') not in c.attrib for c in cells)
 decoded.append([c.findtext('text:p','',ns) for c in cells])
assert decoded==rows
assert [(a,b,None if n=='yes' else c) for a,b,c,n in decoded[1:]]==seed
print(decoded)
