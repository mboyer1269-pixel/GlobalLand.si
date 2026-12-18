import sqlite3
db=sqlite3.connect(':memory:')
db.executescript("""
CREATE TABLE sales(month TEXT, brand TEXT, revenue_cents INTEGER, units INTEGER, cost_cents INTEGER);
CREATE TABLE targets(month TEXT, brand TEXT, target_cents INTEGER);
INSERT INTO sales VALUES ('2026-10','Oat',6000,6,3900),('2026-10','Oat',5000,5,3600),('2026-11','Oat',18000,15,12000);
INSERT INTO targets VALUES ('2026-10','Oat',10000),('2026-11','Oat',20000);
CREATE VIEW checks AS
WITH actual AS (SELECT month,brand,sum(revenue_cents) r,sum(units) u,sum(revenue_cents-cost_cents) p FROM sales GROUP BY month,brand),
plan AS (SELECT month,brand,count(*) n,min(target_cents) t FROM targets GROUP BY month,brand),
keys AS (SELECT month,brand FROM actual UNION SELECT month,brand FROM plan)
SELECT month,brand,r,u,p,CASE WHEN n=1 AND t>0 THEN t END target,
CASE WHEN r IS NULL THEN 'missing sales' WHEN n IS NULL THEN 'missing target' WHEN n<>1 THEN 'duplicate target' WHEN t IS NULL OR t<=0 THEN 'invalid target' ELSE 'ok' END status
FROM keys LEFT JOIN actual USING(month,brand) LEFT JOIN plan USING(month,brand);
""")
def query(sql):return db.execute(sql).fetchall()
bad=query('SELECT sum(revenue_cents),sum(target_cents) FROM sales JOIN targets USING(month,brand)')[0]
assert bad==(29000,40000)
print('Raw join',bad)
rows=query('SELECT * FROM checks ORDER BY month,brand')
print(rows)
def total():
 return query("SELECT sum(r),sum(u),sum(p),sum(target),round(100.0*sum(r)/sum(target),2) FROM checks HAVING count(*)>0 AND min(status='ok')=1")
assert total()==[(29000,26,9500,30000,96.67)]
print('Approved fixture total',total())
for sql,reason in [("INSERT INTO targets VALUES('2026-10','Oat',10000)",'duplicate target'),("DELETE FROM targets WHERE month='2026-11'",'missing target'),("UPDATE targets SET target_cents=0",'invalid target'),("DELETE FROM sales WHERE month='2026-10'",'missing sales')]:
 db.execute('SAVEPOINT trial')
 db.execute(sql)
 assert (reason,) in query('SELECT status FROM checks') and not total()
 print('Held',reason)
 db.execute('ROLLBACK TO trial')
 db.execute('RELEASE trial')
