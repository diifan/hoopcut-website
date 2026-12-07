# All-sports Studio equipment pages — 2026-12-07

Owner scope supersedes the earlier basketball-only exclusion: all sports equipment, brands, prices, buying and product-related queries use individual Studio pages. Basketball rules move to the knowledge/blog group. Official login/support navigation, employment, entity/event lookups and unresolved identities remain separately routed.

## Current result

- 555 individual keyword pages (266 earlier + 289 added); one `/studio/equipment` directory.
- All 829 source keywords accounted for: 555 product, 31 knowledge, 13 event research, 10 entity research, 165 excluded navigation/company, 55 unresolved review.
- No synonym merging. A colliding punctuation variant receives a stable suffix (`hudl.instat` is `/studio/hudl-instat-0d9790d`); previously generated paths are preserved.
- Preview: http://127.0.0.1:8859/studio/equipment . Run `python3 scripts/preview_equipment.py --port 8859` if needed.
- Local branch: `feat/studio-equipment-20261207`. This batch is not deployed or submitted to GSC.

## Content and UI

The approved Studio layout, large upload card and local preview/download flow are retained. New guides have separately authored angles and intros in `expanded-editorial.tsv`, with explicitly chosen sport/product guidance modules. Modules are shared where guidance genuinely applies; these pages are not 555 independently tested hardware reviews. `editorial.tsv` retains the earlier 266 records.

Sport-specific guidance covers soccer, volleyball, baseball, American football, hockey, rugby, tennis, pickleball and other equipment contexts. Product pages include brand workflows, care/fit topics and commercial queries. The directory filters by keyword, sport and guide type. New multi-sport UI uses `equipment-workspace.js`, avoiding basketball-specific progress labels; the original Studio script is unchanged.

Commercial pages link to official provider information and include a user-input total-cost calculator. No live price or coupon is presented as verified. Hardware/upfront, accessories, monthly equivalent and duration are entered by the user; no currency conversion or automatic tax estimate is claimed. Provider pages were checked; XbotGo's product endpoint returned 429, so no numeric price was inferred. Balltime's official redirect to Hudl's AI volleyball page was verified.

The tool remains an explicit interaction demo: processing is simulated, video stays local, preview/download contain the unchanged source. Inclusion in a sport's guide does not establish automatic highlight-detection compatibility. No account integration, stream downloader or backend is added.

## Classification pipeline

`content/studio-equipment/source-keywords.json` contains the complete 829-row scope. `keyword-audit.csv` is the reviewable ledger. `scripts/export_equipment_classification.py` updates only these keywords in a new full-size classification snapshot, preserving all 143,729 keyword identities and existing publication states.

Parent-project outputs: `seo/keywords/clusters/2026-12-07-equipment-scope/`. The 31 rules queries are actually reassigned to knowledge; separate product/knowledge/entity/event/excluded/review CSVs are provided. The agent routing config points to the new snapshot. The mapping script consumes the explicit owner overrides, so other-sport and pricing product queries are no longer blocked by the old basketball-only gate. Actual web clipping capability remains marked false. Prior pipeline configuration and mapping source are archived before mutation.

## Build and verification

`npm run build` renders all equipment pages before the Studio indexing pass. Expected sitemap: 15,199 URLs; 664 Studio URLs = previous 108 + 555 keyword pages + directory. All new pages use index,follow and self-canonicals. Existing 107 editing keyword pages remain; previously withdrawn Tracer URLs are absent.

Validation: all 556 equipment routes HTTP 200, local links/anchors, IDs/headings, structured breadcrumbs, sitemap membership and dist output. Browser QA: 12 pages × 3 widths (1440/768/390), combined directory filters, cost-input edge cases, and three full upload/preview/download/reset flows with byte-identical original downloads. Prior mapping tests plus owner-scope regressions pass. Full classification check confirms unrelated keyword rows and published states were preserved.

`copy-similarity.json` reports five-word-shingle overlap in intro, angle and three guide sections only. It excludes the shared interface, family explanations, calculator and FAQ; its percentages must not be presented as whole-page duplication scores.

Delivery evidence: parent project `delivery/equipment-all-sports-2026-12-07/`.


## December 7 publication revision

The owner authorized deploying the optimized equipment pages and submitting the sitemap to GSC. All 555 keyword pages retain independent indexable URLs and now use local sourced photographs. The 113 highest-similarity pages have individually authored leads, checks and FAQs in revised-editorial.tsv. Shared duplicate paragraphs were trimmed across the batch. See copy-similarity.json for the full 5-word Jaccard audit; nearest-page similarity, not unrelated-pair average, is the primary measure. Keyword-frequency.csv records exact phrase occurrences in editorial text. The original live basketball editor and API from main are preserved; equipment pages retain their explicit interaction-demo behavior.
