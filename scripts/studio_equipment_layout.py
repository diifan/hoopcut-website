"""Shared Studio layout for equipment guides, derived from the approved sample."""
from pathlib import Path
import re,json,html
R=Path(__file__).resolve().parents[1]
# Equipment pages use the approved demo DOM; the live basketball editor evolves independently.
base=(R/'content/studio-equipment/workspace-base.html').read_text()
def header(active=''):
 return '<a class="skip" href="#main">Skip to content</a>'+re.search(r'<header class="site-header">.*?</header>',base).group(0)

def eye(s):return f'<div class="eyebrow">{s}</div>'

def section_head(label,title,desc=''):return '<div class="section-head"><div>'+eye(label)+f'<h2>{title}</h2></div>'+ (f'<p>{desc}</p>' if desc else '')+'</div>'

def cards(items):return '<div class="trio">'+''.join(f'<article class="panel"><span class="number">0{i}</span><h3>{h}</h3><p>{p}</p></article>' for i,(h,p) in enumerate(items,1))+'</div>'

def faq(items):return '<section class="section" id="questions">'+section_head('A LITTLE MORE CONTEXT','Good questions. Clear answers.')+'<div class="faq-list">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items)+'</div></section>'

def sources(items):return '<div class="sources" id="sources">Sources &amp; further reading<br>'+''.join(f'<a href="{html.escape(u)}" target="_blank" rel="noopener noreferrer">{name} ↗</a>' for name,u in items)+'</div>'

def head(p):
 schema={'@context':'https://schema.org','@type':'Article' if p['kind'] in ['knowledge','wiki'] else 'WebPage','name':p['title'].split('|')[0].strip(),'description':p['description'],'url':'https://hoopcut.ai'+p['path']}
 if schema['@type']=='Article':schema.update(headline=schema['name'],author={'@type':'Organization','name':'HoopCut'})
 crumbs={'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':'https://hoopcut.ai/'},{'@type':'ListItem','position':2,'name':p['keyword'],'item':'https://hoopcut.ai'+p['path']}]}
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="index,follow"><title>{html.escape(p['title'])}</title><meta name="description" content="{html.escape(p['description'])}"><link rel="canonical" href="https://hoopcut.ai{p['path']}"><meta property="og:title" content="{html.escape(p['title'])}"><meta property="og:description" content="{html.escape(p['description'])}"><meta property="og:url" content="https://hoopcut.ai{p['path']}"><link rel="icon" href="/assets/optimized/favicon.438dce7a983a.png"><link rel="stylesheet" href="/assets/studio/clipping-workspace.css"><link rel="stylesheet" href="/assets/studio/studio-pages.css"><link rel="stylesheet" href="/assets/intent-samples/pages.css"><script defer src="/assets/intent-samples/pages.js"></script><script type="application/ld+json">{json.dumps(schema)}</script><script type="application/ld+json">{json.dumps(crumbs)}</script>'''+('<script defer src="/assets/studio/clipping-workspace.js"></script>' if p['kind'] in ['equipment','recruiting'] else '')+'</head><body class="intent-page">'

def doc(p,body):
 active='studio' if p['kind'] in ['equipment','recruiting'] else p['kind']
 category={'studio':'Studio','knowledge':'The notebook','wiki':'HoopCut Wiki','event':'Games'}[active]
 category_crumb = '<a href="/studio">Studio</a>' if active=='studio' else ('<a href="https://hoopcut.ai/blog">The notebook</a>' if active=='knowledge' else f'<span>{category}</span>')
 return head(p)+header(active)+f'<main id="main"><nav class="studio-breadcrumb" aria-label="Breadcrumb"><a href="https://hoopcut.ai/">Home</a><span>/</span>{category_crumb}<span>/</span><span aria-current="page">{html.escape(p["keyword"])}</span></nav>'+body+'<footer class="page-foot"><span>HoopCut <i>/</i> Built for your game.</span><span>Less editing. More basketball.</span><a href="/intent-samples">查看五类设计预览 ↗</a></footer></main></body></html>'

def tool(p,hero,title,subtitle,tags,body):
 # Preserve the actual production upload, progress, preview and local download DOM.
 workspace=base[base.index('<section aria-label="Import video"'):base.index('<section aria-label="Basketball editing guide"')]
 workspace=workspace.replace('Bring the game. <br/>We’ll keep it in focus.',title)
 workspace=workspace.replace('START WITH YOUR VIDEO','YOUR GAME FILM STARTS HERE')
 if p['kind']=='equipment':workspace=workspace.replace('<strong>Keep the camera steady.</strong> Use a fixed-camera recording with a clear view of the court.','<strong>Keep the action visible.</strong> Check that the hoop and scoring action stay in frame.')
 h=f'<div class="tool-hero" id="tool-hero"><div class="workspace-heading"><div class="hero-copy">{eye(hero)}<h1>{subtitle[0]}</h1><p class="hero-subtitle">{subtitle[1]}</p><div class="hero-tags">'+''.join(f'<span>{t}</span>' for t in tags)+'</div><a class="how-link" href="#guide">Explore the guide ↓</a></div></div>'
 end='<div class="bottom-cta"><div><h2>Ready to bring your game?</h2><p>Start with a video saved on your device.</p></div><a class="primary" href="#tool-hero" id="back-upload">Choose your video ↑</a></div>'
 return doc(p,h+workspace+'<div id="seo-content">'+body+end+'</div>')
