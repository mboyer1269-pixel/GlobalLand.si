from pathlib import Path
from datetime import datetime
import csv
def day(n): return datetime.strptime(n,'%Y%m%d').date()
def table(name):
    with Path(__file__).with_name(name+'.tsv').open() as f:
        return list(csv.reader(f,delimiter='\t'))[1:]
rules=table('Rules')
for i,(cat,status,date,value,want) in enumerate(table('Cases'),2):
    hits=[label for c,s,start,end,floor,label in rules if cat.casefold()==c.casefold() and status.casefold()==s.casefold() and day(start)<=day(date)<=day(end) and int(value)>=int(floor)]
    got='NO MATCH' if not hits else hits[0] if len(hits)==1 else 'REVIEW'
    print(i,got,len(hits))
    assert got==want
