import csv,sys
from collections import Counter
from decimal import Decimal as D
def compare(rows):
    counts=Counter(r['ref'] for r in rows)
    for r in rows:
        key=r['ref']
        state=r['status']
        if not key.strip() or counts[key]!=1:
            yield key,'','', 'hold identifier'
            continue
        if state not in ('completed','cancelled','nonrefundable_no_show') or r['attributed']!='yes':
            yield key,'','','check status or attribution'
            continue
        base,posted=map(D,(r['eligible_usd'],r['posted_usd']))
        if any(not x.is_finite() or x<0 or x.as_tuple().exponent < -2 for x in (base,posted)):
            raise ValueError('Check currency fields')
        expected=D('0.00') if state=='cancelled' else base*D('0.08')
        if expected!=expected.quantize(D('.01')):
            yield key,'','','check rounding policy'
            continue
        delta=posted-expected
        yield key,f'{expected:.2f}',f'{delta:.2f}','review difference' if delta else 'matches assumption'
if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['ref','modeled_usd','posted_minus_modeled_usd','decision'])
    out.writerows(compare(list(csv.DictReader(sys.stdin))))
