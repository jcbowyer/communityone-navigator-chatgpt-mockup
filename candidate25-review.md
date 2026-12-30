# Version 25 — meeting reference documents (review preview)

The current release is unchanged (V21). V24 and all earlier public versions remain accessible; V25 changes document discovery and presentation only.

## Design
- Decision Details includes prominent Agenda and Minutes cards, with clear availability and source.
- The existing source action becomes Documents for meetings with a document or verified archive; original source records remain available. Reels has a compact Documents action beside Details and Share.
- Meeting results show distinct document states and open a meeting overview, with tabs for Meeting, Agenda and Minutes. Town pages and the registered Home's next-meeting card expose an Agendas & minutes directory. Public browsing requires no account.
- Header search includes Documents, with counts derived from distinct verified meeting/document-type pairs. Search uses document metadata, indexed references, and linked meeting decisions; it is not a full-PDF/OCR search.
- Document reader includes readable indexed reference summaries, page links, the original PDF, an optional embedded preview, source attribution, and missing-document states. Minutes are never inferred from a transcript or agenda. Mobile original PDF links are always available when a PDF has been identified.
- Home hero, navigation, registration, Weekly, My Block, and V24 Reel paging/graph/geographic time scope are retained.

## Source evidence
- Phenix City City Council, May 19, 2026: [official agenda archive](https://phenixcityal.gov/government/agendas-minutes/); [4-page agenda](https://phenixcityal.gov/wp-content/uploads/minutes-agendas-newsletters/Agenda_2026-05-19.pdf); [8-page approved minutes](https://phenixcityal.gov/wp-content/uploads/minutes-agendas-newsletters/Minutes_2026-05-19.pdf). Page locations reviewed in source documents; minutes page 1 records approval on June 2, 2026. Summaries are paraphrases of selected references.
- Tuscaloosa City Council, December 15, 2026: [meeting source](https://alabamarecord.org/tuscaloosa/meetings/2026-12-15-city-council-dec-15-2026-72435d8e-c50d-48be-89e7-220dae5dcb1f) shows a 58-page agenda and exposes [original CivicClerk PDF link](https://tuscaloosaal.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=338,plainText=false)); [city archive](https://tuscaloosaal.portal.civicclerk.com/). The original link was observed in the meeting source's document reader. The warehouse page reference (51–52) is attributed to that meeting source rather than independently verified in the original PDF. No matching minutes are linked.
- Other meetings show not linked rather than asserting that a document has not been published. Where known, link to official town archives or clerk pages. Three meeting-specific document links in total. No live document ingestion or OCR.

## Validation
JavaScript syntax check passed. Node data/markup tests passed for document type counts, matching exact recordings, page bounds, search, missing-document states, and entry points. Local Chromium binary was unavailable in this workspace, so the standard local 40-check visual/regression harness could not be rerun before preview publishing. Browser review is separate from release approval. PDF embedding and page jump behavior depend on source headers and the visitor's PDF reader. No independent 9/10 rating has been established.

Candidate SHA-256: df4164ee03fbdcb7d8e4d3dd3c0fdc4643cad096b64734772f34c981418380b9
