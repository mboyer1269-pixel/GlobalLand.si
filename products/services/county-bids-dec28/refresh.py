from pathlib import Path
from html.parser import HTMLParser
import hashlib,json,csv,sys
class Visible(HTMLParser):
 def __init__(self):
  super().__init__(); self.hidden=0; self.parts=[]
 def handle_starttag(self,t,a):
  if t in ('script','style','template'):self.hidden+=1
 def handle_endtag(self,t):
  if t in ('script','style','template'):self.hidden=max(0,self.hidden-1)
 def handle_data(self,s):
  if not self.hidden:self.parts.append(s)
def classify(status,body):
 if status!=200:return 'access_unresolved'
 v=Visible();v.feed(body);s=' '.join(' '.join(v.parts).split())
 if not all(x in s for x in ('Burlington County, NJ','Bid Postings','Show Me Open Bids')):return 'verify_page'
 if 'There are no open bid postings at this time.' in s:return 'public_empty_message'
 return 'inspect_for_changes'
if __name__=='__main__':
 root=Path('products/research/frantic-dec28')
 raw=(root/'burlington.html').read_bytes()
 digest=hashlib.sha256(raw).hexdigest()
 assert digest=='0b98d3e0ab2794ba2363ae7a880ba22f252faf06ee840fb6c39aec91d49f59c7'
 body=raw.decode();state=classify(200,body)
 assert state=='public_empty_message'
 tests=[(403,body,'access_unresolved'),(404,'','access_unresolved'),(200,'Please log in','verify_page'),(200,body.replace('There are no open bid postings at this time.','Bid 101'),'inspect_for_changes')]
 for code,page,expected in tests:assert classify(code,page)==expected
 out=Path(__file__).parent
 with (out/'sample.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['state','county','url','observed_utc_date','notice_access','observation','next_action','sha256']);w.writerow(['NJ','Burlington','https://www.burlingtoncountynj.gov/Bids.aspx','2026-12-28','public listing view',state,'Check again for changes. Detail access untested.',digest])
 data=json.loads((root/'list.json').read_text());assert data['truncated']==False and len(data['data'])==data['total']
 prior=next(r for r in data['recently_solved'] if r['id']=='6c8dc8b9-ba5d-49b9-ae6b-90b522fb4dc8')
 assert prior['status']=='accepted'
 paid=[r for r in data['data'] if r.get('amount_usd',0)>0]
 report=dict(observed=state,synthetic_expected_and_passed=[t[2] for t in tests],historical=prior['solved_url'],rows=data['total'],positive=[(r['title'],r.get('funding',{}).get('funded')) for r in paid])
 (out/'checks.json').write_text(json.dumps(report,indent=2))
 print(report)
