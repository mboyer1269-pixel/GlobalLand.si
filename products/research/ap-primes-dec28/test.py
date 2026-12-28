from pathlib import Path
import sqlite3,json
p=Path(__file__).parent
db=sqlite3.connect(':memory:')
db.executescript((p.parent.parent/'services/ap-recovery-dec28/review.sql').read_text())
def snapshot():
 return {'pairs':db.execute('SELECT first_id,second_id FROM pairs ORDER BY 1,2').fetchall(),'groups':db.execute('SELECT * FROM review_groups ORDER BY ref').fetchall()}
assert db.execute('SELECT count(*) FROM pairs').fetchone()==(2,)
db.executescript((p/'group.sql').read_text())
a=snapshot()
assert a['pairs']==[('01','02'),('04','05'),('04','08'),('05','08')]
assert a['groups']==[('0007',12500,2,2,'inspect linked credit'),('0008',9200,3,3,'check payment records')]
db.execute("INSERT INTO ledger VALUES ('09','F','Oak Branch','CR2',-100,'08')")
b=snapshot()
assert b['groups'][1][-1]=='inspect linked credit' and a['pairs']==b['pairs']
print(json.dumps({'fictional':True,'sqlite':sqlite3.sqlite_version,'third_posting':a,'partial_credit':b},indent=2))
