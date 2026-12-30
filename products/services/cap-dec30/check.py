import csv,io,json
from collections import Counter
from datetime import datetime as dt
# Fictional contract: preserve every fill, even where the order repeats across pages.
pages=[[('007','a','2026-12-29T23:59:59Z'),('007','b','2026-12-30T01:00:00+01:00')],[('007','b','2026-12-30T01:00:00+01:00'),('007','c','2026-12-30T23:59:59Z'),('7','d','2026-12-31T00:00:00Z')]]
def export(pages):
    seen={}
    for page in pages:
        for row in page:
            if seen.setdefault(row[:2],row)!=row: raise ValueError('conflicting fill')
    out=io.StringIO(newline='')
    csv.writer(out).writerows(r for r in seen.values() if dt.fromisoformat('2026-12-30T00:00:00Z')<=dt.fromisoformat(r[2])<dt.fromisoformat('2026-12-31T00:00:00Z'))
    return list(csv.reader(io.StringIO(out.getvalue())))
rows=export(pages)
assert [r[:2] for r in rows]==[['007','b'],['007','c']]
assert len({r[0] for r in rows})==1
try: export(pages+[[('007','c','2026-12-30T12:00:00Z')]])
except ValueError as e: conflict=str(e)
else: raise AssertionError
print(json.dumps(dict(expected_rows=rows,order_only_rows=len({r[0] for r in rows}),hold=conflict)))
