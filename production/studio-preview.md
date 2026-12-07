# Studio: simplified highlight interaction

Scope: frontend interaction only, as explicitly requested. All 107 keyword URLs use the same shared script and generated tool section. No endpoint has been implemented or called.

Intended product flow:
1. Choose or drop one game recording. Start upload/processing automatically, without another confirmation or goal selection.
2. Detect all made baskets and render a single reel in game order. Show real upload/processing progress. Preserve enough lead-in and outcome for each play; exact clip boundaries belong to the service specification.
3. Display the rendered reel in the player, with one Download highlights button. No player assignment, clip shortlist, export settings or second export dialog.
4. Download the actual rendered file to the device. The browser or OS chooses or prompts for the save location; a webpage cannot guarantee silent saving to Photos on iOS.

Current prototype behavior:
- runDemo() in assets/review/clipping-workspace.js advances clearly labeled simulated progress in about 3 seconds.
- Video remains local and is not analyzed. The result player shows the original file.
- Download saves the original bytes with an explicit hoopcut-demo-original- filename. Result and processing screens disclose the simulation. This must never be shipped as genuine AI output.
- Replacing the file cancels pending demo timers and releases the object URL.

Developer replacement points:
- Replace runDemo() with actual upload and job-status handling, including cancellation/retry and a no-baskets result.
- Result player and download must both use the same completed, rendered reel, never the upload source.
- Render on the service before showing completion so the user does not need a second export configuration step.
- Configure cross-origin downloads appropriately if storage is on another origin; use a download response/Content-Disposition or suitable browser handling. Report failures rather than claiming a save succeeded.
- Remove prototype badges and original-file fallback only after real processing is verified.

Generation: python3 generate_studio.py
Current verification: python3 studio-qa.py and node simple-flow-qa.cjs. Earlier interaction QA scripts describe superseded editors.

## Release scope
107 independent keyword pages and Studio directory. Interaction demo only; noindex retained and sitemap unchanged until real processing is integrated.

## Indexing policy update — 2026-12-07

The owner explicitly requested SEO indexing and GSC submission for all 107 keyword pages and the directory. This supersedes earlier noindex guidance: Studio now uses index,follow, no restrictive HTTP header, and 108 self-canonical sitemap entries. The interaction demo disclosures remain accurate and visible. This indexing release does not implement AI processing or guarantee Google inclusion.
