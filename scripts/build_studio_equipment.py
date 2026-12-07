#!/usr/bin/env python3
"""Render reviewed equipment records; never generate copy from a keyword alone."""
from pathlib import Path
import json,re,html,hashlib,collections
from html.parser import HTMLParser
import studio_equipment_layout as ui
import equipment_scope as scope
ROOT=Path(__file__).resolve().parents[1]
BASE='https://hoopcut.ai'
DATA=ROOT/'content/studio-equipment'
def esc(s):return html.escape(str(s),quote=True)
def slug(k):return re.sub(r'[^a-z0-9]+','-',k.lower()).strip('-')
def family(k):
 if re.search(r'tripod|mount|gimbal',k):return 'support'
 if re.search(r'ptz',k):return 'ptz'
 if re.search(r'equipment.*basketball|basketball.*equipment',k):return 'playing-kit'
 if re.search(r'wearable|body camera|clip on',k):return 'pov'
 if re.search(r'stream|broadcast',k):return 'broadcast'
 if re.search(r'analysis|analytics|stats|statistics|software|coaching|sportscode|instat|sportsvisio|review app',k):return 'analysis'
 if re.search(r' app|cloud|download|upload|remote|ipad',k):return 'workflow'
 if re.search(r' vs |alternative|competitor',k):return 'comparison'
 if re.search(r'xbot|hudl|veo|spiideo|canon|chameleon|falcon',k):return 'named-system'
 if re.search(r'track|follow|robot|automated|\bai\b',k):return 'tracking'
 return 'camera'
FAMILIES={
 'support':('Supports & mounts','A stable setup. A clearer recording.','A mount or tripod supports the recording; it does not replace a camera or guarantee automatic basketball editing. Match the complete assembly to the manufacturer’s guidance, then save the video produced by the capture device.','Can a mount connect directly to HoopCut?','No. Studio takes a video file from your device. It does not pair with a mount, steer a gimbal or control recording hardware.'),
 'ptz':('PTZ explained','Control the view before you cut the video.','Pan, tilt and zoom describe camera controls. Automatic basketball tracking is a separate capability that needs to be checked for the exact system. Once you have your own saved recording, the editing stage can begin.','Does PTZ mean automatic basketball detection?','No. PTZ specifies camera movement and zoom controls, not the software’s ability to recognise basketball actions or make highlights.'),
 'playing-kit':('Basketball equipment','Playing kit first. Recording kit second.','Start with equipment appropriate to the players and venue: a suitable ball, hoop, playing surface and footwear. Optional filming equipment adds a camera, stable support, power and storage. HoopCut belongs after that recording exists.','Does HoopCut replace basketball training equipment?','No. This page separates playing and filming needs. Studio is a video workflow for a recording you already have, not a source of physical equipment or a training assessment.'),
 'pov':('Personal viewpoints','Know what your perspective leaves out.','Personal-view footage serves a different purpose from a fixed basketball court recording. A moving viewpoint may omit the rim and the possession context needed for basket detection. Use a court-view source for the intended clipping workflow.','Can personal-view footage be treated like a full game view?','No. Wearable recordings may leave out the relevant basketball action. You can test local playback here, but automated compatibility with that viewpoint has not been established.'),
 'broadcast':('Streaming & broadcast','One game. A live audience. A saved source.','The stream is a viewing output; a local recording is the starting point for a later edit. Keep the source available through your own capture workflow. Studio does not ingest a livestream URL or retrieve someone else’s broadcast.','Can I paste a live stream into Studio?','This interface accepts a local video file. It does not capture streams, download broadcasts or connect to streaming accounts.'),
 'analysis':('Coaching & analysis','Keep the evidence behind the insight.','Analysis, statistical reporting and basket clipping are different jobs. Use consistent source footage for coaching review and retain complete possessions when discussing decisions. A made-basket reel alone cannot describe every part of a player’s performance.','Does this clipping workflow produce statistics or a coaching report?','No. The intended tool creates a basketball scoring reel. It does not replace a full analysis platform, validate statistics or evaluate a player.'),
 'workflow':('Apps, exports & controls','Get to a usable file. Then start the edit.','Use the source product’s official application and the access granted to your account. After a permitted recording is saved locally, you can open it in Studio. No credentials or device connection are needed for this preview.','Can HoopCut access my account on another platform?','No. This page does not request credentials, connect external accounts or bypass recording permissions. Save your permitted footage through the original service first.'),
 'comparison':('Comparisons & alternatives','Compare the job each product actually does.','Record the exact models and current requirements before comparing recording systems. Separate camera capture, team analysis and short-form editing; different tools may cover different parts of the same basketball workflow.','Is HoopCut a complete substitute for every camera or team platform?','No. It is a basketball clipping workflow. Capture hardware, broadcasting, team accounts and detailed analysis may still require separate products.'),
 'named-system':('Cameras & recording systems','Your recording system. Your next edit.','Begin with the documentation for the exact model or service you use. Capture and editing are separate stages: retain the original basketball recording, obtain a permitted local file and check playback before planning highlights.','Does this page confirm a direct device integration?','No. The connection described here is a saved video file. Model-specific automatic clipping performance still needs validation with the actual recording and the real service.'),
 'tracking':('Automatic tracking','Follow the play. Preserve its context.','Tracking a player or ball is not the same as detecting made baskets. A moving frame can miss the hoop or supporting action, so check the original game video. The intended clipping service must be validated against the camera’s actual output.','Does automatic camera tracking guarantee usable basket highlights?','No. Tracking and scoring detection solve different problems. Frame movement and missing action can affect the footage, and compatibility needs testing with the real clipping service.'),
 'camera':('Game recording','Capture the game with its next use in mind.','Record enough basketball context to understand a possession, then keep the full source before creating shorter versions. A fixed view with a clear basket is the intended starting point for the clipping workflow; other views need separate validation.','Can this page tell me which camera is universally best?','No single camera fits every venue or recording role. Use the checks in this guide and current product documentation to compare the setup you will actually use.')}
