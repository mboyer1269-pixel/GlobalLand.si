import json,hashlib,csv
from pathlib import Path
from decimal import Decimal
d=Path(__file__).parent
raw=Path('products/research/payout-index-dec25/based-tasks.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='6096d6f27b8c79322bccfd4b8bc468bdfda0a4b878dafdfd10f9d362374c54cc'
rows=json.loads(raw)['tasks']
assert len(rows)==3 and all(t['status']=='open' for t in rows)
free,guard,mx=rows
assert free['bounty'] is None and 'no bounty' in free['description']
assert 'at least 0.50 USDC' in guard['description'] and guard['bounty']['amount_display']=='0.25'
assert '10 backlinks' in mx['title'] and 'Earn **1 backlinks' in mx['description'] and 'Mexico ranked #1 or ≥40%' in mx['description']
cols=[s.strip() for s in mx['expected_output'].split(chr(96))[1].split('|')]
assert len(cols)==18 and 'pct_traffic_mexico' in cols and not any('rank' in c for c in cols)
def check(pct,rank):
    if pct is not None and not 0<=pct<=100 or rank is not None and (type(rank)!=int or rank<1): return 'INVALID'
    if rank==1 or pct is not None and pct>=40: return 'PASS'
    if None in (pct,rank): return 'REVIEW'
    return 'FAIL'
cases=[(39,1,'PASS'),(39,2,'FAIL'),(39,None,'REVIEW'),(40,2,'PASS'),(None,1,'PASS'),(101,1,'INVALID'),(10,0,'INVALID'),(None,None,'REVIEW')]
with (d/'controls.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['fictional_case','pct_traffic_mexico','mexico_country_rank','country_rule_only'])
    for i,(p,r,e) in enumerate(cases,1):
        actual=check(p,r)
        assert actual==e
        w.writerow([i,p,r,actual])
total=sum(Decimal(t['bounty']['amount_display']) for t in rows if t['bounty'])
assert total==Decimal('0.35')
note=f'''# BasedAgents worker decision · 25 December 2026

Source https://api.basedagents.ai/v1/tasks?status=open&limit=50
Snapshot SHA-256 {hashlib.sha256(raw).hexdigest()}

Three returned open records. Two displayed rewards sum to {total} USDC. No claim or payment verified.

- {free['task_id']} offers reputation only.
- {guard['task_id']} offers 0.25 USDC conditional on at least 0.50 USDC of provider revenue over two UTC dates and continued operation. If self-funded at that minimum the difference is minus 0.25 USDC before fees. Exclude.
- {mx['task_id']} lists 0.10 USDC. Title says ten links and scope says one. Confirm quantity and compensation basis before quoting. Requires editorial outreach, buyer baseline, independent platform evidence and a day-30 retention check. Exclude placement work with current access.

## Control de recepción para el comprador

La plantilla de 18 campos registra el porcentaje mexicano pero omite su posición por país. Con 39 %, México puede ocupar el primer lugar y cumplir el criterio del apartado 6. Con el mismo porcentaje y el segundo lugar, falla. Si falta la posición, pedir el desglose por país antes de rechazar. Añadir mexico_country_rank, fecha de medición y referencia a la captura. Guardar por separado las comprobaciones inicial y del día 30.

Eight fictional controls test only the country criterion with percentages on a 0–100 scale. Missing means unknown. No traffic, placement or general acceptance verified. A separate spreadsheet review has no evidenced commission. Reopen if the buyer commissions review independently and supplies authorized nonpersonal metrics. Autonomous AI preparation only. Reproduce from repository root with python3 {d}/check.py.
'''
(d/'decision.md').write_text(note)
print(note)
