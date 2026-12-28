import json
rows=[['0007','100g','not_supplied',None],['0008','100g','reported',0],['0009','100g','not_significant_statement',None],['0010','100ml','reported',120]]
def compare(out):
    return [a[0] for a,b in zip(rows,out) if json.dumps(a)!=json.dumps(b)] if len(rows)==len(out) else ['row count']
results={}
for name,i,j,v in [('clean',0,3,None),('fill_missing',0,3,0),('erase_zero',1,3,None),('collapse_statement',2,2,'not_supplied'),('invent_zero',2,3,0),('change_basis',3,1,'100g'),('boolean_zero',1,3,False)]:
    out=json.loads(json.dumps(rows)); out[i][j]=v
    results[name]=compare(out)
    assert results[name]==([] if name=='clean' else [rows[i][0]])
print(json.dumps({'fictional_rows':rows,'flagged_ids':results},indent=2))
