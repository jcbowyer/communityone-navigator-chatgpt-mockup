# Navigator mockup release policy

**V41 owner directive:** AGENTS.md’s service-first funnel supersedes historical constraints below on anonymous local decisions, donation placement, registration and My Block. Keep historical reviews as evidence; check the V41 requirements and retain the no-downgrade gate.


Signed-out Home is a landing page with the photo, nonprofit message, one search, Weekly and “What are people talking about?” plus concise links to reviewed issues. The meeting quotes, dated evidence and decision details belong on demand. No unrelated example town, headline, quote wall or decision cards on guest Home. Member Home permits a single compact photo-led recorded decision matched to the saved tract or followed towns and topics.

Signed-in Home starts with a search scoped to the towns the person follows. The results must respect that scope until the person expressly chooses all towns. With no town selected, offer town selection. Weekly is secondary, with one-tap enable/disable. My Town and Browse decisions retain the decision feed. Don't put a second search field on the default Home.

Before publishing from a working copy, install Playwright for Python and its Chromium browser. Serve the repo with python -m http.server 8000. Run this in a second terminal with the last approved version and the new version number. For example, to review the V20 candidate against V19 use

    python home-regression.py http://localhost:8000/candidate20.html v19.html --self-test

Use the current released version as the baseline. Run without Python optimization. Never use a failed or stale staging folder. Stage the release artifacts and applicable review before uploading to GitHub.

For full reviews, run all ten guest and ten member checks independently at 390 and 1440. For scoped mockup improvements, test the affected flows and adjacent critical controls in all four experiences; list remaining untested flows in the release record. The V17 rubric deliberately tests a short homepage without unrelated cards and scoped member search; earlier checklist scores used a different layout definition. These are requirement checks, not measured usability. Do not silently change the rubric to pass a weaker design.

Before changing home-review.json, read the transcript and verify the exact words, recording, start, date, location and outcome. Pick distinct issues a resident can understand without prior context. Reject procedural filler and vague remarks. Distinguish proposals from outcomes. Prefer recent records and label archive material by date. Keep the reviewed list separate from the app.

Review all four current screenshots against the last approved release. Stop for clipped content, obscured navigation, harder-to-find search or weaker examples. Confirm playback and the live public version in a networked browser. Save comparison screenshots and an immutable versioned page. Publish only after review.

My Block must be a compact member-only Home link and a dedicated view. The guest Home and existing member search remain intact. The five practical questions may link only to verified government resources for the indicated jurisdiction. Do not infer parcel-specific answers or waste pickup schedules from a census tract. No address may be saved. Check exact tract matches, explicit example isolation, save and clear, navigation, and five question rows at both widths. Uncovered towns must display a coverage gap instead of another town’s resources.

V19: verify one relevant decision only. Match saved tract exactly; otherwise limit to followed towns and, if followed topics exist, those topics. Never substitute unrelated records for an empty result. Explicitly label earlier records. Weekly must show account subscription on/off and allow one-tap toggling. Browse starts in the displayed local scope, even after a national search.

## V20 and later — mandatory no-downgrade quality gate

Read AGENTS.md first. The V15 historical quality scores are the minimum individual-cell floor, not the latest lower scores. The 9/10 target is aspirational, not a mandatory release floor. No known regression or lower comparable approved score may be published. Record four-state targeted checks where a full scored review is not available. Automated checks do not establish UX or conversion scores. Review candidates first; promote verified improvements to index.html and Current together using the owner’s January 1, 2027 standing approval. Mark untested areas and any missing complete scores explicitly.

Use release-review-template.json to record a real approved review, the SHA-256 of the exact candidate, comparative screenshot evidence, functional test log, and reviewer/approver. Keep approved reviews as approved-review-vNN.json. The staging command now requires --approved-review and --current-version. Example once evidence is actually approved:

    python home-regression.py http://localhost:8000/index.html v19.html --self-test --stage 20 release20 --approved-review approved-review-v20.json --current-version 19

Do not bypass the applicable quality and functional checks. The quality gate can also be run before staging:
    
    python release-gate.py candidate20.html approved-review-v20.json --version 20 --current 19

V20 candidate exploration restores the photo-led local record and compact Reels shelf, preserves the guest landing and adds guest town browsing without signup. The member discussion link may sit below the local record and Weekly on mobile. This is a deliberate candidate tradeoff, not an approved relaxation of the UX floor. Compare against both prior layouts; hold if discoverability is worse. Verify town browsing without an account, follow registration, no account preferences collected before registration, and actual clip entry. Next meeting dates that aren't confirmed are left out.

The local gate rejects missing, stale, unsigned, or known-regressing reviews. Complete scored reviews must maintain the historical per-cell floor. Scoped owner-policy reviews record four-state checks, known issues, and outstanding tests without fabricating scores. No server branch protection is configured.

User-approved header simplification: Donate is Mission-bottom only; remove header and standalone Save/alerts icons. Keep record Save and the account-menu saved list. Do not reinstate donation controls elsewhere. Check all four views and Mission in signed-out/member state.

V21 restores the stronger V15 visual patterns while preserving V20 functional scope/relevance and header cleanup. Guest topics are neutral questions linked to reviewed archival meeting evidence, never local news. The member continuation includes only matching, dated existing records; no national fallbacks. X/Skip/Cancel/Escape must close without changing preferences or enabling Weekly. The scrollable body cannot conceal X or the footer controls. Compare screenshots against V15 and V20; functional pass does not approve release.

V21 was promoted by explicit owner direction after disclosure of the provisional 8.6/10 overall rating. This is a historical owner-directed release (see approved-review-v21.json). The owner revised the policy on January 1, 2027: 9/10 is an improvement goal; publish verified improvements at the main URL, preserving the no-downgrade rule.
