"""Owner-approved all-sports equipment scope; facts and UI capability remain distinct."""
import re,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PRICE=re.compile(r'price|pricing|cost|subscription|discount|coupon|promo|for sale|\bbuy\b|free trial|pay for')
def sport(k):
 for pattern,label in [(r'field hockey','Field hockey'),(r'balltime|volleymetrics|volleyball','Volleyball'),(r'pickleball','Pickleball'),(r'baseball|game ?changer','Baseball'),(r'softball','Softball'),(r'basketball|\baau\b|fastdraw|fast draw','Basketball'),(r'soccer|trace|wyscout','Soccer'),(r'rugby','Rugby'),(r'football|end ?zone|sideline','American football'),(r'hockey','Ice hockey'),(r'skate','Ice skating'),(r'tennis','Tennis'),(r'cricket','Cricket'),(r'skiing','Skiing'),(r'lacrosse|lax hudl','Lacrosse'),(r'wrestling','Wrestling')]:
  if re.search(pattern,k):return label
 return 'All sports'
def page_family(k,fallback):
 if PRICE.search(k):return 'commercial'
 if re.search(r'clean|washing|skate.*shoe|shoe size|softball shoes|tennis shoes|training equipment|team basketballs',k):return 'playing-kit'
 return fallback
SOURCE_LINKS={
 'hudl':('Hudl — official products, plans and sales','https://www.hudl.com/'),
 'xbotgo':('XbotGo — current official products and offers','https://xbotgo.com/'),
 'veo':('Veo — official plans and pricing','https://www.veo.com/pricing'),
 'trace':('Trace — official soccer camera and plans','https://traceup.com/pricing'),
 'balltime':('Hudl — current AI volleyball offering (Balltime destination)','https://www.hudl.com/products/assist/volleyball/ai'),
 'pixellot':('Pixellot — official products and sales','https://www.pixellot.tv/'),
 'gamechanger':('GameChanger — official product information','https://gc.com/'),
 'academy':('Academy Sports — official store','https://www.academy.com/')}
def references(k,existing):
 refs=[]
 for pattern,key in [(r'balltime','balltime'),(r'xbot|chameleon','xbotgo'),(r'veo','veo'),(r'trace','trace'),(r'hudl','hudl'),(r'pixellot','pixellot'),(r'game ?changer','gamechanger'),(r'academy sports','academy')]:
  if re.search(pattern,k):refs.append(SOURCE_LINKS[key])
 return list(dict.fromkeys(refs or existing))
GENERIC_FAMILIES={
 'commercial':('Prices, plans & buying','Understand the cost. Keep the recording workflow clear.','Use current official information for the exact model, bundle, region and service term. The cost estimator below uses figures you enter; it does not fetch a live price or validate a discount. Recording and editing remain separate stages of the sports-video workflow.','Are the numbers here a live provider quote?','No. This page links to the official provider and offers a calculator for your own quoted amounts. It does not invent a current price, coupon, release date or subscription entitlement.'),
 'playing-kit':('Playing equipment & care','Choose and care for the kit. Then record the practice.','Playing equipment, maintenance and recording equipment have different roles. Answer the product question first using the exact model guidance, then use your own practice or match footage if you want to prepare a video. A clipping workflow does not replace fitting or equipment care.','Can video editing verify equipment fit or safety?','No. Use the product manufacturer, relevant rules and appropriate fitting or care guidance for those decisions. Studio works with a video file and does not evaluate physical equipment.')}
def families(original):
 d=dict(original)
 for key,value in d.items():
  if key in GENERIC_FAMILIES:continue
  title,heading,*_=value
  d[key]=(title,heading,'Start with the exact equipment or service used for your sport. Keep the complete match or practice recording and use the provider’s official options to obtain a permitted local file. The editing handoff starts after that file exists; it is separate from product setup, viewing access and statistical analysis.','Does this page confirm automatic editing support for this sport?','No. The current interface is a local interaction preview. It does not upload, detect sport-specific actions or render an edited reel. Source files are previewed and downloaded unchanged until a real service is connected and validated.')
 d.update(GENERIC_FAMILIES);return d

def price_panel(esc,refs):
 official=''.join(f'<a class="text-link" href="{esc(u)}" target="_blank" rel="noopener noreferrer">{esc(t)} ↗</a>' for t,u in refs)
 return '''<section class="section equipment-price" id="price-guide"><div class="section-head"><div><div class="eyebrow">BEFORE YOU COMPARE THE TOTAL</div><h2>One setup. The complete cost.</h2></div><p>Enter your current official quote. Keep every amount in the same currency.</p></div><div class="split"><div><div class="panel"><div class="eyebrow">CURRENT PRICE &amp; OFFER</div><h3>Check the provider's current terms.</h3><p>No live price or valid coupon has been verified for this page. Use the official offer for your model, region and billing period.</p>'''+official+'''</div><p class="small-note">This estimator is independent of the provider. It performs arithmetic on your inputs; it does not convert currencies, calculate tax or confirm product availability.</p></div><form class="panel cost-form" id="cost-form"><div class="cost-fields"><label for="cost-hardware">Hardware / upfront quote<input id="cost-hardware" type="number" min="0" step="0.01" inputmode="decimal" placeholder="Enter amount" required></label><label for="cost-monthly">Monthly service equivalent<input id="cost-monthly" type="number" min="0" step="0.01" inputmode="decimal" placeholder="Enter 0 if none" required></label><label for="cost-extra">Required accessories<input id="cost-extra" type="number" min="0" step="0.01" inputmode="decimal" value="0" required></label><label for="cost-months">Period in months<input id="cost-months" type="number" min="1" max="120" step="1" inputmode="numeric" value="12" required></label><label for="cost-currency">Quote currency<select id="cost-currency"><option value="USD">USD</option><option value="EUR">EUR</option><option value="GBP">GBP</option></select></label></div><div class="cost-result"><span>ESTIMATED TOTAL</span><output id="cost-output" aria-live="polite">Enter your quote</output><p id="cost-explanation" role="status">Upfront + accessories + monthly service × months.</p></div></form></div></section>'''

def adapt_workspace(body,sport_name):
 label='sports' if sport_name=='All sports' else sport_name.lower()
 replacements={
  '/assets/studio/clipping-workspace.js':'/assets/studio/equipment-workspace.js',
  'Drag your basketball video here':f'Drag your {label} video here',
  'Auto-clip baskets':'Find highlights',
  'All made baskets · in game order':'Your recording · preview workflow',
  'ALL YOUR BUCKETS. ONE VIDEO.':'YOUR GAME. YOUR NEXT EDIT.',
  'Your made baskets, brought together in one highlight video.':'Preview the simple path from a recording to a saved file.',
  'No baskets have been detected or clipped.':'No sport-specific actions have been detected or clipped.',
  '<strong>Keep the action visible.</strong> Use a clear basketball recording with the basket in frame.':'<strong>Keep the action visible.</strong> Use your own clear, complete sports recording.'}
 for a,b in replacements.items():body=body.replace(a,b)
 return body.replace('<body class="intent-page">','<body class="intent-page" data-equipment-sport="'+sport_name+'">')
