import csv,io,json
from pathlib import Path
root=Path(__file__).parent
def review(rows):
    result=[]
    for term in ('logo design','inspiration','designer'):
        hits=[(n,q,label) for n,(q,label) in enumerate(rows,2) if (' '+term+' ') in (' '+' '.join(q.lower().split())+' ')]
        result.append(dict(term=term,records=[n for n,q,label in hits],**{k:sum(label==k for n,q,label in hits) for k in ('protect','exclude','uncertain')}))
    return result
rows=list(csv.reader((root/'queries.csv').read_text().splitlines()))[1:]
a=review(rows)
assert a[0]['records']==[2,3,4] and a[0]['protect']==1 and a[0]['uncertain']==1
assert a[1]['exclude']==2 and a[1]['protect']==1
assert a[2]['records']==[5,6,7]
assert review([('LOGO   DESIGN','protect'),('logo designer','exclude')])[0]['records']==[2]
print(json.dumps(a,indent=2))
