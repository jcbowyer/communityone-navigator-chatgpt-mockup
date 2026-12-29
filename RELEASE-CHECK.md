# Navigator mockup release policy

Signed-out Home is a landing page with the photo, nonprofit message, one search, Weekly and “What are people talking about?” plus concise links to reviewed issues. The meeting quotes, dated evidence and decision details belong on demand. No unrelated example town, headline, quote wall or decision cards on guest Home. Member Home permits a single compact recorded decision matched to the saved tract or followed towns and topics.

Signed-in Home starts with a search scoped to the towns the person follows. The results must respect that scope until the person expressly chooses all towns. With no town selected, offer town selection. Weekly is secondary, with one-tap enable/disable. My Town and Browse decisions retain the decision feed. Don't put a second search field on the default Home.

Before publishing from a working copy, install Playwright for Python and its Chromium browser. Serve the repo with python -m http.server 8000. Run this in a second terminal with the last approved version and the new version number. For example, to reproduce the V19 comparison use

    python home-regression.py http://localhost:8000/index.html v18.html --self-test --stage 19 release19

Use v19.html as the baseline for the next release. Run without Python optimization. Never use a failed or stale staging folder. Direct GitHub edits bypass this local check.

All ten guest and ten member checks must pass independently at 390 and 1440. Guest search, registration and Weekly flows must pass too. The V17 rubric deliberately tests a short homepage without unrelated cards and scoped member search; earlier checklist scores used a different layout definition. These are requirement checks, not measured usability. Do not silently change the rubric to pass a weaker design.

Before changing home-review.json, read the transcript and verify the exact words, recording, start, date, location and outcome. Pick distinct issues a resident can understand without prior context. Reject procedural filler and vague remarks. Distinguish proposals from outcomes. Prefer recent records and label archive material by date. Keep the reviewed list separate from the app.

Review all four current screenshots against the last approved release. Stop for clipped content, obscured navigation, harder-to-find search or weaker examples. Confirm playback and the live public version in a networked browser. Save comparison screenshots and an immutable versioned page. Publish only after review.

My Block must be a compact member-only Home link and a dedicated view. The guest Home and existing member search remain intact. The five practical questions may link only to verified government resources for the indicated jurisdiction. Do not infer parcel-specific answers or waste pickup schedules from a census tract. No address may be saved. Check exact tract matches, explicit example isolation, save and clear, navigation, and five question rows at both widths. Uncovered towns must display a coverage gap instead of another town’s resources.

V19: verify one relevant decision only. Match saved tract exactly; otherwise limit to followed towns and, if followed topics exist, those topics. Never substitute unrelated records for an empty result. Explicitly label earlier records. Weekly must show account subscription on/off and allow one-tap toggling. Browse starts in the displayed local scope, even after a national search.
