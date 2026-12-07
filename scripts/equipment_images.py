"""Reviewed local photographs; never synthesize a product picture from a keyword."""
import json,re,html,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
IMAGES=json.loads((ROOT/'content/studio-equipment/images.json').read_text())
def product_image(row):
 k=row['keyword'];family=row['family']
 if re.search(r'govision|nbd digital|bt volleyball|megalodon|drone|lacrosse equipment news',k):return None
 if 'helmet camera' in k:return 'pov'
 if family=='broadcast' and re.search(r'software|platform',k):return None
 # These named products need their own verified imagery, not a different model's photo.
 if re.search(r'veo go|veo (?:cam(?:era)? )?2\b|xbot.*air|hudl.*(?:sideline|titan|wimu|ticket|fastdraw|fast draw|fastmodel|playbook|instat|in stat|wyscout|outdoor|production truck|remote|end ?zone|volleymetrics)',k):return None
 if re.search(r'balltime',k):return 'balltime'
 if 'sportscode' in k:return 'sportscode'
 if 'hudl' in k:
  if re.search(r'tripod|mount',k):return 'manfrotto'
  if re.search(r'flex|portable|soccer camera|baseball camera',k):return 'hudl-flex'
  if re.search(r'focus|camera|\bcam\b',k):return 'hudl-indoor'
  # General Hudl software queries do not identify Sportscode, so do not substitute it.
  return None
 if re.search(r'xbot|chameleon|falcon',k):
  if re.search(r'tripod|nt4',k):return 'xbotgo-tripod'
  if 'falcon' in k:return 'xbotgo-falcon'
  return 'chameleon'
 if 'veo' in k:return 'veo'
 if 'trace' in k:return 'trace'
 if 'spiideo' in k:return 'spiideo'
 if 'pixellot' in k:return 'pixellot'
 if re.search(r'game ?changer|sportsvisio|baller cam',k):return None
 if family=='playing-kit':
  if 'hockey' in k and not re.search('skate|shoe',k):return 'hockey-kit'
  if 'skate' in k:return 'skates'
  if 'shoe' in k:return 'shoes' if 'tennis' in k else None
  if 'soccer' in k:return 'soccer-kit'
  return 'basketball-kit'
 if family=='support':return 'manfrotto'
 if family=='pov':return 'pov'
 if family=='ptz':return 'ptz'
 if family in ('analysis','workflow'):
  return 'balltime' if row['sport']=='Volleyball' else None
 if row['sport']=='Soccer':return 'xbotgo-field'
 if family=='tracking':return 'xbotgo-falcon'
 return 'camera'
MATCH_IMAGES={
 'Basketball':'match-basketball','American football':'match-football',
 'Soccer':'match-soccer','Volleyball':'match-volleyball','Ice hockey':'match-hockey',
 'Baseball':'match-baseball','Wrestling':'match-wrestling','Lacrosse':'match-lacrosse',
 'Softball':'match-softball','Pickleball':'match-pickleball','Tennis':'match-tennis'}
def choose(row):
 key=product_image(row)
 if key:return key
 sport=row['sport']
 if sport=='All sports':
  # A stable selection of actual game scenes for queries with no named sport.
  options=['match-basketball','match-soccer','match-football','match-volleyball']
  return options[int(hashlib.sha256(row['keyword'].encode()).hexdigest()[:8],16)%len(options)]
 assert sport in MATCH_IMAGES,('Missing sport photograph',sport,row['keyword'])
 return MATCH_IMAGES[sport]
def render(row):
 key=choose(row)
 a=IMAGES[key];e=lambda s:html.escape(str(s),quote=True)
 assert 'error' not in a,(key,a)
 credit=e(a['credit'])
 if a.get('license_url'):credit+=f' · <a href="{e(a["license_url"])}" target="_blank" rel="noopener noreferrer">{e(a["license"])}</a>'
 style='match' if key.startswith('match-') else 'scene' if key in ['xbotgo-field','veo','hockey-kit','soccer-kit','pixellot'] else 'product'
 return f'''<figure class="equipment-photo equipment-photo--{style}"><div class="equipment-photo-stage"><img src="{e(a['path'])}" alt="{e(a['label'])}" width="{a['width']}" height="{a['height']}" loading="lazy" decoding="async"></div><figcaption><span>{e(a['label'])}</span><a href="{e(a['source_page'])}" target="_blank" rel="noopener noreferrer">Image source ↗</a></figcaption><small class="equipment-photo-credit">{credit}</small></figure>'''