def sources(k):
 if 'hudl' in k:
  url='https://www.hudl.com/products/sportscode' if 'sportscode' in k else 'https://www.hudl.com/products/focus/indoor' if 'focus indoor' in k else 'https://www.hudl.com/'
  refs=[('Hudl — official products and support',url)]
 elif re.search(r'xbot|chameleon|falcon|nt4',k):refs=[('XbotGo — official products and setup guidance','https://xbotgo.com/')]
 elif 'spiideo' in k:refs=[('Spiideo — official product information','https://www.spiideo.com/')]
 elif 'sportsvisio' in k:refs=[('SportsVisio — official product information','https://www.sportsvisio.com/')]
 elif 'canon' in k:refs=[('Canon — official camera documentation','https://www.usa.canon.com/')]
 elif 'veo' in k:refs=[('Veo — official recording systems','https://www.veo.com/')]
 else:refs=[]
 if ' vs veo' in k:refs.append(('Veo — official recording systems','https://www.veo.com/'))
 return refs
DIAGRAM='''<figure class="equipment-diagram panel"><div class="eyebrow">CAPTURE → KEEP → EDIT</div><svg viewBox="0 0 480 230" role="img" aria-label="Recording workflow illustration: camera footage becomes a local video file, then an edit"><g fill="none" stroke="#c5a77c" stroke-width="2"><rect x="30" y="55" width="105" height="74" rx="15"/><circle cx="83" cy="92" r="22"/><path d="M60 129v50m-25 20 25-20 25 20M147 92h43m-10-8 10 8-10 8"/><rect x="205" y="45" width="68" height="95" rx="10"/><path d="m227 73 25 18-25 18ZM287 92h43m-10-8 10 8-10 8"/><rect x="344" y="55" width="105" height="74" rx="15"/><path d="M359 112h75M370 102V85m14 17V73m14 29V80m14 22V70m14 32V89"/></g><g fill="#cdbca0" font-family="Arial" font-size="11" text-anchor="middle"><text x="83" y="222">YOUR CAPTURE SETUP</text><text x="239" y="175">LOCAL VIDEO FILE</text><text x="396" y="175">HOOPCUT STUDIO</text></g></svg><figcaption>Workflow illustration · not a product rendering</figcaption></figure>'''
def related(rows,row):
 rank=sorted((r for r in rows if r['path']!=row['path']),key=lambda r:(r['sport']!=row['sport'],r['family']!=row['family'],-len(set(r['modules'])&set(row['modules'])),r['keyword']))[:6]
 return '<section class="section">'+ui.section_head('KEEP EXPLORING','Related equipment workflows.')+'<div class="related-grid">'+''.join(f'<a href="{r["path"]}"><small>{esc((scope.families(FAMILIES) if r["expanded"] else FAMILIES)[r["family"]][0])}</small><strong>{esc(r["display"])}</strong><span>Read the guide ↗</span></a>' for r in rank)+'</div><a class="all-guides" href="/studio/equipment">Browse all equipment guides →</a></section>'
