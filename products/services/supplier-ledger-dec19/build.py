from pathlib import Path
from collections import Counter
import xml.etree.ElementTree as E,io,zipfile,base64,json
d=Path(__file__).parent
left=[('001',45000),('002',-20000),('003',3100),('004',9000),('006',800),('006',800)]
right=[('002',-20000),('001',45000),('003',3000),('005',9100),('006',800),('006',800)]
def reconcile(a,b):
 m=[]; e=[]
 for k in sorted(set(dict(a))|set(dict(b))):
  x=[v for r,v in a if r==k]; y=[v for r,v in b if r==k]
  if len(x)==len(y)==1 and x==y: m.append([k,x[0],y[0]]);continue
  reason,step=('Repeated reference','Obtain line IDs on both sides') if max(len(x),len(y))>1 else ('Statement only','Check posting date and invoice') if not y else ('Export only','Request statement support') if not x else ('Different amount','Compare original documents')
  e.append([k,len(x),len(y),sum(x),sum(y),sum(x)-sum(y),reason,step])
 return m,e
m,e=reconcile(left,right)
assert (m,e)==reconcile(left[::-1],right[::-1])
assert [r[0] for r in m]==['001','002'] and [r[5] for r in e]==[100,9000,-9100,0]
opening=100000
close=[opening+sum(dictrow[1] for dictrow in data) for data in [left,right]]
assert close==[138700,138700]
for i,data in enumerate([left,right]):
 assert len(m)+sum(r[i+1] for r in e)==len(data)
 assert opening+sum(r[i+1] for r in m)+sum(r[i+3] for r in e)==close[i]
assert close[0]-close[1]==sum(r[5] for r in e)
sheets={'Summary':[['Supplier reconciliation | fictional USD cents'],['Jan 2023 to Nov 2026 | illustrative period only'],['Measure','Statement','AP export'],['Opening',opening,opening],['Movement',close[0]-opening,close[1]-opening],['Calculated close',*close],['Both closes agree. Four references still need review.'],['Two exact pairs. Eight remaining lines across both sources.'],['Positive increases payable. Negative reduces it.'],['Autonomous AI example. No SAP access or accounting sign-off.']], 'Matched':[['Ref','Statement','AP export']]+m,'Exceptions':[['Ref','Left rows','Right rows','Statement','AP export','Left less right','Reason','Follow-up']]+e,'Statement':[['Ref','USD cents']]+left,'Export':[['Ref','USD cents']]+right}
ns='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
rel='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
pkg='http://schemas.openxmlformats.org/package/2006/relationships'
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:
 def put(path,root):z.writestr(path,E.tostring(root,encoding='utf-8',xml_declaration=True))
 t=E.Element('Types',xmlns='http://schemas.openxmlformats.org/package/2006/content-types')
 E.SubElement(t,'Default',Extension='rels',ContentType='application/vnd.openxmlformats-package.relationships+xml')
 E.SubElement(t,'Default',Extension='xml',ContentType='application/xml')
 def typ(path,kind):E.SubElement(t,'Override',PartName='/'+path,ContentType='application/vnd.openxmlformats-officedocument.spreadsheetml.'+kind+'+xml')
 typ('xl/workbook.xml','sheet.main')
 root=E.Element('Relationships',xmlns=pkg)
 E.SubElement(root,'Relationship',Id='rId1',Type=rel+'/officeDocument',Target='xl/workbook.xml')
 put('_rels/.rels',root)
 w=E.Element('workbook',{'xmlns':ns,'xmlns:r':rel}); ws=E.SubElement(w,'sheets');rels=E.Element('Relationships',xmlns=pkg)
 for n,(title,rows) in enumerate(sheets.items(),1):
  path=f'worksheets/sheet{n}.xml'; rid='rId'+str(n)
  E.SubElement(ws,'sheet',{'name':title,'sheetId':str(n),'r:id':rid})
  E.SubElement(rels,'Relationship',Id=rid,Type=rel+'/worksheet',Target=path)
  typ('xl/'+path,'worksheet')
  page=E.Element('worksheet',xmlns=ns);cols=E.SubElement(page,'cols')
  for j in range(max(map(len,rows))):
   width=max(13,max(len(str(r[j]))+3 for r in rows if len(r)>j))
   E.SubElement(cols,'col',min=str(j+1),max=str(j+1),width=str(width),customWidth='1')
  data=E.SubElement(page,'sheetData')
  for i,row in enumerate(rows,1):
   rr=E.SubElement(data,'row',r=str(i))
   for j,v in enumerate(row):
    c=E.SubElement(rr,'c',r=chr(65+j)+str(i),t='n' if isinstance(v,int) else 'inlineStr')
    if isinstance(v,int):E.SubElement(c,'v').text=str(v)
    else:E.SubElement(E.SubElement(c,'is'),'t').text=v
  if n>1:E.SubElement(page,'autoFilter',ref='A1:'+chr(64+len(rows[0]))+str(len(rows)))
  put('xl/'+path,page)
 put('[Content_Types].xml',t);put('xl/workbook.xml',w);put('xl/_rels/workbook.xml.rels',rels)
out=d/'example.xlsx.b64';out.write_text(base64.b64encode(buf.getvalue()).decode())
with zipfile.ZipFile(io.BytesIO(base64.b64decode(out.read_text()))) as z:
 assert z.testzip()==None
 for f in z.namelist():E.fromstring(z.read(f))
 for i,rows in enumerate(sheets.values(),1):
  tree=E.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
  actual=[[int(c[0].text) if c.get('t')=='n' else c[0][0].text for c in row] for row in tree.findall('.//{*}row')]
  assert actual==[list(r) for r in rows]
print(json.dumps(dict(close_cents=close,matched=m,held=e,verified_sheet_cells=list(sheets),limits='Static fictional snapshot. No Excel rendering, SAP connection, period completeness or professional accounting review tested.'),indent=2))
