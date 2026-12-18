from datetime import datetime,timezone
import re
def utc(s):
    if not isinstance(s,str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])',s):
        raise ValueError('expected whole seconds and explicit offset')
    d=datetime.fromisoformat(s)
    if d.tzinfo is None: raise ValueError('offset required')
    return d.astimezone(timezone.utc)
def check(event,receipt,now):
    try: e,r,n=map(utc,(event,receipt,now))
    except (ValueError,OverflowError): return 'HOLD offset or format'
    if e>r or r>n: return 'HOLD clock order'
    if (n-r).total_seconds()>30: return 'receipt gap'
    if (n-e).total_seconds()>30: return 'old event'
    return 'within window'
now='2026-01-15T15:01:00+00:00'
fresh='2026-01-15T10:00:59-05:00'
old='2026-01-15T15:00:00+00:00'
for e,r,want in [(fresh,now,'within window'),(old,now,'old event'),(old,old,'receipt gap'),(fresh[:-6],now,'HOLD offset or format'),(fresh,old,'HOLD clock order'),(old.replace('00:00+','00:30+'),now,'within window')]:
    got=check(e,r,now)
    assert got==want
    print(e,r,got)
