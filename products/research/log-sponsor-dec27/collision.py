import csv,json
def parse(line,sep):
    return next(csv.reader([line],delimiter=sep,strict=True))
a,b='0007,"Oak, blue",M','"0007, Oak",blue,M'
x,y=[parse(t,",") for t in (a,b)]
flat=", ".join(x)
assert len(x)==len(y)==3 and x!=y and flat==", ".join(y)
assert len(parse(flat,","))==4
assert all(json.loads(json.dumps(row))==row for row in (x,y))
c="0007;12,50;M"
before,after=[parse(t,";") for t in (c,c.replace(",",", "))]
assert len(before)==len(after)==3 and before[1]!=after[1]
print(json.dumps(dict(originals=[a,b],decoded=[x,y],same_display=flat,decimal_before=before,decimal_after=after),indent=2))
