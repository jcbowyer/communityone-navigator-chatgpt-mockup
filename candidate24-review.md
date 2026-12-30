# Version 24 — review preview
Current remains Version 21; V22 and V23 remain accessible. No new meeting records or factual claims were added.

## Changes
- Share alongside Details on desktop and phone, copying a public link to the exact recorded Reel; native share is used where available. The URL deliberately strips account and other query parameters. It opens the selected clip without automatically playing or changing account settings.
- A topic label immediately closes the overlay and filters the Reel queue. A separate Expand button fans out to related topics and other meetings. Node counts are calculated from distinct recording IDs and reel records in scope, not fixed example counts. Solid and dashed relationships retain the V23 distinction between observed meeting co-occurrence and curated subject suggestions.
- Geographic scope: This meeting / This town / All towns (All meetings in other views). Date zoom: a single meeting, ±30 days, ±90 days, ±180 days, all recorded dates, centered on the selected recording date. Narrow and Wider are reversible. An explicit scope or time choice follows the user through Map, Officials, Topics and Timeline. When no scope is explicitly selected, the initial Map and Topics defaults are preserved.
- Wider date ranges count only available records, still support a verified local map where available, and never combine timeline timestamps from multiple recordings. The national map and rows reflect selected scope. No unverified location is introduced.
- Home and registration layouts and product behavior are unchanged.

SHA-256: de0f370a9fe03367cf4c7caddbde5939540e3bcdbfca08342adba4d8228d45b8

## Limitations
Data is the small mockup archive, not a live record collection. The 30/90/180-day steps are a design choice. The share link opens the exact Reel but per-Reel social preview metadata and native operating-system share sheet behavior are not verified. No independent UX review has approved this candidate for promotion to Current.

## Test evidence
All four 390×844 and 1440×900 guest/member cases passed focused date and geography scope checks, direct topic filtering, copy/share link round-trip, accurate counts, narrowing to a single meeting and scope preservation across tabs. All four also passed swipe/paging, cross-meeting search/filter/reset, meeting selection, graph expansion/back and family zoom. The graph fit audit across every topic center at both widths found no clipping or overlaps. All 40 existing Home comparison requirements passed versus V23; existing Home flows tested at both widths. These are functional checks, not a measured conversion rate or a usability rating.
