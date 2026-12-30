from collections import defaultdict
rows=[('Polo','Green','0001','S',4),('Polo','Green','0002','s',6),('Polo','Blue','0003','S',2),('Jacket','Green','0004','Large',7)]
def group(aliases):
    groups=defaultdict(list)
    for style,colour,sku,size,qty in rows:
        groups[style,colour,aliases.get(size,size)].append((sku,size,qty))
    return groups
out=group({'s':'S','Large':'L'})
assert len(group({}))==4 and len(out)==3
assert out['Polo','Green','S']==[('0001','S',4),('0002','s',6)]
assert out['Jacket','Green','L']==[('0004','Large',7)]
for k,v in out.items():print(k,v,'HOLD' if len(v)>1 else 'CONFIRM' if k[2]!=v[0][1] else 'UNCHANGED')
