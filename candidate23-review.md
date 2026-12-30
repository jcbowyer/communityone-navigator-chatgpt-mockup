# Version 23 — review preview
Current remains Version 21. Version 22 remains available. This preview changes only the Reels paging controls and Topic Map's Topics mode; no new real-world meeting records were added.

## Interaction
- A focus-and-context topic graph starts with the current Reel topic. Select a connected topic to recenter, see its meeting counts and source moment list, or select Watch to close the map and filter the Reel queue.
- Zoom out reveals five subject families. Select a family, then a topic to drill back down. Back restores the prior exploration context, including meeting scope. All meetings, This meeting, and search remain available.
- Solid lines show actual co-occurrence in the existing mockup recordings. Dashed lines are explicitly labeled editorial subject suggestions, not evidence that two topics were mentioned together. Counts derive from the existing archive; no added factual claims.
- Desktop includes stacked Previous/Next chevron controls next to the player. Existing swipe, keyboard, page controls and companion list remain.
- Inspiration: focus/context and detail-on-demand graph design, as discussed in Cambridge Intelligence's [Fundamentals of Graph Visualization](https://cambridge-intelligence.com/blog/basics-of-graph-visualization/). This is original UI code, not a recreation of their interface or SDK.

SHA-256: 255cd40c24d8fa26e63a6b4cfe3e58e0eff00c9fd347519f7d58990507d3b40c

## Test evidence
Chromium local tests at 390×844 and 1440×900, guest and member. All four passed existing paging, real touch/mouse drag, topic search, cross-meeting filters, reset, meeting selection, local Map default; all four also passed graph focus, verified co-occurrence, zoom out, drill in, back, search/explore, watch filtering, and paging through multiple recordings. Desktop controls verified and hidden on phone. No JavaScript page errors in these targeted tests.

The prototype is not connected to production email/auth or a live meeting database. Topic suggestions use a curated subject taxonomy and recorded co-occurrence, not semantic NLP inference. No independent usability rating has approved this preview for promotion to current.

Full Home regression also passed all 40 existing requirements versus V22, and all ancillary existing town finder, My Block, source details, account/Weekly, strict local relevance, registration-close, and mission-only donation flows at both widths. The 390px Home screenshots were pixel-identical; desktop layout was preserved (version pill and randomized Reel shelf differ). Fit audit across every topic center found no overlapping or clipped graph nodes at either width.
