-- Replace model names and choose the columns whose repetitions must be preserved.
with stacked as (
  select ref, cents, 1 as old_n, 0 as new_n from {{ ref('before_export') }}
  union all
  select ref, cents, 0 as old_n, 1 as new_n from {{ ref('after_export') }}
)
select ref, cents, sum(old_n) as before_count, sum(new_n) as after_count
from stacked
group by ref, cents
having sum(old_n) <> sum(new_n)
