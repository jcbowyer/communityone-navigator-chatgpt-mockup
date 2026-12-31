# Version 28 — review preview
- Candidate only. V21 stays current; no release score or independent approval is asserted.
- My Block now has Census block (15-digit GEOID), tract, Census ZIP tabulation area and town scopes; date range and category filters; exact tagged tract or mapped-location matching; direct filtered Reels.
- Only the tract persists. Block and ZIP IDs are session-only; coordinates are not stored. User-initiated lookup sends coordinates to the US Census Bureau.
- Parking: Auburn official downtown app lists 92 + 833 = 925 downtown lot spaces, not free stalls. Tuscaloosa's December 2021 parking study reported 1,541 on-street and 2,780 off-street spaces, including restricted spaces; historical only. Never relabel as block totals or present-day availability.
- GIS integrations: Census TIGERweb, Auburn Transportation MapServer layers 4, 13, 20, 21; supplemental OpenStreetMap parking, parks and cycleways via bounded Overpass query. City source maps and service links remain usable when GIS requests fail. No unsupported counts of cameras, data centers, or individuals experiencing homelessness.
- JS syntax checked locally. Live GIS loading and cross-city completeness are not certified. Full four-state independent review required before release.
