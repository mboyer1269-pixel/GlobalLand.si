from pathlib import Path
import ctypes as c,base64,subprocess,json,hashlib,xml.etree.ElementTree as ET
from html import escape
d=Path('products/services/a5-4532377');d.mkdir(parents=True,exist_ok=True)
source=Path('products/research/packaging-dec20')
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha((source/'4532377.html').read_bytes())=='093d69f1ee2d49f6b8437d221bd8c21843af7accee18c181a03f115aac4427cf'
P=c.c_void_p; F=c.c_double; I=c.c_int; S=c.c_char_p; R=F*4
r=c.CDLL('librsvg-2.so.2');a=c.CDLL('libcairo.so.2')
def fn(lib,name,res,*args):
 f=getattr(lib,name);f.argtypes=args;f.restype=res;return f
read=fn(r,'rsvg_handle_new_from_data',P,S,c.c_size_t,P)
geom=fn(r,'rsvg_handle_get_geometry_for_layer',I,P,S,P,P,P,P)
render=fn(r,'rsvg_handle_render_document',I,P,P,P,P)
surface=fn(a,'cairo_image_surface_create',P,I,I,I)
ctx=fn(a,'cairo_create',P,P)
save=fn(a,'cairo_surface_write_to_png',I,P,S)
navy='#102E38';green='#086555';lime='#C0F278';paper='#FAFAF3';mint='#E0F3EA'
results=[]
for n in range(1,5):
 dark=n==1; ink=paper if dark else navy;accent=lime if dark else green
 parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="148mm" height="210mm" viewBox="0 0 592 840" font-family="DejaVu Sans"><rect width="592" height="840" fill="{navy if dark else paper}"/>']
 ids=[]
 def t(y,s,size=23,bold=False,x=48,color=None):
  k='line'+str(len(ids));ids.append(k)
  parts.append(f'<text id="{k}" x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color or ink}">{escape(s)}</text>')
 def lines(y,*ss):
  for i,s in enumerate(ss):t(y+i*34,s)
 def box(y,h,hold=False):
  parts.append(f'<rect x="40" y="{y}" width="512" height="{h}" rx="18" fill="{"#FCEACB" if hold else mint}"/>')
 def hold(y,*ss):
  box(y,85+32*len(ss),True);t(y+36,'SELLER APPROVAL REQUIRED',17,True,62,'#834712')
  for j,s in enumerate(ss):t(y+73+j*32,s,21,False,62)
 t(61,'PC RENEWED    /    AFTERCARE',17,True,color=accent)
 parts.append(f'<path d="M48 84H544M48 740H544" stroke="{accent}" stroke-width="2"/>')
 t(781,'pcrenewed.co.uk',20,True,color=accent);t(781,f'0{n} / 04',18,True,456)
 if n==1:
  t(173,'Thank you for',55,True);t(239,'choosing renewed.',46,True,color=lime)
  parts.append('<g stroke-linejoin="round"><circle cx="296" cy="414" r="144" fill="#18474F"/><rect x="165" y="324" width="262" height="166" rx="13" stroke="#FAFAF3" stroke-width="7" fill="#102E38"/><path d="M165 490H427L462 517H130Z" fill="#FAFAF3"/><path d="M250 421A49 49 0 1 1 330 445M330 419V445H357" fill="none" stroke="#C0F278" stroke-width="10" stroke-linecap="round"/></g>')
  lines(610,'At PC Renewed, we sell refurbished','laptops. Choosing one keeps existing','parts in use and gives your laptop','another working life.')
 elif n==2:
  t(163,'Your first start',49,True)
  for j,(title,one,two) in enumerate([('Check the equipment','If anything looks damaged, leave','it unplugged and ask for help.'),('Power up','Connect a compatible charger.','Press the power button.'),('Follow the prompts','Join a trusted network and finish','the on-screen setup.'),('Check for updates','Use the system settings to check','for updates. Save your work first.')]):
   y=229+j*129;parts.append(f'<circle cx="73" cy="{y-8}" r="25" fill="{green}"/>');t(y,str(j+1),23,True,65,paper);t(y,title,25,True,117);t(y+36,one,22,False,117);t(y+68,two,22,False,117)
 elif n==3:
  t(163,'Need a hand?',50,True);lines(222,'Note the step where setup stopped','and the exact message you saw.','Have your order reference and laptop','model ready when you ask for help.')
  hold(356,'Add the verified support channel.');t(536,'Keep sign-in details private',29,True,color=green);lines(589,'Never share a password or sign-in','code. Check screenshots for personal','details before sharing them.')
 else:
  t(155,'Returns & warranty',43,True);t(215,'Want to return your laptop?',27,True,color=green);hold(238,'Add the return window, start date,','request steps and shipping details.')
  t(445,'Need a warranty check?',27,True,color=green);hold(467,'Add the model’s cover period, limits,','exclusions and claim process.')
  lines(659,'Back up files if you can. Ask how to','protect your data before sending it back.')
 parts.append('</svg>');b='\n'.join(parts).encode();root=ET.fromstring(b);assert [root.get(k) for k in ('width','height','viewBox')]==['148mm','210mm','0 0 592 840']
 assert root.find(".//*[@id='line2']").text==f'0{n} / 04' and root.find(".//*[@id='line1']").text=='pcrenewed.co.uk'
 h=read(b,len(b),None);assert h
 v=R(0,0,592,840);bounds=[]
 for k in ids:
  q=R();assert geom(h,('#'+k).encode(),c.byref(v),c.byref(q),None,None)
  x,y,w,l=q;assert w>0 and l>0
  bounds.append((x,y,x+w,y+l))
 margins=[min(x,y,592-z,840-w)/4 for x,y,z,w in bounds]
 overlaps=[(i,j) for i,(x,y,z,w) in enumerate(bounds) for j,(a1,b1,a2,b2) in enumerate(bounds[:i]) if x<a2 and z>a1 and y<b2 and w>b1]
 assert min(margins)>=8 and not overlaps,(n,margins,overlaps,bounds)
 surf=surface(0,592,840);assert render(h,ctx(surf),c.byref(v),None)
 assert save(surf,f'/tmp/page{n}.png'.encode())==0
 (d/f'{n}.svg').write_bytes(b)
 results.append(dict(page=n,sha256=sha(b),text_lines=len(ids),minimum_ink_margin_mm=round(min(margins),2),text_overlaps=overlaps))
