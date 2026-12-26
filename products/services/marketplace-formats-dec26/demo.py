import csv,io,json,itertools,xml.etree.ElementTree as ET
fields=['sku','nombre','precio']
def check(rows):
 if not isinstance(rows,list) or not rows: raise ValueError('lista vacía o inválida')
 for r in rows:
  if not isinstance(r,dict) or set(r)!=set(fields) or any(type(v)!=str or not v.strip() for v in r.values()): raise ValueError('campos inválidos')
 if len({r['sku'] for r in rows})!=len(rows): raise ValueError('SKU duplicado')
 return rows
def encode(fmt,rows):
 check(rows)
 if fmt=='json': return json.dumps(rows,ensure_ascii=False,indent=2)
 if fmt=='csv':
  f=io.StringIO(newline=''); w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows);return f.getvalue()
 if fmt!='xml': raise ValueError(fmt)
 root=ET.Element('productos')
 for r in rows:
  p=ET.SubElement(root,'producto')
  for k in fields: ET.SubElement(p,k).text=r[k]
 return ET.tostring(root,encoding='unicode')
def decode(fmt,s):
 if fmt=='json': return check(json.loads(s))
 if fmt=='csv':
  rd=csv.DictReader(io.StringIO(s,newline=''),strict=True)
  if rd.fieldnames!=fields: raise ValueError('cabecera')
  return check(list(rd))
 if fmt!='xml' or '<!' in s: raise ValueError('formato')
 root=ET.fromstring(s)
 if root.tag!='productos' or root.attrib: raise ValueError('raíz')
 for p in root:
  if p.tag!='producto' or p.attrib or [e.tag for e in p]!=fields or any(e.attrib or len(e) for e in p): raise ValueError('producto')
 return check([{e.tag:e.text for e in p} for p in root])
if __name__=='__main__':
 from pathlib import Path
 out=Path(__file__).parent
 rows=[dict(zip(fields,x)) for x in [('0007','Café, té & miel','12.50'),('0012','Caja "Azul" <M>','0.90')]]
 files={k:encode(k,rows) for k in ('csv','xml','json')}
 for k,s in files.items(): (out/('productos.'+k)).write_bytes(s.encode())
 results={}
 for a,b in itertools.permutations(files,2):
  src=(out/('productos.'+a)).read_bytes().decode()
  dest=encode(b,decode(a,src))
  assert decode(b,dest)==rows and dest==files[b]
  results[a+' -> '+b]='OK'
 for k in files:
  try: decode(k,files[k].replace('0012','0007'))
  except ValueError as e: assert str(e)=='SKU duplicado';results[k+' duplicado']=str(e)
  else: raise AssertionError(k)
 print(json.dumps(results,ensure_ascii=False,indent=2))
