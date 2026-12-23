from pathlib import Path
import json, hashlib, sqlite3
root=Path(__file__).parent
def read(n): return json.loads((root/n).read_text())
rows=read('corrections.json')
feed=read('feed.json')
assert feed['feed_url']=='https://gofrantic.com/feed.json' and feed['items']==[]
db=sqlite3.connect(':memory:')
db.execute('create table listing(url text primary key, mirror text, cents integer, state text)')
db.execute('create table snapshot(url text primary key)')
from decimal import Decimal
db.executemany('insert into listing values(?,?,?,?)',[(r['venue'],r['mirror_state'],int(Decimal(r['posted'])*100),'previous') for r in rows])
sql=(root/'refresh.sql').read_text()
def refresh(data):
 with db:
  if not isinstance(data,list): return
  db.execute('delete from snapshot')
  for url in data:
   if not isinstance(url,str) or not url.strip(): raise ValueError()
   db.execute('insert into snapshot values(?)',(url,))
  db.execute(sql)
def states(): return dict(db.execute('select url,state from listing order by url'))
prior=states()
refresh(None)
assert states()==prior
refresh(feed['items'])
observed=states()
assert len(observed)==3 and set(observed.values())=={'unlisted'}
key=next(r['venue'] for r in rows if r['posted']=='1.5')
refresh([key])
assert states()[key]=='verify terms' and list(states().values()).count('unlisted')==2
for bad in [[key,key],['']]:
 try: refresh(bad)
 except (sqlite3.IntegrityError,ValueError): pass
 else: raise AssertionError()
 assert states()[key]=='verify terms' and db.execute('select * from snapshot').fetchall()==[(key,)]
refresh([r['venue'] for r in rows])
assert list(states().values()).count('noncash')==2
print(json.dumps(dict(sqlite=sqlite3.sqlite_version,source=feed['feed_url'],sha256=hashlib.sha256((root/'feed.json').read_bytes()).hexdigest(),observed=observed,synthetic_checks=['unavailable preserves prior','single match requires verification','duplicates roll back','blank rolls back','zero price excluded']),indent=2))