def display(k):
 out=k[0].upper()+k[1:]
 for a,b in [('xbotgo','XbotGo'),('xbot go','Xbot Go'),('hudl','Hudl'),('veo','Veo'),('spiideo','Spiideo'),('sportsvisio','SportsVisio'),('ptz','PTZ'),('4k','4K'),('ai','AI'),('ipad','iPad'),('sd','SD'),('nt4','NT4'),('chameleon','Chameleon'),('falcon','Falcon'),('sportscode','Sportscode')]:out=re.sub(r'\b'+a+r'\b',b,out,flags=re.I)
 return out

def sanitize_document(doc,row):
 # Use production navigation. The five-type review gallery remains separate.
 prod_header=re.search(r'<header class="site-header">.*?</header>',ui.base).group(0)
 doc=re.sub(r'<header class="site-header">.*?</header>',lambda _:prod_header,doc,flags=re.S)
 doc=doc.replace('/assets/intent-samples/pages.css','/assets/studio/equipment.css').replace('<script defer src="/assets/intent-samples/pages.js"></script>','')
 crumb=f'<nav class="studio-breadcrumb" aria-label="Breadcrumb"><a href="https://hoopcut.ai/">Home</a><span>/</span><a href="/studio">Studio</a><span>/</span><a href="/studio/equipment">Equipment</a><span>/</span><span aria-current="page">{esc(row["display"])}</span></nav>'
 doc=re.sub(r'<nav class="studio-breadcrumb" aria-label="Breadcrumb">.*?</nav>',lambda _:crumb,doc,count=1,flags=re.S)
 doc=doc.replace('<a href="/intent-samples">查看五类设计预览 ↗</a>','<a href="/studio/equipment">Equipment guides →</a>')
 # Match visible breadcrumbs to structured data, with no fictitious review/rating claims.
 schemas=re.findall(r'<script type="application/ld\+json">(.*?)</script>',doc)
 for raw in schemas:
  data=json.loads(raw)
  if data.get('@type')=='BreadcrumbList':
   data['itemListElement']=[{'@type':'ListItem','position':i,'name':n,'item':BASE+u} for i,(n,u) in enumerate([('Home','/'),('Studio','/studio'),('Equipment','/studio/equipment')]+([] if row['path']=='/studio/equipment' else [(row['display'],row['path'])]),1)]
   doc=doc.replace(raw,json.dumps(data))
 return doc

