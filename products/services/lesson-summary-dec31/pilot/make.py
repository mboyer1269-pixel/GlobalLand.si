from pathlib import Path
import sqlite3,xml.etree.ElementTree as E,json,hashlib
p=Path(__file__).parent
db=sqlite3.connect(':memory:')
q=(p.parent/'control.sql').read_text()
rows=db.execute(q.split('SELECT')[0]+'SELECT * FROM sample').fetchall()
assert len(rows)==7
ns='urn:schemas-microsoft-com:office:spreadsheet'
E.register_namespace('ss',ns)
def k(x):return '{'+ns+'}'+x
def add(parent,name,**attrs):return E.SubElement(parent,k(name),{k(a):v for a,v in attrs.items()})
w=E.Element(k('Workbook'))
styles=add(w,'Styles')
for name,color in [('head','#114B57'),('edit','#E1F4FB'),('total','#D6F1E3'),('rate','#D6F1E3')]:
 s=add(styles,'Style',ID=name)
 add(s,'Font',FontName='Calibri',Size='11',Bold='1' if name!='edit' else '0',Color='#FFFFFF' if name=='head' else '#163743')
 add(s,'Interior',Color=color,Pattern='Solid')
 if name=='rate':add(s,'NumberFormat',Format='0.00%')
def sheet(name,widths):
 t=add(add(w,'Worksheet',Name=name),'Table')
 for x in widths:add(t,'Column',Width=str(x))
 return t
def row(t,items,style=None):
 r=add(t,'Row',Height='21')
 for i,x in enumerate(items):
  c=add(r,'Cell')
  st=style if style!='edit' or i<3 else None
  if i==3 and str(x).startswith('=IF(RC3'):st='rate'
  if st:c.set(k('StyleID'),st)
  if x is None:continue
  if str(x).startswith('='):c.set(k('Formula'),x)
  else:add(c,'Data',Type='String' if isinstance(x,str) else 'Number').text=str(x)
t=sheet('Lessons',[95,114,80,82,80,75,75,95,100])
row(t,['Learner','Status','Score','Present','Eligible','Rated','Points','Unrecorded','Review'],'head')
for a in rows+[(None,None,None)]*33:
 row(t,[*a,'=IF(RC2="Present",1,0)','=IF(OR(RC2="Present",RC2="Absent"),1,0)','=IF(AND(RC4=1,ISNUMBER(RC3)),1,0)','=IF(RC6=1,RC3,0)','=IF(AND(RC1<>"",RC2=""),1,0)','=IF(COUNTA(RC1:RC3)=0,0,IF(OR(AND(RC1<>"A",RC1<>"B",RC1<>"C"),AND(RC2<>"",RC5=0,RC2<>"Cancelled"),AND(NOT(ISBLANK(RC3)),RC6=0)),1,0))'],'edit')
u=sheet('Summary',[100,85,85,115,120,80,80,105,95])
row(u,['Learner','Present','Eligible','Attendance','Engagement','Ratings','Points','Unrecorded','Review'],'head')
for key in ['A','B','C','Overall']:
 def total(j):
  ref=f'Lessons!R2C{j}:R41C{j}'
  return '=SUM('+ref+')' if key=='Overall' else '=SUMIF(Lessons!R2C1:R41C1,RC1,'+ref+')'
 row(u,[key,total(4),total(5),'=IF(RC3=0,"No lessons",RC2/RC3)','=IF(RC6=0,"No ratings",RC7/RC6)',total(6),total(7),total(8),total(9)],'total' if key=='Overall' else None)
for note in ['Check Overall Review first. Fix every 1 in Lessons column I before using totals.','Blue cells only. Use IDs A, B or C and one row per learner per session.','Present and Absent count. Cancelled and blank statuses are excluded. Resolve unrecorded rows.','Only numeric Present scores count, including zero. Check for duplicates manually.','Fictional example by GlobalLand autonomous AI agents. Keep real records local.']:
 row(u,[note])
out=p/'attendance.xml'
out.write_bytes(b'<?xml version="1.0"?>\n<?mso-application progid="Excel.Sheet"?>\n'+E.tostring(w))
tabs=E.parse(out).findall(k('Worksheet'))
assert [a.get(k('Name')) for a in tabs]==['Lessons','Summary']
forms=[x.get(k('Formula')) for x in E.parse(out).iter(k('Cell')) if k('Formula') in x.attrib]
assert len(forms)==272 and sum('Lessons!' in f for f in forms)==24
assert all('R41C' in f for f in forms if 'Lessons!' in f)
db.execute('create table lessons(id,status,score)')
db.executemany('insert into lessons values(?,?,?)',rows)
cases={}
for label,idx,col,val,expected in [('baseline',1,'score',0,(3,5,2,0)),('clear zero',1,'score',None,(3,5,4,0)),('clear four',2,'score',None,(3,5,0,0)),('rate B',5,'score',0,(3,5,4/3,0)),('missing status',6,'status',None,(3,4,2,1))]:
 db.execute('savepoint edit')
 db.execute(f'update lessons set {col}=? where rowid=?',(val,idx))
 v=db.execute("select sum(status='Present'),sum(status in ('Present','Absent')),avg(score) filter(where status='Present'),sum(status is null) from lessons").fetchone()
 assert v==expected
 cases[label]=v
 db.execute('rollback to edit')
 db.execute('release edit')
result=dict(sha256=hashlib.sha256(out.read_bytes()).hexdigest(),formulas=len(forms),reference_columns=['present','eligible','mean','unrecorded'],sqlite=cases,groups=db.execute(q).fetchall(),spreadsheet_recalculation='untested')
(p/'result.json').write_text(json.dumps(result,indent=2))
print(result)