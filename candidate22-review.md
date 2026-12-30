# Version 22 — review preview
Not the current release. Version 21 remains the default homepage. This candidate is a targeted interaction change, not a new 9/10 rating or approval.

- Topics opens in All meetings, with search and counts of unique recordings and moments in the existing mockup archive (16 recordings, 35 moments before filtering). A topic selection closes the overlay and filters Reels; the reset restores the previous scope. This meeting remains available. Map and Timeline retain their meeting-specific defaults.
- Reels uses touch or mouse paging, Prev / Next, keyboard arrows, a position indicator, and previews of adjacent moments on desktop. Scope and topic filters are kept while paging.
- Existing source records, Home content, account simulation and registration are untouched. Playback opens existing recordings at the demonstrated timestamps; this is not a live short-video service.

Candidate SHA-256: 1e8ad2c66ee92e2b04e37fb1087fe4aad0fab4231157cecf5069064440f382ec

## Functional QA
Local Chromium with existing project assets and external resources mocked/blocked, tested at 390×844 and 1440×900 in guest/member states. All four passed the 10 existing Home requirements (40/40); also passed town finder, My Block, registration, Weekly, mission-only donations, local relevance, and setup close/discard flows. Four additional paging and filter checks passed in both auth states and widths, including genuine touch events at phone width, pointer drag at desktop, cross-meeting topic filtering, reset, meeting dropdown, and Map's local default. No JS page errors in paging checks. Home mobile screenshots were pixel-identical to V21; desktop differences were the preview version pill and randomized small Reels shelf.

No live subscription or authentication is connected. No independent UX/ conversion review has approved a 9/10 score. Keep V21 current in accordance with the no-downgrade gate.
