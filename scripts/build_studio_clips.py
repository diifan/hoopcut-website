#!/usr/bin/env python3
"""Wire every generated Studio workspace to the single real clips controller.
Run after page generation. Preserve route metadata and unique SEO copy.
"""
import argparse,re
from pathlib import Path
from html.parser import HTMLParser
class Page(HTMLParser):
 def __init__(self,s):super().__init__();self.ids=set();self.feed(s)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('id'):self.ids.add(a['id'])
REQUIRED={'file','import','drop','video','processing','result','tool-hero','editor','seo-content','processing-title','processing-message','processing-progress','processing-percent','download-highlights','download-status','filename','source-info','upload-error','playback-error','replace','back-upload','stage-upload','stage-cut','stage-ready'}
COPIES={
 'INTERACTION PREVIEW':'NATIVE AUTO CLIPPING','INTERACTION DEMO':'AUTO CLIPPING',
 'Interaction demo · Nothing is uploaded. Preview and download use a copy of your original video.':'Upload a video up to 5 minutes (512 MiB). Native processing creates made-basket clips without tracers.',
 'Simulated progress for this interaction preview. No video is uploaded or analyzed.':'Your upload is processed in a queue. Keep this page open to receive your highlights.',
 'Interaction demo: the player shows your original video. Download saves an unchanged copy named “demo-original”. No baskets have been detected or clipped.':'Your made-basket clips are ready to download. No tracers or player filtering are applied. Downloads are available for 24 hours.',
 'This is an interaction demo of upload, automatic basket clipping, preview and local download. Processing is simulated; preview and download use the original recording until the real service is connected.':'Upload a recording up to 5 minutes and 512 MiB. Native analysis finds made baskets and joins clips in game order. If no baskets are found, no highlight is generated.',
 'Preview a saved recording in your browser. Files stay on your device.':'Upload a recording up to 5 minutes to create made-basket highlights.',
 'Interaction preview · files stay on your device':'Native processing · up to 5 minutes'}
SCRIPT=re.compile(r'(/assets/studio/)(?:clipping-workspace|basketball-clips-live|equipment-workspace)\.js(?:\?[^"\'\s>]*)?')
def upgrade(source):
 missing=REQUIRED-Page(source).ids
 if missing:raise ValueError('Studio workspace missing IDs: '+','.join(sorted(missing)))
 source,n=SCRIPT.subn('/assets/studio/clipping-workspace.js?v=native-clips-20261208',source)
 if n!=1:raise ValueError('Expected exactly one Studio controller, found '+str(n))
 for a,b in COPIES.items():source=source.replace(a,b)
 return source

class Fragment(HTMLParser):
 def __init__(self,source,target):
  super().__init__(convert_charrefs=False);self.source=source;self.target=target;self.depth=0;self.start=None;self.end=None
  self.lines=[0]
  for m in re.finditer('\n',source):self.lines.append(m.end())
  self.feed(source)
 def position_index(self):
  line,col=self.getpos();return self.lines[line-1]+col
 def handle_starttag(self,tag,attrs):
  if self.end is not None:return
  if self.start is None:
   if dict(attrs).get('id')!=self.target:return
   self.start=self.position_index()
  if tag not in {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}:self.depth+=1
 def handle_endtag(self,tag):
  if tag in {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}:return
  if self.start is None or self.end is not None:return
  self.depth-=1
  if self.depth==0:self.end=self.source.index('>',self.position_index())+1
 def result(self):
  if self.start is None or self.end is None:raise ValueError('Missing fragment '+self.target)
  return self.source[self.start:self.end]

def add_index_workspace(source,reference):
 if 'tool-hero' in Page(source).ids:return source
 main=Fragment(source,'main');original=main.result();opening=original[:original.index('>')+1];content=original[len(opening):original.rfind('</main>')]
 hero=Fragment(reference,'tool-hero').result().replace('<h1','<h2').replace('</h1>','</h2>')
 editor=Fragment(reference,'editor').result()
 replacement=opening+hero+editor+'<section id="seo-content">'+content+'<a id="back-upload" class="primary" href="#tool-hero">Upload a video ↑</a></section></main>'
 source=source[:main.start]+replacement+source[main.end:]
 if not SCRIPT.search(source):source=source.replace('</head>','<script defer src="/assets/studio/clipping-workspace.js"></script></head>')
 return source

def build(root):
 files=sorted((root/'studio').rglob('*.html'))
 if not files:raise ValueError('No Studio pages')
 reference=(root/'studio/basketball-editor.html').read_text()
 planned=[]
 for p in files:
  try:
   source=p.read_text()
   if 'tool-hero' not in Page(source).ids:source=add_index_workspace(source,reference)
   planned.append((p,upgrade(source)))
  except ValueError as e:raise ValueError(str(p.relative_to(root))+': '+str(e)) from e
 # Validate all pages first; a missing workspace never silently ships as a demo.
 for p,s in planned:p.write_text(s)
 return len(planned)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);args=a.parse_args();print('Studio pages using real clips:',build(args.root))
