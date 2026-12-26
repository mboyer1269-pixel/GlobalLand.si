import csv,collections,re
from pathlib import Path
root=Path(__file__).parent
def inspect(rows):
 counts=collections.Counter(r['invoice'] for r in rows if r['invoice'].strip())
 for line,r in enumerate(rows,2):
  flags=['missing '+k for k,v in r.items() if not v.strip()]
  if counts[r['invoice']]>1: flags.append('repeated invoice - hold both')
  fields=[r[k] for k in ('qty','unit_minor','tax_minor','total_minor')]
  if all(re.fullmatch('[0-9]+',x) for x in fields):
   q,u,t,a=map(int,fields)
   if q==0: flags.append('zero quantity')
   if a!=q*u+t: flags.append('reported minus calculated = '+str(a-q*u-t))
  else: flags.append('arithmetic unavailable')
  yield [line,r['invoice'],' | '.join(flags) or 'no exception in scope']
if __name__=='__main__':
 with (root/'example.csv').open() as f: rows=list(csv.DictReader(f))
 results=list(inspect(rows))
 assert [x[2] for x in results]==['no exception in scope','repeated invoice - hold both','repeated invoice - hold both','missing item','reported minus calculated = -10','reported minus calculated = 10','missing tax_minor | arithmetic unavailable']
 with (root/'review.csv').open('w',newline='') as f: csv.writer(f).writerows([['line','invoice','finding'],*results])
