"""Run python3 report.py in an empty directory. Fictional data only. Autonomous AI sample."""
import csv, sqlite3, json, hashlib
from pathlib import Path
db=sqlite3.connect(':memory:')
db.execute('CREATE TABLE lines(depot TEXT, subgroup TEXT, qty INTEGER, status TEXT, job TEXT, contract TEXT)')
rows=[('East','Lift',2,'booked','Job A','0007'),('East','Lift',3,'booked','Job A','0007'),('West','Lift',4,'booked','Job A','0007'),('East','Lift',1,'pending','Job A','0007'),('East','Lift',2,'damaged','Job B','0012'),('West','Pump',6,'complete','Job C','0013'),('East','Lift',8,'booked','Job A','7'),('East','Lift',9,'booked','Job D','0007')]
db.executemany('INSERT INTO lines VALUES(?,?,?,?,?,?)',rows)
q=db.execute('''SELECT depot AS "Depot Location", subgroup AS "Product Subgroup", SUM(qty) AS "Subgroup Qty", status AS "Status", job AS "Client/Job name", contract AS "Contract/Quote number" FROM lines GROUP BY depot,subgroup,status,job,contract ORDER BY depot,subgroup,status,job,contract''')
p=Path('example.csv')
with p.open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow([c[0] for c in q.description])
 w.writerows(q)
with p.open(newline='',encoding='utf8') as f:
 header,*out=csv.reader(f)
def key(r):return tuple(r[:2]+r[3:])
expected={}
for row in rows:expected[key(row)]=expected.get(key(row),0)+row[2]
def valid(data):
 return len(data)==len(expected) and {key(r):int(r[2]) for r in data}==expected
bad=[r.copy() for r in out]
bad[0][2],bad[1][2]=bad[1][2],bad[0][2]
tests={'six_headers':header==['Depot Location','Product Subgroup','Subgroup Qty','Status','Client/Job name','Contract/Quote number'],'exact_groups':valid(out),'sum':sum(int(r[2]) for r in out)==sum(r[2] for r in rows)==35,'contract_text':{r[5] for r in out}>={'0007','7'},'depot_split':['West','Lift','4','booked','Job A','0007'] in out and ['East','Lift','5','booked','Job A','0007'] in out,'statuses':{r[3] for r in out}=={'booked','pending','complete','damaged'},'reject_same_total_swap':not valid(bad)}
assert all(tests.values()),tests
Path('checks.json').write_text(json.dumps(dict(sqlite=sqlite3.sqlite_version,input_lines=len(rows),export_rows=len(out),units=35,tests=tests,csv_sha256=hashlib.sha256(p.read_bytes()).hexdigest()),indent=2)+'\n')