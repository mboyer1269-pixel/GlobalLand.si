CREATE TABLE a(ref TEXT NOT NULL,cents INTEGER NOT NULL); CREATE TABLE b(ref TEXT NOT NULL,cents INTEGER NOT NULL); INSERT INTO a VALUES ('006',100),('006',100),('006',200),('006',300),('006',300); INSERT INTO b VALUES ('006',100),('006',200),('006',200),('006',200),('006',300);
-- Replace model names and choose the columns whose repetitions must be preserved.
with stacked as (
  select ref, cents, 1 as old_n, 0 as new_n from a
  union all
  select ref, cents, 0 as old_n, 1 as new_n from b
)
select ref, cents, sum(old_n) as before_count, sum(new_n) as after_count
from stacked
group by ref, cents
having sum(old_n) <> sum(new_n)
 order by ref,cents;
