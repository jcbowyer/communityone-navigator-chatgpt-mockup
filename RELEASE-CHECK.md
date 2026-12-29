# Navigator mockup release policy

Keep signed-out Home focused on discovery. Preserve the photo, nonprofit message, one search, Weekly, “What are people talking about?” and three dated recordings. Reserve the personalized local feed for signed-in Home.

Before publishing from a working copy, install Playwright for Python and its Chromium browser. Serve the repo with python -m http.server 8000. Run this in a second terminal with the last approved version and the new version number. For example, to reproduce the V16 comparison use

    python home-regression.py http://localhost:8000/index.html v15.html --self-test --stage 16 release16

Use v16.html as the baseline for the next release. Run without Python optimization. Never use a failed or stale staging folder. Direct GitHub edits bypass this local check.

All ten guest checks must pass independently at 390 and 1440. Member Home, sign-out, guest Weekly, search and the registration boundary must pass as well. The score counts requirements, never measured usability. The content check compares both versions to the current editorial selection. It does not judge writing. A change of selection can lower the old version's checklist result.

Before changing home-review.json, read the transcript and verify the exact words, recording, start, date, location and outcome. Pick three distinct issues a resident can understand without prior context. Reject procedural filler and vague remarks. Distinguish proposals from outcomes. Prefer recent records. Label archive material by date and never imply it is trending. Keep the reviewed list separate from the app.

Review all four current screenshots against the last approved release. Stop for clipped content, obscured navigation, harder-to-find search or weaker examples. Confirm playback in a networked browser. Save comparison screenshots and an immutable versioned page. Publish only after review.
