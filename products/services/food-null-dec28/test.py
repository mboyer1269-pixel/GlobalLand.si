import sqlite3,json
from pathlib import Path
db=sqlite3.connect(':memory:')
db.executescript("""CREATE TABLE facts(code TEXT, basis TEXT, sugar_mg INTEGER, source TEXT, PRIMARY KEY(code,basis));
INSERT INTO facts VALUES ('0007','100g',NULL,'fiction-A'),('0008','100g',0,'fiction-B'),('0009','100ml',120,'fiction-C');
CREATE TABLE outbound(code TEXT,basis TEXT,sugar_mg INTEGER,source TEXT);
INSERT INTO outbound SELECT * FROM facts;
CREATE VIEW exceptions AS
WITH keys AS (SELECT code,basis FROM facts UNION SELECT code,basis FROM outbound)
SELECT k.code,k.basis, f.sugar_mg AS expected,o.sugar_mg AS received,
CASE WHEN f.code IS NULL THEN 'unexpected key' WHEN o.code IS NULL THEN 'missing key'
WHEN (SELECT COUNT(*) FROM outbound x WHERE x.code=k.code AND x.basis=k.basis)>1 THEN 'duplicate'
WHEN f.source IS NOT o.source THEN 'source changed'
WHEN f.sugar_mg IS NOT o.sugar_mg THEN 'value or missingness changed' END AS issue
FROM keys k LEFT JOIN facts f USING(code,basis) LEFT JOIN outbound o USING(code,basis);
""")
def check():
 return db.execute('SELECT DISTINCT * FROM exceptions WHERE issue IS NOT NULL ORDER BY 1,2,3,4,5').fetchall()
assert check()==[]
rows=json.loads(json.dumps(db.execute('SELECT * FROM outbound ORDER BY code').fetchall()))
assert rows[0][0]=='0007' and rows[0][2] is None and rows[1][2]==0
tests={}
for name,sql,n in [('fill','UPDATE outbound SET sugar_mg=coalesce(sugar_mg,0)',1),('erase','UPDATE outbound SET sugar_mg=NULL WHERE sugar_mg=0',1),('basis',"UPDATE outbound SET basis='100g' WHERE code='0009'",2),('identifier',"UPDATE outbound SET code='7' WHERE code='0007'",2),('duplicate',"INSERT INTO outbound SELECT * FROM facts WHERE code='0008'",1),('source',"UPDATE outbound SET source=NULL WHERE code='0009'",1)]:
 db.execute('SAVEPOINT trial')
 db.execute(sql)
 tests[name]=check()
 assert len(tests[name])==n
 db.execute('ROLLBACK TO trial')
 db.execute('RELEASE trial')
 assert not check()
Path(__file__).with_name('observed.json').write_text(json.dumps(dict(fictional=True,columns=['code','basis','sugar_mg','source'],clean=rows,exception_columns=['code','basis','expected','received','issue'],tests=tests),indent=2))
print(tests)
