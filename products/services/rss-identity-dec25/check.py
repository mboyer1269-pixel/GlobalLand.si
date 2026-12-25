from pathlib import Path
import hashlib,json,sqlite3,xml.etree.ElementTree as ET
raw=Path('products/research/board-fit-dec25/vue-feed.xml').read_bytes()
assert b'<!DOCTYPE' not in raw and b'<!ENTITY' not in raw
items=ET.fromstring(raw).findall('./channel/item')
pairs=[(x.findtext('guid'),x.findtext('link')) for x in items]
assert len(pairs)==896 and all(g and l for g,l in pairs)
db=sqlite3.connect(':memory:')
db.execute('create table rss(g text,l text)')
db.executemany('insert into rss values(?,?)',pairs)
query="""SELECT count(*),count(distinct g),count(distinct l),
sum(g=l),sum(l=g||'?utm_source=rssfeed'),
sum(exists(select 1 from rss b where b.g=a.l)),
sum(instr(g,'?')>0) FROM rss a"""
def counts():
 return dict(zip('rows unique_guid unique_link exact_pairs tagged_pairs literal_link_found_in_guid_set guid_with_query'.split(),db.execute(query).fetchone()))
out=dict(source='https://app.vuejobs.com/feed/posts',sha256=hashlib.sha256(raw).hexdigest(),observed=counts(),sqlite=sqlite3.sqlite_version,sql=query)
db.execute('delete from rss')
db.executemany('insert into rss values(?,?)',[('job/7','job/7?utm_source=rssfeed'),('job/8?role=A','job/8?role=B'),('job/9','job/9')])
out['fictional']=counts()
assert out['fictional']['tagged_pairs']==out['fictional']['exact_pairs']==1
assert db.execute("select count(*) from rss where g<>l and l<>g||'?utm_source=rssfeed'").fetchone()==(1,)
print(json.dumps(out,indent=2))
