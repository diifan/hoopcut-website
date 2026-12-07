# Intent mismatch cleanup — 2026-12-07

The owner explicitly authorized removal of wholly intent-mismatched pages and resubmission of the remaining sitemap to Google Search Console.

Withdraw 6,501 legacy Tracer keyword pages: 3,671 institution/team queries and 2,830 person-profile queries. A page was selected only when all of these held:
- It is a currently generated, approved /shot-tracer keyword page.
- It has no reported impressions in the available GSC Web(text) window, 2026-10-19 through 2026-12-05. This is a conservative review filter, not the reason to delete.
- The historical ranking source directly identifies a profile or team/organization, corroborating entity-lookup intent.
- Every authored section follows the generic editing/tracing template; there is no separate section answering the entity information request.
- The query does not explicitly request editing, tracing, tutorials, effects or file transfer.

`withdrawals.csv` records each URL, keyword, source evidence, source file, authored headings and original record hash. Source JSON is retained for rollback but is not public build output. Ambiguous queries, different content structures and positive-impression keyword pages are preserved in this batch. This is not a claim that every remaining page is high quality.

The existing withdrawn-slugs mechanism prevents regeneration in production or draft previews. Generated HTML is removed, so requests will receive a real 404; no irrelevant homepage/Studio redirect is added. The sitemap, pagination and related links are regenerated together. 406 obsolete directory pages disappear as a consequence of shrinking the lists. Sitemap changes from 21,442 to 14,535 URLs. Studio remains noindex and outside sitemap.

Validation: production build passed; all removed keywords absent from dist; no remaining HTML links to withdrawn/obsolete URLs; Studio preserved. The focused generator suite includes a new withdrawal regression. One pre-existing full-suite taxonomy assertion is documented in test-status.json: current main already lacks taxonomy entries for 14,712 approved pages, independently of this cleanup. No unrelated taxonomy expansion is bundled.

Release checks: verify removed URL samples return 404, kept pages return 200, and live sitemap equals the generated 14,535-URL set. Then resubmit https://hoopcut.ai/sitemap.xml via the authenticated GSC property. Submission is not a guarantee of crawling, indexing or instant removal. Do not use GSC temporary removal or robots.txt blocking for this cleanup.

Rollback: revert the cleanup commit and rebuild. This restores the previous withdrawal list and generated routes from version control. Preserve newer unrelated changes when reverting.
