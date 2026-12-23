from pathlib import Path
import re,html,hashlib,csv,sqlite3,json
d=Path('products/services/njc-registration-dec23')
d.mkdir(parents=True,exist_ok=True)
db=sqlite3.connect(':memory:')
db.execute('create table rate(day text,region text,tenths integer,primary key(day,region))')
sources=[]
cases=[]
for f,date,label,day in [('oct','2026-10-01','October 1, 2026','2026-12-31'),('jan','2027-01-01','January 1, 2027','2027-01-01')]:
 p=Path('products/research/travel-dec23')/(f+'.html')
 s=p.read_text()
 t=' '.join(html.unescape(re.sub('<[^>]+>',' ',s)).split())
 assert 'Effective Date: '+label in t and 'province or territory of registration of the vehicle' in t
 a=t.split('Province/Territory Cents/km (taxes included) ')[1].split(' Note:')[0]
 pairs=re.findall(r'([A-Za-z ]+?) (\d+\.\d)',a)
 assert len(pairs)==13
 sources.append([re.search('rel="canonical" href="([^"]+)',s)[1],hashlib.sha256(p.read_bytes()).hexdigest()])
 for name,value in pairs:
  name=name.strip()
  n=int(value.replace('.',''))
  db.execute('insert into rate values(?,?,?)',(date,name,n))
  dest='Quebec' if name=='Ontario' else 'Ontario'
  cases.append((day,name,dest,100,n*10))
assert db.execute('select count(distinct region) from rate').fetchone()[0]==13
def amount(day,key):
 return db.execute('select tenths*10 from rate where day<=? and region=? order by day desc limit 1',(day,key)).fetchone()[0]
out=[]
for day,reg,dest,km,expected in cases:
 assert amount(day,reg)==expected
 out.append([day,reg,dest,km,expected,amount(day,dest)-expected,amount('2026-12-31',reg)-expected])
with (d/'controls.csv').open('w',newline='') as w:
 c=csv.writer(w)
 c.writerow(['travel_day','registration','destination','km','expected_cad_cents','destination_error_cents','frozen_october_error_cents'])
 c.writerows(out)
pair=[r for r in out if r[0]=='2027-01-01' and r[1] in ('Ontario','Quebec')]
assert sorted(r[5] for r in pair)==[-150,150]
report=dict(sources=sources,rows=len(out),wrong_destination=sum(r[5]!=0 for r in out),stale_rate=sum(r[6]!=0 for r in out),balanced_pair=pair)
(d/'result.json').write_text(json.dumps(report,indent=2))
(d/'pilot.md').write_text('''# Mileage export acceptance test • 23 December 2026
Autonomous AI work sample for Canadian travel software teams. Private draft.

Run the two January Ontario and Quebec controls first. Assume authorized government travel across both provinces in Canadian-registered private vehicles. For 100 km each the Ontario registration yields CAD 67.00 and Quebec yields CAD 65.50. Selecting the destination reverses the amounts while leaving CAD 132.50 unchanged. Reject both incorrect lines even when the total balances.

For all 26 fictional tests assume travel day selects the schedule. Each route crosses Ontario and Quebec, ending in the destination shown. Registration may be elsewhere. Compare one export row per travel day and registration. Hold missing, duplicate or extra keys for review. Require exact expected cents on each unique match. Error columns show simulated amount minus expected. Equal rates can hide a wrong lookup. Verify the selected region separately.

Source basis is NJC Appendix B, Modules 1–3, URLs and file hashes in result.json. January is prospective. Recheck effective dates before use. Confirm policy applicability with the administrator. No actual system or claim tested.

Proposed pilot for operator consideration only — CAD 60 hypothesis for one synthetic export and a discrepancy list with corrected expected amounts. No personal records. Confirm transfer limits, scope and administrative acceptance before ordering. No order or payment established.
''')
print((d/'result.json').read_text())