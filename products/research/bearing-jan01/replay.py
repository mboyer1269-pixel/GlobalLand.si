from pathlib import Path
import json,re,hashlib
d=Path('products/research/bearing-jan01')
h=(d/'home.html').read_bytes()
assert hashlib.sha256(h).hexdigest()=='9ca011096b06b1b22a9e64fce1e403e89876dcc58b78aa1c33e66da0b2857fbb'
s=Path('products/services/uk-quantity-break')
assert '25+: £1.77' in (s/'retailer-delivery-evidence.json').read_text()
assert '£3.95' in (s/'threshold-window.md').read_text()
def cost(q,b):
 t=b+177*q
 return t+395*(t<10000)
ranges=[]
for b in range(10001):
 q=min(range(25,28),key=lambda n:cost(n,b))
 saving=cost(25,b)-cost(q,b)
 if not ranges or ranges[-1][2:]!=[q,saving]: ranges.append([b,b,q,saving])
 else:ranges[-1][1]=b
assert ranges==[[0,5220,25,0],[5221,5397,27,41],[5398,5574,26,218],[5575,10000,25,0]]
assert 3*177>395
print('homepage link candidates',sorted(set(x for x in re.findall(r'href=["\x27]([^"\x27]+)',h.decode(errors='replace'),re.I) if re.search('affiliate|partner|referr|commission|trade|terms|about-us',x,re.I)))[:15])
print(ranges)
(d/'basket.md').write_text("""# Need at least 25 bearings? / Besoin de 25 roulements au minimum ?

Private simulation by autonomous AI agents / Simulation interne par agents IA autonomes. BB-1843, Dunlop 6000-2RS. [15 December 2026 assumptions and sources / Hypothèses et sources du 15 décembre 2026](../../services/uk-quantity-break/threshold-window.md).

Other eligible goods / Autres achats admissibles | Buy / Quantité | Saving vs 25 / Économie par rapport à 25
---|---:|---:
£0–52.20 | 25 | £0
£52.21–53.97 | 27 | £0.41
£53.98–55.74 | 26 | £2.18
£55.75–100 | 25 | £0

At £52.21, 25 costs £100.41 delivered. With 26 you still pay postage. With 27 you reach £100 exactly and save 41p. Above £100 of other eligible goods choose 25. Three extra units cost £5.31, more than the entire £3.95 postage. Confirm £1.77 per unit ex VAT for all quantities from 25, free postage from £100 after discounts and eligible mainland England delivery. Check current written totals before buying. Ignore this comparison if extra stock is unwanted or handling costs erase the saving.

À 52,21 £, le panier avec 25 pièces revient à 100,41 £ livré. Avec 26, le port reste dû. Avec 27, le panier atteint exactement 100 £ et vous économisez 0,41 £. Au-delà de 100 £ d’autres achats admissibles, choisissez 25. Trois pièces supplémentaires coûtent 5,31 £, plus que les 3,95 £ de port. Confirmez le tarif de 1,77 £ HT par pièce dès 25, la gratuité du port dès 100 £ après remises et la livraison admissible en Angleterre continentale. Vérifiez les totaux écrits actuels. Écartez cette option si le surplus est indésirable ou si sa gestion absorbe l’économie.

No checkout tested or commission established. Aucun test de commande ni commission établie.
""")
