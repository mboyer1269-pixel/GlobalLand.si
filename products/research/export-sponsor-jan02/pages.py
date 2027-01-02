import sqlite3, json, csv, io
from collections import Counter
db=sqlite3.connect(':memory:')
db.execute('create table inventory(sku text primary key, modified integer)')
db.executemany('insert into inventory values(?,?)', [('001',8),('002',8),('003',8),('004',8)])
def page(order, offset):
    return [r[0] for r in db.execute('select sku from inventory order by '+order+' limit 2 offset ?', (offset,))]
expected=Counter(['001','002','003','004'])
def check(ids):
    f=io.StringIO()
    csv.writer(f).writerows([[x] for x in ids])
    observed=Counter(row[0] for row in csv.reader(io.StringIO(f.getvalue())))
    return dict(ids=ids,count_ok=len(ids)==4,missing=list((expected-observed).elements()),extra=list((observed-expected).elements()))
asc='modified desc, sku asc'
desc='modified desc, sku desc'
cases={'changed_tie_order':check(page(asc,0)+page(desc,2)), 'stable_snapshot':check(page(asc,0)+page(asc,2))}
first=page(asc,0)
db.execute('update inventory set modified=9 where sku=?',('004',))
cases['between_page_edit']=check(first+page(asc,2))
assert all(x['count_ok'] for x in cases.values())
assert [(x['missing'],x['extra']) for x in cases.values()]==[(['003','004'],['001','002']),([],[]),(['004'],['002'])]
print(json.dumps(dict(sqlite=sqlite3.sqlite_version,fictional=True,cases=cases),indent=2))
