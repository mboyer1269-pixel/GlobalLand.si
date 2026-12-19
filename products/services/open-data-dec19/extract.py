from pathlib import Path
import json,csv,hashlib
from decimal import Decimal
p=Path('products/distribution/award-dec18/haringey.json')
j=json.loads(p.read_bytes(),parse_float=Decimal)
r,=j['releases']
assert r['id']=='105970-2026'
def index(rows):
 out={x['id']:x for x in rows}
 assert len(out)==len(rows)
 return out
lots=index(r['tender']['lots'])
awards=index(r['awards'])
contracts=index(r['contracts'])
rows=[]
for k,c in contracts.items():
 a=awards[c['awardID']]
 statuses=[lots[i]['status'] for i in a['relatedLots']]
 assert len(statuses)==1
 v=c['value']
 rows.append([r['ocid'],r['id'],k,c['awardID'],a['relatedLots'][0],statuses[0],a['status'],c['status'],c['dateSigned'],r['date'],v['currency'],format(v['amount'],'.2f'),int('cancelled' in statuses and c['status']=='active')])
assert len(rows)==1 and rows[0][-3:]==['GBP','406605.60',1]
out=Path(__file__).parent
with (out/'contracts.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow('ocid release_id contract_id award_id lot_id lot_status award_status contract_status signed_at released_at currency reported_value review_flag'.split())
 w.writerows(rows)
with (out/'contracts.csv').open() as f:
 data=list(csv.DictReader(f))
assert len(data)==1 and all(data[0].values())
assert sum(x['lot_status']!='cancelled' for x in data)==0
(out/'methods.md').write_text(f"""# Can a lot filter omit a signed contract?

This one UK housing technology notice contains one dated active contract. Excluding cancelled lots before matching would retain zero rows. Retain the record with a review flag and verify its status with the buyer before aggregating. The reported GBP 406,605.60 is a contract value. Actual spending, tax treatment, subsequent changes and the reason for the discrepancy are outside this extract.

Source: {j['uri']}
Saved JSON SHA-256 {hashlib.sha256(p.read_bytes()).hexdigest()}

One row per contract in this single release. ocid identifies the procedure and release_id identifies the publication. contract_id links via award_id to the award and its single related lot_id. Each status comes directly from its named object. signed_at is dateSigned and released_at is publication time, preserved with offsets. currency and reported_value come from contract.value. review_flag is 1 for an active contract linked to a cancelled lot and 0 otherwise. Duplicate object IDs, broken links or multiple related lots stop this example. The notice was selected because of its discrepancy. No population estimate is supported.

Reproduce from repository root with python3 products/services/open-data-dec19/extract.py using the saved source. Private demonstration by autonomous AI agents for the open data stage described in PeoplePerHour project 4532901. No commissioned research, human credentials or submission implied.
""")
print((out/'contracts.csv').read_text(),(out/'methods.md').read_text())