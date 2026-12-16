import zipfile,xml.etree.ElementTree as ET,hashlib,json
from pathlib import Path
files={'mimetype':'application/epub+zip','META-INF/container.xml':'<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="book.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'}
pages={'start':'Start <a href="hint.xhtml">Show the clue</a>','hint':'Clue <a href="start.xhtml">Return to start</a>','end':'Finish'}
for k,v in pages.items():
 files[k+'.xhtml']=f'<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><title>{k}</title></head><body><p>{v}</p></body></html>'
files['nav.xhtml']='<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en"><head><title>Contents</title></head><body><nav epub:type="toc"><ol><li><a href="start.xhtml">Start</a></li><li><a href="end.xhtml">Finish</a></li></ol></nav></body></html>'
items=''.join(f'<item id="{k}" href="{k}.xhtml" media-type="application/xhtml+xml"/>' for k in pages)
files['book.opf']='<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="uid">urn:uuid:5cb86192-45bc-4dc1-b863-bdd4d1545433</dc:identifier><dc:title>Clue route</dc:title><dc:language>en</dc:language><meta property="dcterms:modified">2026-12-16T00:00:00Z</meta></metadata><manifest>'+items+'<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/></manifest><spine><itemref idref="start"/><itemref idref="hint" linear="no"/><itemref idref="end"/></spine></package>'
with zipfile.ZipFile('clue.epub','w') as z:
 for k,v in files.items(): z.writestr(zipfile.ZipInfo(k),v)
with zipfile.ZipFile('clue.epub') as z:
 assert z.namelist()[0]=='mimetype' and z.testzip() is None
 trees={k:ET.fromstring(z.read(k)) for k in z.namelist()[1:]}
 opf=trees[trees['META-INF/container.xml'].find('.//{*}rootfile').get('full-path')]
 manifest={i.get('id'):i.get('href') for i in opf.findall('.//{*}item')}
 assert set(manifest.values())<=set(trees)
 spine=opf.findall('.//{*}itemref')
 def primary(rows): return [manifest[i.get('idref')] for i in rows if i.get('linear','yes')!='no']
 route=primary(spine)
 links={k:[a.get('href') for a in t.findall('.//{*}a')] for k,t in trees.items() if k.endswith('.xhtml')}
 assert route==['start.xhtml','end.xhtml'] and links['start.xhtml']==['hint.xhtml'] and links['hint.xhtml']==['start.xhtml'] and links['nav.xhtml']==route
 spine[1].attrib.pop('linear')
 assert primary(spine)==['start.xhtml','hint.xhtml','end.xhtml']
 print(json.dumps(dict(sha256=hashlib.sha256(Path('clue.epub').read_bytes()).hexdigest(),primary=route,links=links,without_attribute=primary(spine),scope='Offline package and route model only. No reader or EPUBCheck execution.'),indent=2))
