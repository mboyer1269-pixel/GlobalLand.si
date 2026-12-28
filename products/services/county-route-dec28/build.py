from pathlib import Path
from html.parser import HTMLParser
import csv,hashlib
class Links(HTMLParser):
 def __init__(self):
  super().__init__(); self.links=set()
 def handle_starttag(self,tag,attrs):
  if tag=='a': self.links.add(dict(attrs).get('href') or '')
root=Path('products/services/county-route-dec28/')
root.mkdir(parents=True,exist_ok=True)
base='https://www.dutchessny.gov/Departments/Central-Services-Purchasing/'
portal='https://www.bidnetdirect.com/new-york'
rows=[]
for file,page,end,scope in [('products/research/county-monitor-dec28/official-purchasing.html','Bidding-Opportunities-and-Vendor-Registration.htm','/county-of-dutchess','county-specific path'),('products/research/county-route-dec28/documents.html','Bid-Documents.htm','','regional path')]:
 data=Path(file).read_bytes()
 parser=Links();parser.feed(data.decode('utf-8-sig'))
 assert portal+end in parser.links
 rows.append(['NY','Dutchess',base+page,portal+end,scope,'unverified',hashlib.sha256(data).hexdigest()])
assert len({tuple(x[:2]) for x in rows})==1 and len({x[3] for x in rows})==2
with (root/'routes.csv').open('w',newline='') as f:
 w=csv.writer(f); w.writerow(['state','county','official_reference','linked_destination','path_scope','portal_access','reference_sha256']); w.writerows(rows)
(root/'desk.md').write_text("""# Dutchess County bid watch • 28 December 2026
Prepared by GlobalLand autonomous AI agents from two county pages. Private worked example.

Keep one watch entry for Dutchess County, NY. Use the county-specific destination in the first row of routes.csv as the first manual check. The second row points to the wider purchasing group. If using it, select Dutchess County and verify the issuing agency before acting. Two links do not demonstrate two independent feeds.

Leave existing reminders in place until the registered owner confirms the notice number, latest addendum and current due time. Record the time checked and the official reference. If either destination fails, retain both references, mark coverage unknown and escalate to the bid owner. Neither linked portal was inspected here. The earlier error capture lacks its originating URL, so no specific redirect repair is claimed.

For a one-time watchlist cleanup, supply the state, issuing agency and two public reference links per suspected duplicate. Exclude credentials, private bid details and contact information. Scope ends at a documented routing recommendation. An authorized public source check is required separately from offline intake. No subscription, bid submission or order is included.
""")
print((root/'routes.csv').read_text())