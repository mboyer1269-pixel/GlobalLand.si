from decimal import Decimal as D
import json
from pathlib import Path
def comparer(ref, unite, prix, devis, quantite):
    ident, base, tarif = devis
    if ident != ref or not unite.strip() or base != unite:
        return ['À clarifier', None]
    delta = (D(tarif)-D(prix))*D(quantite)
    return ['Écart' if delta else 'Concordance', str(delta)]
cas = [('01','jour','450.00',('01','jour','465.00'),3),('01','jour','450.00',('01','jour','450.00'),3),('01','jour','450.00',('01','heure','60.00'),3),('01','jour','450.00',('1','jour','450.00'),3)]
resultats = [comparer(*c) for c in cas]
assert resultats == [['Écart','45.00'],['Concordance','0.00'],['À clarifier',None],['À clarifier',None]]
print(json.dumps([dict(entree=c,resultat=r) for c,r in zip(cas,resultats)],ensure_ascii=False,indent=2))