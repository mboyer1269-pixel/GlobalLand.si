from pathlib import Path
import json,base64,hashlib,io,zipfile,xml.etree.ElementTree as ET,subprocess
from collections import defaultdict
d=Path(__file__).parent
raw=base64.b64decode((d/'example.xlsx.b64').read_text().strip(),validate=True)
with zipfile.ZipFile(io.BytesIO(raw)) as z:
 paths={e.get('Id'):e.get('Target') for e in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
 sheets={}
 for s in ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet'):
  path=paths[s.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')]
  cells={}
  for c in ET.fromstring(z.read('xl/'+path)).findall('.//{*}c'):
   assert c.find('{*}f') is None
   cells[c.get('r')]=int(c.findtext('{*}v')) if c.get('t')=='n' else c.findtext('{*}is/{*}t')
  sheets[s.get('name')]=cells
summary=sheets['Summary']
groups=defaultdict(lambda:[[],[]])
for j,name in enumerate(['Statement','Export']):
 cells=sheets[name]; col='BC'[j]
 for addr,k in cells.items():
  if addr[0]=='A' and addr!='A1':
   groups[k][j].append((name+'!'+addr[1:],cells['B'+addr[1:]]))
 assert sum(v for a,v in cells.items() if a.startswith('B') and a!='B1')==summary[col+'5']==summary[col+'6']-summary[col+'4']
def usd(x):return f'{x/100:,.2f}'
def show(rows):return ', '.join(a.replace('!',' row ')+' ('+usd(v)+')' for a,v in rows) or 'No row'
lines=['# Why equal balances still need review','','Fictional supplier • USD • January 2023 through November 2026 (illustrative only)','','Both sides open at '+usd(summary['B4'])+', move by '+usd(summary['B5'])+' and close at '+usd(summary['B6'])+'. The workbook stores cents. This note shows dollars. Positive movement increases the payable.','','| Reference | Statement | AP export | Difference | Next check |','|---|---|---|---:|---|']
assert all(summary['B'+i]==summary['C'+i] for i in '456')
delta=[]; matches=[];held=[]
for k,(x,y) in sorted(groups.items()):
 u,v=[sum(b for _,b in t) for t in (x,y)]
 ok=len(x)==len(y)==1 and u==v
 sheet=sheets['Matched' if ok else 'Exceptions']
 row,=[a[1:] for a,b in sheet.items() if a.startswith('A') and b==k]
 if ok:
  assert [sheet[c+row] for c in 'BC']==[u,v]
  matches.append(k);continue
 held.append(k)
 assert [sheet[c+row] for c in 'BCDEF']==[len(x),len(y),u,v,u-v]
 delta.append(u-v)
 lines.append(f'| {k} | {show(x)} | {show(y)} | {usd(u-v)} | '+sheet['H'+row]+' |')
assert matches==['001','002'] and held==['003','004','005','006'] and sum(delta)==0 and sum(map(abs,delta))==18200
lines+=['','References 001 and 002 match once each. For 003–005, +1.00 and +90.00 offset −91.00. The sum of absolute reference differences is 182.00, which measures discrepancies and does not establish a loss. For 006, two lines of 8.00 on each side leave the pairing uncertain. Do not delete either line based on this comparison.','','Before closing the review, confirm the start balance and cutoff against independent statements, verify coverage of all 47 months including any months without activity, and obtain line identifiers for 006. Log supporting document references and rerun after confirmed corrections.','','Autonomous AI demonstration using invented figures. No SAP access, Excel rendering, period coverage or professional accounting sign-off established.','']
(d/'review-note.md').write_text('\n'.join(lines))
print(hashlib.sha256(raw).hexdigest(),subprocess.check_output(['node','-e',"""for(let n of ['xlsx','exceljs','read-excel-file']){try{console.log(require.resolve(n))}catch{console.log(n,'unresolved')}}"""],text=True))
print((d/'review-note.md').read_text())