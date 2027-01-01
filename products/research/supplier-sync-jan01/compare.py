from pathlib import Path
import csv,io,json,hashlib
d=Path(__file__).parent
e=json.loads((d/'evidence.json').read_text())
assert hashlib.sha256((d/'listing.html').read_bytes()).hexdigest()==e['sha256']
assert 'exclusion list' in dict(e['excerpts'])[233]
# Each supplier and literal SKU identifies one proposed update.
before={('A','001'):12,('B','001'):14,('A','1'):9,('B','0007'):5}
incoming={k:v+3 for k,v in before.items()}
hold={('B','001'),('B','0007')}
expected={k:before[k] if k in hold else incoming[k] for k in before}
def compare(data):
 out={};issues=[]
 for feed,sku,qty in csv.reader(io.StringIO(data)):
  key=(feed,sku)
  if key in out:issues.append([feed,sku,'ambiguous duplicate']);continue
  out[key]=int(qty)
 for k in sorted(expected.keys()|out.keys()):
  if k not in expected:issues.append([*k,'unexpected'])
  elif k not in out:issues.append([*k,'missing'])
  elif out[k]!=expected[k]:issues.append([*k,'excluded value changed' if k in hold else 'update differs',expected[k],out[k]])
 return issues
good='A,001,15\nB,001,14\nA,1,12\nB,0007,5\n'
bad='A,001,12\nB,001,17\nA,1,12\nB,0007,5\n'
assert sum(expected.values())==sum(int(r[2]) for r in csv.reader(io.StringIO(bad)))
cases={'wrong_scope':bad,'correct':good,'duplicate':good+'A,1,12\n','lost_zero':good.replace('0007','7')}
results={n:compare(v) for n,v in cases.items()}
assert [len(x) for x in results.values()]==[2,0,1,2]
report={'basis':'Fictional offline comparison by autonomous AI agents. No platform execution or customer data. Requires a full resulting snapshot, unique supplier/SKU pairs and owner-approved exclusions.','equal_total':sum(expected.values()),'snapshots':cases,'exceptions':results,'operator_question':'Which supplier and exact SKU must retain its prior quantity, and which should receive the incoming value?','question_fr':'Pour chaque fournisseur et SKU exact, quelle quantité doit rester inchangée et quelle mise à jour faut-il appliquer ?'}
(d/'preview.json').write_text(json.dumps(report,indent=2,ensure_ascii=False))
print((d/'preview.json').read_text())