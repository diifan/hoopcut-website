"""Apply the owner's equipment scope to the local keyword pipeline; never publish."""
from pathlib import Path
import csv,json,collections,shutil
ROOT=Path(__file__).resolve().parents[1];PROJECT=ROOT.parent
source=PROJECT/'seo/keywords/clusters/2026-12-03/keywords-classified.csv'
out=PROJECT/'seo/keywords/clusters/2026-12-07-equipment-scope';out.mkdir(parents=True,exist_ok=True)
audit=json.loads((ROOT/'content/studio-equipment/source-keywords.json').read_text());by={r['keyword']:r for r in audit}
with source.open(encoding='utf-8-sig',newline='') as f:reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
extras=['owner_scope_version','owner_scope_group','owner_scope_reason','owner_scope_path','owner_scope_state']
labels={'product':'运动产品器材相关','knowledge':'篮球及运动专业知识相关','event':'赛事相关','entity':'球队球员博主相关'}
changed=0
for row in rows:
 row.update({x:'' for x in extras})
 if row['keyword'] not in by:continue
 changed+=1;r=by[row['keyword']];group=r['target_group']
 row.update(owner_scope_version='equipment-all-sports-20261207',owner_scope_group=group,owner_scope_reason=r['equipment_reason'],owner_scope_path=r['proposed_path'],owner_scope_state='local_preview_generated' if group=='product' else 'do_not_generate' if group=='excluded' else 'needs_content_research')
 if group in labels:
  row['intent_id']=group;row['intent_category']=labels[group]
  if group=='knowledge':row.update(sub_intent='rules_or_explanation',suggested_page_type='knowledge_guide')
  elif group=='event':row.update(sub_intent='watch_or_attend',suggested_page_type='event_viewing_guide')
  elif group=='entity':row.update(sub_intent='entity_information',suggested_page_type='verified_entity_profile')
 row['routing_status']=row['owner_scope_state'];row['generation_allowed']='true' if group=='product' else 'false'
 row['needs_review']='false' if group=='product' else 'true'
assert changed==829 and len(rows)==143729
with (out/'keywords-classified.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields+extras);w.writeheader();w.writerows(rows)
for group in ['product','knowledge','entity','event','excluded','review']:
 selected=[r for r in rows if r['owner_scope_group']==group]
 with (out/(group+'-from-equipment.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields+extras);w.writeheader();w.writerows(selected)
summary={'source_total':len(rows),'owner_audited':changed,'equipment_scope_groups':dict(collections.Counter(r['target_group'] for r in audit)),'knowledge_reassigned':31,'publication':'local previews only; no deployment or GSC submission','one_keyword_one_page':True}
(out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
# Durable override map is also used by the routing script on later classification runs.
(out/'owner-overrides.json').write_text(json.dumps(by,ensure_ascii=False,indent=2))
p=PROJECT/'seo/agent/intent-routing.json';cfg=json.loads(p.read_text());archive=PROJECT/'seo/agent/archive/2026-12-07-before-all-sports-equipment';archive.mkdir(parents=True,exist_ok=True)
if not (archive/p.name).exists():shutil.copyfile(p,archive/p.name)
cfg.update(version=max(6,cfg.get('version',0)),updated='2026-12-07',latest_classification=str((out/'keywords-classified.csv').relative_to(PROJECT)),owner_keyword_scope_overrides=str((out/'owner-overrides.json').relative_to(PROJECT)))
cfg['categories']['product'].update(label='运动产品器材相关',proposed_url_prefix='/studio',sport_scope='all_sports',include_brand_queries=True,include_pricing_queries=True,owner_page_variant='record_with_device_edit_with_hoopcut')
cfg['gates'].update(one_keyword_one_page=True,non_basketball_product='allowed_by_owner_2026-12-07',pricing_queries='allowed; verify official prices or show clearly labelled user-entered estimates, never fabricate offers')
cfg['runtime_status']='555 equipment keyword previews generated locally; 31 rules terms reassigned to knowledge. Tool processing remains a disclosed local demo; this update does not authorize deployment.'
p.write_text(json.dumps(cfg,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
