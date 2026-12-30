from pathlib import Path
import xml.etree.ElementTree as E,json
p=Path(__file__).parent
xml=(p/'sample.xml').read_text()
ns='{http://www.tei-c.org/ns/1.0}'
def inspect(x):
 rows=E.fromstring(x).findall('.//'+ns+'row')
 return [' | '.join(''.join(c.itertext()) for c in row.findall(ns+'cell')) for row in rows],[[i,j,u.text] for i,row in enumerate(rows,1) for j,c in enumerate(row.findall(ns+'cell'),1) for u in c.iter(ns+'unclear')]
a=xml.replace('07:05','07:08')
b=a.replace('<unclear>8</unclear>','8').replace('07:08','07:0<unclear>8</unclear>',1)
x,y=inspect(a),inspect(b)
assert x[0]==y[0] and x[1]==[[3,2,'8']] and y[1]==[[2,2,'8']]
print(json.dumps({'fictional':True,'same_text':x[0],'expected':x[1],'received':y[1]}))
