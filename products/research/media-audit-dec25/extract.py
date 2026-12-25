import pathlib,json,csv,hashlib
p=pathlib.Path(__file__).parent
rows=json.loads((p/'records.json').read_text())['results']
r=next(x for x in rows if x['nature']=='ATTRIBUTION')
d=json.loads(r['donnees'])['EFORMS']['ContractAwardNotice']
e=d['ext:UBLExtensions']['ext:UBLExtension']['ext:ExtensionContent']['efext:EformsExtension']
n=e['efac:NoticeResult']

def one(seq,k,v):
 a=[x for x in seq if k(x)==v]
 assert len(a)==1
 return a[0]
def lookup(kind,key):
 return one(n['efac:'+kind],lambda x:x['cbc:ID'],key)
def money(x):
 assert x['@currencyID']=='EUR'
 return int(x['#text'])
out=[]
for a in n['efac:LotResult']:
 lot=a['efac:TenderLot']['cbc:ID']
 b=lookup('LotTender',a['efac:LotTender']['cbc:ID'])
 c=lookup('SettledContract',a['efac:SettledContract']['cbc:ID'])
 assert c['efac:LotTender']['cbc:ID']==b['cbc:ID'] and b['efac:TenderLot']['cbc:ID']==lot
 t=lookup('TenderingParty',b['efac:TenderingParty']['cbc:ID'])
 org=t['efac:Tenderer']['cbc:ID']
 co=one([x['efac:Company'] for x in e['efac:Organizations']['efac:Organization']],lambda x:x['cac:PartyIdentification']['cbc:ID'],org)
 l=one(d['cac:ProcurementProjectLot'],lambda x:x['cbc:ID']['#text'],lot)['cac:ProcurementProject']
 out.append([r['idweb'],lot,c['cbc:ID'],b['cbc:ID'],t['cbc:ID'],org,co['cac:PartyName']['cbc:Name']['#text'],money(l['cac:RequestedTenderTotal']['cbc:EstimatedOverallContractAmount']),money(a['efac:FrameworkAgreementValues']['cbc:MaximumValueAmount']),b['efac:SubcontractingTerm']['efbc:TermCode']['#text'],l['cbc:Name']['#text']])
assert sum(x[8] for x in out)==money(n['efbc:OverallMaximumFrameworkContractsAmount'])==2220000
assert one(out,lambda x:x[1],'LOT-0002')[6:10]==['EBIQUITY SAS',225000,450000,'not-known']
with (p/'lots.csv').open('w') as f:
 w=csv.writer(f);w.writerow('avis lot contrat offre partie organisation titulaire estimation_EUR plafond_EUR sous_traitance objet'.split());w.writerows(out)
print((p/'lots.csv').read_text())