def build():
 source=json.loads((DATA/'source-keywords.json').read_text());expected={r['keyword']:r for r in source if r['equipment_route']=='ready'}
 modules=json.loads((DATA/'modules.json').read_text());rows=[]
 expanded_text=(DATA/'expanded-editorial.tsv').read_text()
 expanded_keys={line.split('|')[0].strip() for line in expanded_text.splitlines() if line.strip()}
 for raw in ((DATA/'editorial.tsv').read_text()+'\n'+expanded_text).splitlines():
  if not raw.strip():continue
  k,h,intro,ids=[part.strip() for part in raw.split('|')];ids=ids.split(',')
  assert k in expected,('Unaudited keyword',k)
  assert len(ids)==3 and len(set(ids))==3 and all(i in modules for i in ids),(k,ids)
  rows.append({'keyword':k,'display':display(k),'path':expected[k]['proposed_path'],'family':scope.page_family(k,family(k)) if k in expanded_keys else family(k),'expanded':k in expanded_keys,'sport':scope.sport(k) if k in expanded_keys else 'Basketball','heading':h,'intro':intro,'modules':ids,'volume':expected[k]['volume']})
 assert {r['keyword'] for r in rows}==set(expected),'Missing editorial records'
 assert len(rows)==len({r['path'] for r in rows})==len({r['intro'] for r in rows}),'Duplicate slug or intro'
 existing=json.loads((ROOT/'content/studio/keyword-copy.json').read_text())
 assert not {r['path'] for r in rows}&{r['path'] for r in existing},'Would overwrite an existing editing keyword'
 old_manifest=ROOT/'production/equipment/pages.json'
 owned={r['path'] for r in json.loads(old_manifest.read_text())} if old_manifest.exists() else {'/studio/xbotgo-chameleon'}
 for row in rows:
  output=ROOT/(row['path'][1:]+'.html')
  assert not output.exists() or row['path'] in owned,('Refusing to overwrite an unowned page',output)
  f=(scope.families(FAMILIES) if row['expanded'] else FAMILIES)[row['family']];selected=[modules[m] for m in row['modules']]
  nav='<nav class="chapter-nav" aria-label="Guide sections"><a href="#capture-guide">The recording workflow</a><a href="#equipment-checks">What to check</a><a href="#file-handoff">Bring your footage</a><a href="#questions">FAQ</a></nav>'
  visual=DIAGRAM
  if row['keyword']=='xbotgo chameleon':visual='<figure class="product-visual"><img src="/assets/studio/equipment/xbotgo.png" alt="XbotGo Chameleon product image" width="480" height="360" loading="lazy"><small>XbotGo Chameleon · manufacturer image</small></figure>'
  content=nav+'<section class="section split" id="capture-guide"><div>'+ui.eye(esc(f[0]).upper())+f'<h2>{esc(row["heading"])}</h2><p>{esc(f[2])}</p><a class="text-link" href="#equipment-checks">Check your setup ↓</a></div>'+visual+'</section>'
  content+='<section class="section" id="equipment-checks">'+ui.section_head('A PRACTICAL RECORDING BRIEF','Three checks for this workflow.','Use your own basketball recording to evaluate the setup.')+ui.cards([(esc(m['title']),esc(m['body'])) for m in selected])+'</section>'
  content+='<section class="section split" id="file-handoff"><div>'+ui.eye('FROM YOUR RECORDING TO STUDIO')+f'<h2>{esc(f[1])}</h2><p>Start with a video you have saved on your device. Choose the file above, follow the simulated processing step, then preview and download. The real basketball clipping service is still to be connected.</p><p class="small-note">This preview does not upload or analyse the video. Download saves an unchanged copy of the original.</p></div><div class="panel"><div class="eyebrow">THE FILE HANDOFF</div><dl class="fact-list"><div><dt>Start with</dt><dd>Your own saved video</dd></div><div><dt>File selection</dt><dd>MP4, MOV or WebM</dd></div><div><dt>Import method</dt><dd>Choose or drag one file</dd></div><div><dt>Preview storage</dt><dd>Stays on your device</dd></div></dl></div></section>'
  if row['expanded'] and row['family']=='commercial':content+=scope.price_panel(esc,scope.references(row['keyword'],sources(row['keyword'])))
  if row['expanded'] and row['family']=='commercial':content=content.replace('<a href="#capture-guide">The recording workflow</a>','<a href="#price-guide">Price &amp; total cost</a>')
  content+=ui.faq([(f[3],f[4]),('What is the first check for this recording workflow?',selected[0]['body']),('Will this preview create a real highlight reel?','Processing is simulated. Preview and download use your original video until the real clipping service is connected. The current interface demonstrates the intended upload, processing, preview and local-download flow.')])
  refs=scope.references(row['keyword'],sources(row['keyword'])) if row['expanded'] else sources(row['keyword'])
  if refs:content+=ui.sources(refs)
  else:content+='<p class="source-link">Use the official documentation for your exact equipment model when checking specifications. This guide provides a recording workflow, not a measured product review.</p>'
  content+=related(rows,row)
  title=row['display']+(' — Sports Recording & Editing Guide | HoopCut' if row['expanded'] else ' — Basketball Recording & Editing Guide | HoopCut')
  p={'kind':'equipment','keyword':row['keyword'],'path':row['path'],'title':title,'description':row['intro']}
  hero_title='Shot with XbotGo Chameleon.<br><span class="accent">Cut with HoopCut.</span>' if row['keyword']=='xbotgo chameleon' else esc(row['display'])
  body=ui.tool(p,'HOOPCUT STUDIO / '+f[0].upper(),'Bring your recording. <br>Make the next move.',(hero_title,esc(row['intro'])),['Your recording','A local video file','Preview & download'],content)
  body=sanitize_document(body,row).replace('href="#guide"','href="#capture-guide"')
  body=body.replace('<strong>Keep the action visible.</strong> Check that the hoop and scoring action stay in frame.','<strong>Keep the action visible.</strong> Use a clear basketball recording with the basket in frame.')
  if row['expanded']:
   # Replace only task-specific UI text, never other pages' URLs or keyword labels.
   body=scope.adapt_workspace(body,row['sport'])
   body=body.replace('Use your own basketball recording to evaluate the setup.','Use your own match or practice recording to evaluate the setup.').replace('The real basketball clipping service is still to be connected.','A real sport-specific clipping service is still to be connected.')
   if row['family']=='commercial':body=body.replace('</head>','<script defer src="/assets/studio/equipment-cost.js"></script></head>').replace('href="#capture-guide" class="how-link"','href="#price-guide" class="how-link"')
  output.write_text(body)
  row.update(title=title,description=row['intro'],sources=refs)
 # A crawlable, grouped directory; client search is an enhancement, not the only way to reach pages.
 groups=collections.defaultdict(list)
 for row in rows:groups[row['family']].append(row)
 body='<section class="hub-intro">'+ui.eye('HOOPCUT STUDIO / EQUIPMENT GUIDES')+'<h1>Your camera.<br><span class="accent">Your next highlight.</span></h1><p>Find a recording workflow for your sport, camera, tracking system, support or video software. Compare equipment, brands and the cost of a complete setup. Start with the guide that matches the job you need to do.</p><label for="equipment-search">Search equipment &amp; workflows</label><input type="search" id="equipment-search" placeholder="Try XbotGo, tripod, tracking or analysis" autocomplete="off" aria-controls="equipment-groups"><p id="equipment-count" role="status">'+str(len(rows))+' equipment guides</p></section><div id="equipment-groups">'
 sports=sorted({r['sport'] for r in rows})
 filters='<div class="equipment-filter-row"><label for="equipment-sport">Sport <select id="equipment-sport"><option value="">All sports &amp; workflows</option>'+''.join(f'<option value="{esc(sport)}">{esc(sport)}</option>' for sport in sports)+'</select></label><label for="equipment-family">Guide type <select id="equipment-family"><option value="">All guide types</option>'+''.join(f'<option value="{esc(group)}">{esc(scope.families(FAMILIES)[group][0])}</option>' for group in groups)+'</select></label></div>'
 body=body.replace('<p id="equipment-count"',filters+'<p id="equipment-count"')
 for group,items in groups.items():
  body+=f'<section class="hub-group"><h2>{esc((scope.families(FAMILIES).get(group) or FAMILIES[group])[0])}<small>{len(items)}</small></h2><div class="hub-grid">'
  for row in sorted(items,key=lambda r:r['keyword']):body+=f'<a class="hub-item" href="{row["path"]}" data-keyword="{esc(row["keyword"])}" data-sport="{esc(row["sport"])}" data-family="{esc(row["family"])}"><b>{esc(row["display"])}</b><span>{esc(row["heading"])}</span></a>'
  body+='</div></section>'
 body+='</div>'
 hp={'kind':'equipment','keyword':'Equipment guides','path':'/studio/equipment','title':'Sports Camera, Equipment & Pricing Guides | HoopCut Studio','description':'Explore sports equipment, camera, brand and pricing guides. Prepare your own match or practice footage for HoopCut Studio.'}
 doc=sanitize_document(ui.doc(hp,body),{'display':'Equipment guides','path':'/studio/equipment'})
 doc=doc.replace('<script defer src="/assets/studio/clipping-workspace.js"></script>','').replace('</head>','<script defer src="/assets/studio/equipment-directory.js"></script></head>')
 doc=doc.replace('<a href="/studio/equipment">Equipment</a><span>/</span><span aria-current="page">Equipment guides</span>','<span aria-current="page">Equipment guides</span>')
 (ROOT/'studio/equipment.html').write_text(doc)
 # Add one stable discovery link to the existing Studio directory without changing its 107 guide records.
 hub=ROOT/'studio/index.html';original=hub.read_text();marker='id="equipment-discovery"'
 if True:
  link=f'<aside id="equipment-discovery" class="hub-intro"><h2>Recording with your own equipment?</h2><p>{len(rows)} guides for equipment, pricing, recording and editing.</p><a class="all-guides" href="/studio/equipment">Explore camera &amp; equipment guides →</a></aside>'
  original=re.sub(r'<aside id="equipment-discovery".*?</aside>','',original,flags=re.S)
  hub.write_text(original.replace('</main>',link+'</main>'))
 old_manifest.parent.mkdir(parents=True,exist_ok=True);old_manifest.write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 print(f'Built {len(rows)} equipment keyword pages + directory; all original keyword pages preserved.')
 return rows
if __name__=='__main__':build()
