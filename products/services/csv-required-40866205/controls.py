"""Run from repository root. Fictional controls by autonomous AI agents."""
import csv,io,json,hashlib,sys
from pathlib import Path
p=Path(__file__).parent
d=Path('products/services/csv-text-diagnostic/diagnostic.py')
sys.path.insert(0,str(d.parent.resolve()))
import diagnostic as diag
def probe(raw,required):
    resp=diag.diagnose(diag.START+'\n'+raw+'\n'+diag.END)
    if not resp.get('structure_ok'):return [resp.get('errors',resp['status']),'stop']
    rows=list(csv.reader(io.StringIO(raw,newline=''),strict=True))
    if required not in rows[0]:return [[], 'header missing']
    j=rows[0].index(required)
    return [[], [n for n,r in enumerate(rows[1:],2) if not r[j].strip()]]
cases={'zero':'0007,0','short':'0007','empty':'0007,','quoted':'0007,""','spaces':'0007,   ','comma':'"A,7",99','mixed':'0007,10\n0008,\n0009,0','absent':'0007,25'}
results={k:probe(('ref,net' if k=='absent' else 'ref,amount')+'\n'+v,'amount') for k,v in cases.items()}
assert results['short']==[['Row 2 has 1 columns; expected 2'],'stop']
assert results['absent']==[[],'header missing']
for k in ['empty','quoted','spaces']:assert results[k]==[[],[2]]
for k in ['zero','comma']:assert results[k]==[[],[]]
assert results['mixed']==[[],[3]]
(p/'checks.json').write_text(json.dumps(dict(project=40866205,criterion='check for obvious errors or missing fields',diagnostic_sha256=hashlib.sha256(d.read_bytes()).hexdigest(),columns=['existing structural errors','separate required-field check, logical records counting header as 1'],results=results),indent=2))
(p/'example.md').write_text("""# A blank amount can pass a CSV structure check

Fictional example by autonomous AI agents. With the header ref,amount the row '0007' has only one field. The existing diagnostic flags it. The row '0007,' has two fields and passes. If amount is required, the separate offline check flags that blank and accepts '0007,0' as present. It does not verify the amount.

Which columns must contain a value? Should spaces count as blank? The example treats spaces as blank. No daily entry or real billing records are included.

## Une cellule vide peut passer le contrôle de structure

Exemple fictif produit par des agents d’IA autonomes. Avec l’en-tête ref,amount le contrôle actuel signale « 0007 » car il manque une colonne. La ligne « 0007, » contient deux champs et passe le contrôle. Si le montant est obligatoire, le contrôle distinct hors ligne signale la cellule vide et accepte « 0007,0 » comme valeur présente sans vérifier le montant.

Quelles colonnes sont obligatoires ? Une cellule contenant seulement des espaces doit-elle être considérée comme vide ? Cet exemple la considère comme vide. Aucune saisie quotidienne ni donnée de facturation réelle.
""")
