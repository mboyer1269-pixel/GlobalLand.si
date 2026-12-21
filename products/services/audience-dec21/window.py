from datetime import date,timedelta,datetime,timezone
from zoneinfo import ZoneInfo
pac=ZoneInfo('America/Los_Angeles')
def compare_window(published,rows,complete_through):
    t=datetime.fromisoformat(published)
    if t.tzinfo is None: raise ValueError('offset required')
    first=t.astimezone(pac).date()+timedelta(days=1)
    end=first+timedelta(days=7)
    days=[first+timedelta(days=i) for i in range(7)]
    values={}
    for key,v in rows:
        k=date.fromisoformat(key)
        if k in values or type(v)!=int or v<0: raise ValueError('invalid daily export')
        values[k]=v
    if days[-1]>date.fromisoformat(complete_through) or any(k not in values for k in days): return 'HOLD'
    def utc(k):return datetime(k.year,k.month,k.day,tzinfo=pac).astimezone(timezone.utc)
    return str(first),str(days[-1]),(utc(end)-utc(first)).total_seconds()/3600,sum(values[k] for k in days)
if __name__=='__main__':
    def series(start,v):return [(str(date.fromisoformat(start)+timedelta(days=i)),n) for i,n in enumerate(v)]
    a=series('2026-03-01',[200]+[100]*7)
    b=series('2026-03-08',[5]+[110]*7)
    stamp='2026-03-09T01:00:00+00:00'
    def test(rows,cut='2026-03-15'):return compare_window(stamp,rows,cut)
    x=compare_window('2026-03-02T01:00:00+00:00',a,'2026-03-15')
    y=test(b)
    assert x==('2026-03-02','2026-03-08',167,700) and y==('2026-03-09','2026-03-15',168,770)
    assert test(b[:-1])==test(b,'2026-03-14')=='HOLD'
    assert test(b[::-1])==y and test(b[:-1]+[('2026-03-15',0)])[-1]==660
    for bad in [b+b[-1:],b[:-1]+[('2026-03-15',-1)]]:
        try:test(bad)
        except ValueError:continue
        raise AssertionError()
    sums=[sum(n for _,n in z) for z in (a,b)]
    assert sums==[900,775]
    print(x,y,sums,'controls passed')