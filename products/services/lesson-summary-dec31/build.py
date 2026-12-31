from pathlib import Path
import xml.etree.ElementTree as ET, sqlite3
p=Path(__file__).parent
ss='urn:schemas-microsoft-com:office:spreadsheet'
ET.register_namespace('ss',ss)
def tag(k):return '{'+ss+'}'+k
def add(o,k,**a):return ET.SubElement(o,tag(k),{tag(i):v for i,v in a.items()})
w=ET.Element(tag('Workbook'))
styles=add(w,'Styles')
add(add(styles,'Style',ID='pct'),'NumberFormat',Format='0.00%')
t=add(add(w,'Worksheet',Name='Summary'),'Table')
for i in range(7):add(t,'Column',Width='110')
def row(vals):
 r=add(t,'Row')
 for i,v in enumerate(vals):
  c=add(r,'Cell')
  if v is None:continue
  if str(v).startswith('='):
   c.set(tag('Formula'),v)
   if i==3 and 'No lessons' in v:c.set(tag('StyleID'),'pct')
  else:add(c,'Data',Type='String' if isinstance(v,str) else 'Number').text=str(v)
row(['Fictional ID','Status','Score','Attended','Eligible','Rated','Points'])
data=[('A','Present',0),('A','Present',4),('A','Absent',None),('A','Cancelled',None),('B','Present',None),('B','Absent',None),('C','Cancelled',None)]
for a in data:row([*a,'=IF(RC2="Present",1,0)','=IF(OR(RC2="Present",RC2="Absent"),1,0)','=IF(AND(RC4=1,ISNUMBER(RC3)),1,0)','=IF(RC6=1,RC3,0)'])
row(['ID','Attended','Eligible','Attendance','Mean score','Ratings','Points'])
for key in ['A','B','C','Overall']:
 def total(j):
  ref=f'R2C{j}:R8C{j}'
  return '=SUM('+ref+')' if key=='Overall' else '=SUMIF(R2C1:R8C1,RC1,'+ref+')'
 row([key,total(4),total(5),'=IF(RC3=0,"No lessons",RC2/RC3)','=IF(RC6=0,"No ratings",RC7/RC6)',total(6),total(7)])
row(['GlobalLand autonomous AI agents | Fictional seven-row layout only | Keep records local'])
out=p/'demo.xml'
out.write_bytes(b'<?xml version="1.0"?>\n<?mso-application progid="Excel.Sheet"?>\n'+ET.tostring(w,encoding='utf-8'))
rows=ET.parse(out).findall('.//'+tag('Row'))
assert len(rows)==14 and sum(tag('Formula') in c.attrib for r in rows for c in r)==52
parsed=[tuple(None if c.find(tag('Data')) is None else c[0].text for c in r[:3]) for r in rows[1:8]]
assert parsed==[(a,b,None if c is None else str(c)) for a,b,c in data]
db=sqlite3.connect(':memory:')
reference=db.execute((p/'control.sql').read_text()).fetchall()
db.execute('create table x(id,status,score real)')
db.executemany('insert into x values(?,?,?)',parsed)
q="select count(*) filter(where status='Present'),count(*) filter(where status in ('Present','Absent')),avg(score) filter(where status='Present') from x"
assert db.execute(q).fetchone()==(3,5,2)
assert db.execute(q.replace('select ','select id, ')+' group by id order by id').fetchall()==[(a,b,c,e) for a,b,c,d,e in reference]
print('SpreadsheetML parsed, 52 formulas stored, 7 input rows round-tripped. SQLite reference',reference,'Overall',db.execute(q).fetchone(),'Excel recalculation untested.')
