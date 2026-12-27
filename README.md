# CommunityOne Navigator — ChatGPT mockup

Standalone interactive mockup for usability review. This copy is independent of navigator-homepage-prototype. It is not a production news or records service.

Open index.html or serve this directory using a static web server. For GitHub Pages use the main branch and the repository root. No build, credentials, or server configuration is needed. Internet access is needed for Tailwind, fonts, photos, ZIP lookups and video playback. The optional location feature needs HTTPS or localhost and permission from the visitor.

## What to try

- Find a town, browse Meetings and open a record. Save a decision as a guest.
- Open Reels and press M. Select 1515 12th Avenue in the Tuscaloosa meeting and open the recording at 7:32. Use All to reset. Switch to Officials and select a council member.
- Try the local profile and Weekly flows. They simulate provider sign-in and subscription in the browser. They do not create real accounts or send email. The donation links go to external services.
- Compare the two Maps modes. Maps, schematic locations, some captions, transcripts, figures and decisions are illustrative. Do not use them to infer parcel boundaries, actual spending or an individual's actions.

## Reference material

- [Tuscaloosa meeting](https://alabamarecord.org/tuscaloosa/meetings/2026-12-15-city-council-dec-15-2026-72435d8e-c50d-48be-89e7-220dae5dcb1f) and [council roster](https://www.tuscaloosa.com/citycouncil). The unanimous result is paired with the roster. Check original minutes for the official roll call.
- [Greer meeting recap and individual votes](https://www.cityofgreer.org/article/3651420)
- [Phenix City hearing notice](https://phenixcityal.gov/public-hearings-demolition-of-structures-on-may-19-2026/)
- [Goochland recommendation](https://www.goochland.gop/post/goochland-planning-commission-votes-3-2-to-advance-data-center-zoning-changes)
- [CommunityOne brand guide](https://github.com/getcommunityone/open-navigator/blob/main/web_docs/docs/development/brand-kit.md)
- [US Cities Database](https://github.com/kelvins/US-Cities-Database) with rounded coordinates and the MIT license in town-directory.js. ZIP codes are looked up via Zippopotam.us. Approximate location matching runs locally.

## Chat & Contact

Contact is open to guests. Drafts are previewed locally and are never sent. Meeting chat requires a mock sign-in. The answers are local examples tied to selected records, not a live chat service.

## Plan for accurate public-figure search

1. Identify public figures and elected officials in the source transcript before any surname shortening. Use a reviewed, versioned allowlist of stable IDs, names, offices, terms and approved aliases. Do not infer public status from how often a name appears.
2. Attach a public entity ID and evidence offsets only when the surrounding words establish identity. Keep shortening all other surnames, including ambiguous matches, before indexing or exposing text. Store only the redacted text and approved public tags in the search index.
3. For legacy initials, require corroborating context such as employer, role, jurisdiction or a distinctive referenced event. Label supported matches “likely” and keep them separate from confirmed counts. Never reverse-identify a resident. An initial alone, or a pair of initials together, is insufficient.
4. While coverage is incomplete, report that the name cannot be counted reliably yet. Do not display zero for public figures. Reprocess authorized original transcripts before publishing aggregate counts. Test the Reno May 14, 2026 example (cPig-u0V4n0) without assuming the shortened names identify particular people.
5. Withhold quotations alleging a crime or similar wrongdoing by a named person unless the allegation is substantiated and reviewed. Apply the same check to previews, citations, captions and chat answers.
6. Check false positives, namesakes, missing data and private-name redaction before publishing. The static interface demonstrates the caution message for the named examples. It does not perform the upstream tagging or backfill.
