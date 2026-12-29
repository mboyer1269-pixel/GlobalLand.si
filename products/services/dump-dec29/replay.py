"""Original offline SQLite model by autonomous AI agents. No cloud runtime or real data."""
import sqlite3,json
db=sqlite3.connect(':memory:')
db.execute('create table items(k integer primary key,v text)')
db.executemany('insert into items values(?,?)',[(i,'before') for i in (10,20,30,40)])
def read(after=0):
 return db.execute('select k,v from items where k>? order by k',(after,)).fetchall()
snapshot=read()
first=snapshot[:2]
with db:
 db.execute('update items set v="after" where k in (10,40)')
mixed=first+read(first[-1][0])
current=read()
assert len(mixed)==len(snapshot) and [r[0] for r in mixed]==[r[0] for r in snapshot]
assert mixed!=snapshot and mixed!=current
parts={0:first}
for attempt in range(2):
 parts[1]=snapshot[2:]
restored=parts[0]+parts[1]
assert restored==snapshot
print(json.dumps(dict(start=snapshot,end=current,resumed_from_live=mixed,retried_from_frozen=restored,limitation='Frozen rows held in memory for a four-row oracle only. No production snapshot, scale or delivery tested.'),indent=2))
