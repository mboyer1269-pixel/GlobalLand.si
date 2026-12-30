from pathlib import Path
import xml.etree.ElementTree as E,json
p=Path(__file__).parent
src=(p/'source.txt').read_text().splitlines()
xml=(p/'sample.xml').read_text()
ns='{http://www.tei-c.org/ns/1.0}'
def check(x):
 r=E.fromstring(x)
 rows=r.findall('.//'+ns+'row')
 actual=[' | '.join(''.join(c.itertext()) for c in row.findall(ns+'cell')) for row in rows]
 return [i+1 for i in range(max(len(src),len(actual))) if src[i:i+1]!=actual[i:i+1]], [e.text for e in r.iter(ns+'unclear')]
cases={'original':xml,'lost_zero':xml.replace('07:05','7:05'),'wrong_day':xml.replace('02 Jan','01 Jan'),'lost_flag':xml.replace('<unclear>8</unclear>','8'),'missing_row':xml[:xml.rindex('<row>')]+xml[xml.rindex('</row>')+6:]}
out={k:check(v) for k,v in cases.items()}
assert out=={'original':([],['8']),'lost_zero':([2],['8']),'wrong_day':([3],['8']),'lost_flag':([],[]),'missing_row':([3],[])}
print(json.dumps(out))
