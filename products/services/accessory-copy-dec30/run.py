import csv,json
from pathlib import Path
d=Path(__file__).parent
specs=[('001','Arc shoulder bag','pebbled leather','28 × 18 × 8 cm','zip pocket','A curved top line softens the silhouette of this pebbled leather shoulder bag. Fine tonal stitching follows the arc from strap to strap. Inside, a zip pocket keeps your keys separate from the rest of your day. At 28 × 18 × 8 cm, the Arc sits neatly under your arm.'),('002','Fold wallet','smooth calfskin','11 × 9 × 2 cm','six card slots','A single line of contrast stitching frames the smooth calfskin of the Fold wallet. Open it to find six card slots arranged in two stepped rows, so you can see each card at a glance. The slim bifold measures 11 × 9 × 2 cm when closed.')]
def check(rows):
 return [a[0] for a,b in zip(specs,rows,strict=True) if list(a[:2])!=b[:2] or not all(x in b[2] for x in a[2:5]) or any(x[3] in b[2] for x in specs if x!=a)]
p=d/'sample.csv'
with p.open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f)
 w.writerow(['SKU','Title','Description'])
 w.writerows((a[0],a[1],a[5]) for a in specs)
with p.open(encoding='utf8',newline='') as f: rows=list(csv.reader(f))[1:]
assert not check(rows)
bad=[r[:] for r in rows]
bad[0][2]=bad[0][2].replace(specs[0][3],specs[1][3])
bad[1][2]=bad[1][2].replace(specs[1][2],'leather')
assert check(bad)==['001','002']
print(json.dumps(dict(fictional_rows=len(rows),clean_errors=check(rows),wrong_size_and_missing_material=check(bad),limits='Literal field tests only. All design details invented for demonstration. No merchant facts or subjective approval verified.')))
