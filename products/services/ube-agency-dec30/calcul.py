from decimal import Decimal, InvalidOperation
import csv,sys
from pathlib import Path
def calculate(rows):
    total=Decimal(0)
    missing=[]
    if len(rows)!=7: raise ValueError('Sept postes attendus')
    for i,row in enumerate(rows,2):
        if len(row)!=7: raise ValueError('Colonnes incorrectes')
        if any(not x.strip() for x in row[3:6]) or not row[6].strip() or row[6].startswith('À confirmer'):
            missing.append(i)
            continue
        q,h,r=[Decimal(x.strip().replace(',','.')) for x in row[3:6]]
        if any(not x.is_finite() or x<0 for x in (q,h,r)) or q!=q.to_integral_value(): raise ValueError('Valeur invalide')
        total+=q*h*r
    return {'lignes_a_confirmer':missing,'total_eur_ht':None if missing else str(total.quantize(Decimal('0.01')))}
if __name__=='__main__':
    with Path(sys.argv[1]).open(encoding='utf-8-sig',newline='') as f:
        data=list(csv.reader(f,delimiter=';'))
    print(calculate(data[1:]))
