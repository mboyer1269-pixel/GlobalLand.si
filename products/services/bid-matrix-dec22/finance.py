from decimal import Decimal
import re,sys,json
from pathlib import Path
rules=[('turnover year 1 GBP','>=',3500000),('turnover year 2 GBP','>=',3500000),('return on capital employed','>',0),('current ratio','>',1),('gearing percent','<',100),('interest coverage','>=',2)]
def compare(raw,op,limit):
    if not isinstance(raw,str) or not re.fullmatch(r'-?[0-9]{1,18}(?:[.][0-9]{1,18})?',raw):
        return 'clarify'
    x=Decimal(raw)
    return 'meets numeric threshold' if {'>':x>limit,'<':x<limit,'>=':x>=limit}[op] else 'does not meet threshold'
def report(values):
    if not isinstance(values,list) or len(values)!=6:
        raise ValueError('Supply exactly six decimal strings in worksheet order')
    return [dict(field=k,rule=f'{op} {limit}',observed=v,result=compare(v,op,limit)) for (k,op,limit),v in zip(rules,values)]
if __name__=='__main__':
    print(json.dumps(report(json.loads(Path(sys.argv[1]).read_text())),indent=2))
