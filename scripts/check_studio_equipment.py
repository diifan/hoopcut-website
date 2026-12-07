from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json,re,xml.etree.ElementTree as ET,concurrent.futures,urllib.request,argparse
ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self,s):super().__init__();self.ids=[];self.refs=[];self.robots=[];self.canonical=[];self.h1=0;self.feed(s)
 def handle_starttag(self,t,a):
  a=dict(a)
  if 'id' in a:self.ids.append(a['id'])
  if t=='h1':self.h1+=1
  if t=='meta' and a.get('name')=='robots':self.robots.append(a.get('content'))
  if t=='link' and a.get('rel')=='canonical':self.canonical.append(a.get('href'))
  if t in ['a','script','img','link']:
   v=a.get('src') or a.get('href')
   if v:self.refs.append(v)
def check(base=None):
 rows=json.loads((ROOT/'production/equipment/pages.json').read_text());urls={x.text for x in ET.parse(ROOT/'sitemap.xml').findall('.//{*}loc')};paths=[r['path'] for r in rows]+['/studio/equipment']
 for path in paths:
  s=(ROOT/(path[1:]+'.html')).read_text();p=Page(s)
  assert p.h1==1 and len(p.ids)==len(set(p.ids)),path
  assert p.canonical==['https://hoopcut.ai'+path],path
  assert p.robots and all('noindex' not in r and 'nofollow' not in r for r in p.robots),path
  assert 'https://hoopcut.ai'+path in urls,path
  assert '/intent-samples' not in s and '/hoopcut-wiki' not in s,path
  for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s):
   d=json.loads(raw)
   if d.get('@type')=='BreadcrumbList':
    items=d['itemListElement'];assert len({i['item'] for i in items})==len(items),(path,items)
  for ref in p.refs:
   if ref.startswith('#'):assert ref[1:] in p.ids,(path,ref)
   if ref.startswith('/'):
    file=ROOT/urlsplit(ref).path.lstrip('/');assert file.exists() or file.with_suffix('.html').exists(),(path,ref)
  if path!='/studio/equipment':
   assert 'Interaction demo' in s and 'unchanged copy' in s,path
  dist=ROOT/'dist'/(path[1:]+'.html')
  if (ROOT/'dist').exists():assert dist.exists(),('Not in build',path)
 hub=(ROOT/'studio/equipment.html').read_text();assert all('href="'+r['path']+'"' in hub for r in rows)
 assert 'href="/studio/equipment"' in (ROOT/'studio/index.html').read_text()
 source=json.loads((ROOT/'content/studio-equipment/source-keywords.json').read_text());assert len(source)==829
 assert {r['keyword'] for r in rows}=={r['keyword'] for r in source if r['equipment_route']=='ready'}
 original=json.loads((ROOT/'content/studio/keyword-copy.json').read_text());assert not {r['path'] for r in original}&set(paths)
 assert all('https://hoopcut.ai'+r['path'] in urls for r in original)
 withdrawn=json.loads((ROOT/'content/shot-tracer/withdrawn-slugs.json').read_text());assert not any('https://hoopcut.ai/shot-tracer/'+slug in urls for slug in withdrawn)
 statuses=[]
 if base:
  def get(path):
   with urllib.request.urlopen(base+path,timeout=20) as res:assert res.status==200;return {'path':path,'status':res.status}
  with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:statuses=list(pool.map(get,paths))
 report={'keyword_pages':len(rows),'directory_pages':1,'sitemap_urls':len(urls),'studio_urls':sum('/studio' in u for u in urls),'original_keyword_pages_preserved':len(original),'withdrawn_urls_reintroduced':0,'audit_rows':len(source),'deferred_keywords':sum(r['equipment_route']!='ready' for r in source),'http_checks':statuses}
 (ROOT/'production/equipment/validation.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items() if k!='http_checks'},indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base');a=p.parse_args();check(a.base)
