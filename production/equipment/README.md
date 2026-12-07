# Studio equipment pages — 2026-12-07

Local branch: `feat/studio-equipment-20261207`, based on main `e740b839`.
Preview: http://127.0.0.1:8859/studio/equipment
Start preview: `python3 scripts/preview_equipment.py --port 8859`.

## Scope and keyword accounting

The owner approved the XbotGo sample visual direction and asked for the product/equipment category. The historical category has 829 keywords, including many misclassified navigation, employment, non-basketball and non-equipment queries. A clarification was sent; in the absence of a response, the recommended narrow scope was used, as stated in progress updates. This is not a claim that all 829 pages are finished.

- 266 reviewed basketball/general recording, camera, support and relevant video-workflow keywords: individual `/studio/{keyword}` pages. No synonym merging.
- One `/studio/equipment` directory, linked from the existing Studio directory.
- 563 deferred keywords remain in `keyword-audit.csv`, with a reason and route. No original keyword was deleted.
- Deferred includes 153 other-sport, 128 official login/support/navigation, 113 brand navigation or unresolved product intent, 65 unrelated/ambiguous, 52 commercial/pricing queries requiring current verification, 31 rules/specification knowledge, and 21 company/employment queries.
- Pricing/deals are deferred for factual verification, not necessarily rejected permanently. Some broad product terms still warrant SERP review before a large SEO release.

## Content and rendering

`content/studio-equipment/editorial.tsv`: one manually authored angle and introduction for each selected keyword, plus three explicitly selected editorial modules. `modules.json` contains reusable technical guidance; this is a structured content system, not 266 wholly independently researched product reviews. Each module combination is selected for its query. No fabricated prices, measured ratings, user testimonials or hardware compatibility guarantees.

`source-keywords.json` freezes all 829 input rows and disposition. `pages.json` maps the 266 ready records to URLs and sources. Keywords were taken from the parent's `seo/keywords/clusters/2026-12-03/keywords-classified.csv` product bucket.

The visual system, large upload card and three-step interaction are based on the approved Studio sample. The two original Studio files `clipping-workspace.css` and `clipping-workspace.js` are unchanged. Manufacturer-specific imagery is used only for the existing sourced Chameleon image; other pages use a labelled workflow illustration, not a fabricated product image.

The frontend still demonstrates processing. Files stay local; preview/download use the unchanged source. A real clipping service must replace the simulated flow. No direct camera/account integrations are claimed.

## Build and SEO

`npm run build` renders equipment pages before the existing Studio indexing pass, then copies them to dist. All selected pages use index,follow and self-canonicals. Breadcrumbs match the visible route; six related equipment links and the directory keep every generated page reachable.

Expected local sitemap: 14,910 URLs, including 375 Studio URLs (previous 108 + 266 keyword pages + 1 equipment directory). The 107 original keyword pages remain. Withdrawn Tracer URLs remain absent.

No publish, push or GSC submission performed for this batch. The other four page-type samples are not part of this checkout or release scope.

## Verification and limitations

- Full production build passed.
- `python3 scripts/check_studio_equipment.py --base http://127.0.0.1:8859` checks all 267 generated routes, HTML IDs/headings, local links and anchors, JSON-LD, indexability, canonical URLs, sitemap membership, dist output, original page preservation and withdrawal preservation.
- Browser QA: 9 representative pages at 1440/768/390px, directory search/empty/reset, invalid file handling and two complete upload/preview/download/reset flows. Download bytes match the original demo file.
- Source URLs checked where accessible; XbotGo product endpoint returned 429, so the official homepage is linked. Current specifications were not inferred from the inaccessible response. Chameleon image provenance was recorded in the earlier approved sample delivery.
- `copy-similarity.json` uses five-word shingle Jaccard on the unique intro, angle and three guide modules. It excludes shared UI, family-level explanations and FAQs; its percentages are not whole-page similarity scores.

QA artifacts: parent project `delivery/equipment-pages-2026-12-07/`.
