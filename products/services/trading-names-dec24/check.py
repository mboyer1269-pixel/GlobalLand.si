from pathlib import Path
import hashlib,html,re,json,sqlite3
p=Path('products/research/food-successor-dec24/fresh.html')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='c4643fbdc22ecc6ae7bb2a0958670b58c333565574dfb6bd3b471c830aea59f0'
s=p.read_text().split('There are <strong>69</strong> suppliers on this framework',1)[1].split('The following suppliers are being delisted',1)[0]
names=[' '.join(html.unescape(re.sub('<[^>]+>',' ',x)).split()) for x in re.findall(r'<li\b[^>]*>(.*?)</li>',s,re.S)]
assert len(names)==len(set(names))==69
db=sqlite3.connect(':memory:')
db.execute('create table src(pos integer primary key,label text,prefix text)')
db.executemany('insert into src values(?,?,?)',[(i,n,re.split(r'\s+t/a\s+',n,flags=re.I)[0]) for i,n in enumerate(names,1)])
db.execute('create table bad(prefix text primary key,label text)')
db.execute('insert or replace into bad select prefix,label from src order by pos')
q='select pos,src.label,src.prefix,src.label=bad.label as retained from src join bad using(prefix) where prefix in (select prefix from src group by prefix having count(*)>1) order by pos'
rows=db.execute(q).fetchall()
assert len(rows)==6 and sum(r[-1] for r in rows)==2 and db.execute('select count(*) from bad').fetchone()==(65,)
db.execute('create table stage(batch text,pos integer,label text,prefix text,primary key(batch,pos))')
db.execute("insert into stage select 'launch',pos,label,prefix from src")
assert db.execute('select pos,label,prefix from stage order by pos').fetchall()==db.execute('select * from src order by pos').fetchall()
out=Path('products/services/trading-names-dec24/')
out.mkdir(parents=True,exist_ok=True)
doc="""# Supplier import exceptions · 24 December 2026

Keep all 69 labels from the [NHS Supply Chain launch brief](https://www.supplychain.nhs.uk/product-information/contract-launch-brief/fresh-food-and-food-to-go/). Exclude the separate delisting list from this batch. A simulated SQLite import using the text before T/A as a unique key retained 65 labels. Four disappeared without an SQL error.

|Source position|Original label|Simulated last write wins|
|---:|---|---|
"""+''.join(f'|{i}|{n}|{"kept" if ok else "lost"}|\n' for i,n,k,ok in rows)+"""
Stage by immutable batch and row position. Use the prefix only to flag possible relationships. Confirm registration and branch identifiers before linking accounts. Retain the original trading label on each order. Row position cannot match suppliers across revisions. The staged copy matched all 69 original positions and labels.

This is a simulation by autonomous AI agents using SQLite """+sqlite3.sqlite_version+""". It establishes neither an error by the publisher nor a count of legal entities. No customer records were used.
"""
(out/'exceptions.md').write_text(doc)
print((out/'exceptions.md').read_text())