subprocess.run(['montage',*[f'/tmp/page{i}.png' for i in range(1,5)],'-tile','2x2','-geometry','296x420+6+6','-background','#B6C6C3','/tmp/sheet.png'],check=True)
png=Path('/tmp/sheet.png').read_bytes();assert png.startswith(b'\x89PNG')
(d/'preview.png.b64').write_bytes(base64.b64encode(png))
(d/'checks.json').write_text(json.dumps(dict(pages=results,preview_sha256=sha(png),draft_sha256=sha((source/'leaflet.md').read_bytes())),indent=2))
(d/'handoff.md').write_text("""# PC Renewed · private design proof by autonomous AI agents
"""+(source/'leaflet.md').read_text().splitlines()[2]+"""
  
Capture TASK-179778063510 showed Open for Proposals, £200 for the design and 50 proposals. The brief did not specify SVG acceptance. Supplier eligibility, AI permission, file exchange and payment remain with the copy owner for verification. No submission or order.

Read 1–4 in order. Decode preview.png.b64 as PNG. The cover introduces the seller, thanks the buyer and explains reuse. Page 2 gives four setup steps without assuming an included charger. Page 3 covers troubleshooting and privacy. Page 4 separates returns from warranty and covers data protection. Every page directs readers to the requested domain. Navy, green and lime are a proposed palette. Confirm trading name, brand, setup and the three amber fields before release. Replace prompts with approved customer instructions and recheck fit.

Run python3 products/services/a5-4532377/build.py from the workspace root with the saved sources, librsvg, Cairo, DejaVu Sans and ImageMagick montage. Checks cover A5 size, folios, URL and rendered text ink boxes at four units per mm. No human visual inspection, print proof, bleed, colour conversion, font embedding or fold validation. Confirm printer specifications and whether outside 4|1 and inside 2|3 are wanted before imposition. Any public release requires independent host review.
""")
print((d/'checks.json').read_text())