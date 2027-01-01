from html.parser import HTMLParser
import json
class Page(HTMLParser):
 def __init__(self,markup):
  super().__init__()
  self.canonical=[]
  self.links=[]
  self.feed(markup)
  self.close()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='link' and 'canonical' in (a.get('rel') or '').lower().split(): self.canonical.append(a.get('href'))
  if tag=='a': self.links.append(a.get('href'))
def check(old,new,project):
 before,after=Page(old),Page(new)
 assert len(before.canonical)==1 and before.canonical[0] and project in before.links
 issues={}
 if after.canonical!=before.canonical: issues['canonical']=[before.canonical,after.canonical]
 if project not in after.links: issues['missing_project']=project
 return issues
if __name__=='__main__':
 results={}
 for town in ['bay','hill']:
  project='/work/'+town+'/'
  old=f'<link rel="canonical" href="https://example.org/{town}/"><a href="{project}">Local project</a>'
  good='<header>Fences</header>'+old
  bad=good.replace('/hill/','/bay/')
  results[town]={'shared_template':check(old,bad,project),'corrected':check(old,good,project)}
 assert results['bay']['shared_template']=={}
 assert set(results['hill']['shared_template'])=={'canonical','missing_project'}
 assert all(not row['corrected'] for row in results.values())
 assert 'canonical' in check(old,good+old,project)
 print(json.dumps(results,indent=2))