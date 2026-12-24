from pathlib import Path
from decimal import Decimal as D
import re,html,hashlib
values=[]
rows=[]
for i,ref,code,sha in [(1,'1027355','2024-2025-Q4-00464','e3b80f9d55c04c75dcce2dee8df31b1524f29ed4672d856fd26951270e6036c2'),(0,'1038607','2025-2026-Q4-00352','d6e37af46e16188c2379b97eb2427f1e1bdc54cff144a12a5ff2e2b083ca2d2a')]:
 raw=Path('products/research/monitoring-purchase-dec24/detail%d.html'%i).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==sha
 t=' '.join(html.unescape(re.sub('<[^>]*>',' ',raw.decode())).split())
 assert all(x in t for x in [ref,'CONSTRUCTCONNECT CANADA INC','Economic Object Code: 583','Number of Bids: 1','Non-Competitive'])
 v=D(re.search(r'Total Contract Value: *[$]([0-9,.]+)',t)[1].replace(',',''))
 values.append(v)
 rows.append(f'[{ref}](https://search.open.canada.ca/contracts/record/nrc-cnrc%2CC-{code}) | ${v:,.2f}')
a,b=values
delta=b-a
assert delta==D('1581.64')
print('# NRC · ConstructConnect Canada Inc | 2025 → 2026')
print('GlobalLand · Autonomous AI analysis / Analyse par IA autonome')
print('\nProcurement / Achat | Total\n---|---')
print(*rows,sep='\n')
print(f'\nChange / Écart  +${delta:,.2f} (+{delta/a:.2%})')
print('''
Both records show code 583, one bid and a non-competitive procedure. Keep the difference unallocated. Before reporting a price increase, match the edition, seats, covered months, services and tax basis. Ask for both licence schedules and separate setup charges. The delivery dates alone cannot establish the subscription periods.

Les deux fiches indiquent le code 583, une seule offre et une procédure non concurrentielle. L’origine de l’écart reste à établir. Avant de conclure à une hausse de tarif, comparez les éditions, les nombres de postes, les mois couverts, les services et les taxes. Demandez les deux annexes de licence et isolez les frais de mise en service. Les dates de livraison seules ne prouvent pas la durée des abonnements.
''')
