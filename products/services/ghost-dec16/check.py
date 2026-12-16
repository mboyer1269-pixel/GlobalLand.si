"""Compare two trusted, small UTF-8 HTML fragments offline. Autonomous AI by GlobalLand."""
from html.parser import HTMLParser
import json,sys
class Quotes(HTMLParser):
 def __init__(self):
  super().__init__()
  self.rows=[]
  self.parts=None
 def handle_starttag(self,t,attrs):
  if t in ('script','style','template','textarea'): raise ValueError('unsupported content')
  if t=='blockquote':
   if self.parts is not None: raise ValueError('nested quote')
   self.parts=['']
  if self.parts is not None:
   if t=='br': self.parts.append('')
   elif t in ('p','div'): self.parts[-1]+=' '
 def handle_endtag(self,t):
  if t=='blockquote':
   if self.parts is None: raise ValueError('unexpected end')
   self.rows.append(tuple(' '.join(x.split()) for x in self.parts))
   self.parts=None
  elif self.parts is not None and t in ('p','div'): self.parts[-1]+=' '
 def handle_data(self,data):
  if self.parts is not None: self.parts[-1]+=data
def scan(html):
 q=Quotes()
 q.feed(html)
 q.close()
 if q.parts is not None: raise ValueError('unclosed quote')
 return q.rows
def compare(before,after):
 a,b=map(scan,(before,after))
 if not a or len(a)!=len(b): return dict(status='HOLD',counts=[len(a),len(b)])
 changes=[]
 for i,(x,y) in enumerate(zip(a,b),1):
  if x!=y: changes.append(dict(position=i,reason='became empty' if any(x) and not any(y) else 'text or breaks changed',breaks=[len(x)-1,len(y)-1]))
 return dict(status='REVIEW' if changes else 'MATCH',changes=changes)
if __name__=='__main__':
 try:
  if len(sys.argv)!=3: raise ValueError()
  with open(sys.argv[1],encoding='utf8') as a,open(sys.argv[2],encoding='utf8') as b: result=compare(a.read(),b.read())
 except (OSError,ValueError,AssertionError): result=dict(status='HOLD')
 print(json.dumps(result))
 sys.exit(dict(MATCH=0,REVIEW=1,HOLD=2)[result['status']])
