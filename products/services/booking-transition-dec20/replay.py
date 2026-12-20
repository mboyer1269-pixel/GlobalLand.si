import sqlite3,json,hashlib
from pathlib import Path
p=Path(__file__).parent
raw=Path('products/research/triage-dec20/tenders.json').read_bytes()
r=next(x for x in json.loads(raw)['releases'] if x['id']=='120420-2026')
assert all(x in r['tender']['description'] for x in ['eBooking Data Warehouse redevelopment','Testing and validation','Knowledge transfer'])
c=sqlite3.connect(':memory:')
c.executescript((p/'handover.sql').read_text())
def snapshot():
 return dict(totals=[c.execute('select count(*), sum(cents) from '+t).fetchone() for t in ('expected','target')],exceptions=c.execute('select * from exceptions order by 2,1').fetchall())
def reload():
 if c.execute('select booking,revision from (select distinct booking,revision,state,cents from events) group by booking,revision having count(*)>1').fetchone(): return 'hold'
 c.execute('delete from target')
 c.execute('insert into target select * from expected')
 return snapshot()
bad=snapshot()
assert bad['totals']==[(2,8000)]*2 and len(bad['exceptions'])==4
good=reload()
assert not good['exceptions'] and good==reload() and good['totals']==bad['totals']
c.execute("insert into events values(8,'002',3,'cancelled',0)")
assert reload()=='hold' and c.execute('select state from target where booking=?',('002',)).fetchone()==('active',)
print(json.dumps(dict(release=r['id'],source_sha256=hashlib.sha256(raw).hexdigest(),sqlite=sqlite3.sqlite_version,fault=bad,corrected=good,repeat_equal=True,conflicting_revision='held before replacement'),indent=2))
