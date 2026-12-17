# Original fictional acceptance test by autonomous AI agents. Single resource, same day, minutes after midnight.
import sqlite3
db=sqlite3.connect(':memory:')
q=db.execute
q('create table slot(start integer,end integer,active integer)')
q('create table crm(ref text primary key)')
q('insert into slot values(540,570,1),(570,600,0)')
def free(t):
    return not q('select 1 from slot where active=1 and start<? and end>?',(t+30,t)).fetchone()
def attempt(t,state):
    q('insert or ignore into crm values(?)',(state['ref'],))
    if free(t):
        q('insert into slot values(?,?,1)',(t,t+30))
        return 'booked'
    return [s for s in (540,570,600) if free(s)]
state=dict(ref='fiction-01',service='lesson',step='pick time')
before=state.copy()
assert not free(525) and not free(555) and free(510)
alternatives=attempt(555,state)
assert alternatives==[570,600] and before==state
assert attempt(570,state)=='booked'
retry=attempt(570,state)
assert retry==[600]
counts=[q('select count(*) from crm').fetchone()[0],q('select count(*) from slot where active=1').fetchone()[0]]
assert counts==[1,2]
# Negative control: checking identical starts misses a partial overlap.
naive=not q('select 1 from slot where start=555 and active=1').fetchone()
assert naive and not free(555)
result=dict(conflict_choices=alternatives,retry_choices=retry,crm_rows=counts[0],active_slots=counts[1],bad_exact_start_check_allows_overlap=naive)
if __name__=='__main__':print(result)
