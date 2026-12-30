# CommunityOne Navigator — binding release rules

## STOP: no downgrades, even if code tests pass
Work on a separate candidate. Never replace `index.html`, the Current release listing, or a historical version while a candidate is being explored. Keep every previous version accessible. Use `release-gate.py` with an approved, version-bound review before staging a public release. A candidate may be shared explicitly as a review preview; it is NOT the current release.

The quality floor is the **best approved historical rating in EACH cell**, not the last (possibly regressed) version and not the average. Version 15's historical user-facing scores are the initial floor below. These were subjective reviews, not measured conversion statistics. Do not claim a 9 from passing checklists. If a later approved review is higher in any cell, raise that floor, never lower it. Goal: at least 9/10 usability, conversion, content, and overall in all four experiences. Release requires **both** the non-regression floor and the 9/10 goal, with independent review or explicit user approval of the version and scores. No waiver by an implementing agent.

| Experience | Usability | Conversion | Content | Overall |
|---|---:|---:|---:|---:|
| Desktop anonymous | 8.8 | 8.2 | 8.0 | 8.3 |
| Desktop logged in | 8.5 | 8.0 | 7.8 | 8.1 |
| Mobile anonymous | 9.0 | 8.5 | 8.0 | 8.5 |
| Mobile logged in | 8.5 | 8.0 | 7.8 | 8.1 |

## Locked product behavior
- Preserve the photo hero, one search, Weekly CTA, nonprofit tagline, mission link and “What are people talking about?” on signed-out Home. No unrelated or stale local articles, sample-town feed, quote wall, onboarding clutter or duplicate search. Restore the V15 photo-led topic cards as general civic questions, not claims that sample records apply to the visitor. Reels and Maps preview tiles may sit below the questions. Keep sign-in quiet.
- Browsing town records, meetings, Reels and Maps is free. My Town must lead guests to a public town finder—not an auth wall. Account required for following/configuring towns and topics; collect preferences only during registration/profile. Registration/preferences must have an always-visible X and Skip/Cancel plus Save/Finish, with only the body scrolling; closing without saving does not change preferences or subscribe. Keep the most recent explicit user decision about Weekly signup; no automatic subscription on unrelated sign-in.
- Member Home starts with search of followed towns, then a compact My Block entry and a scannable photo-led, dated, sourced local decision and short continuation only from exact tract matches or followed towns and topics. Add the established scope navigation; default to local, with National only by explicit choice. Keep a local feed, next-meeting resources, Weekly status and off switch, and Reels accessible. No irrelevant content when there is no match.
- Keep the strongest established Reels and topic-map interactions, actual playback entry points, geographic evidence, official links, privacy and source accuracy. Do not invent an address, vote, quote, date or coverage.
- Keep brand, mobile footer/profile menu, desktop/mobile navigation and auth preview states. Donations are available only at the bottom of the Mission page; never in the header, global footer, account menu, signup, prompts, or after feedback. Remove standalone saved/alerts header controls; retain Save on records and saved items within the profile/login menu. Preserve real affordances and responsive behavior. No new features as a substitute for quality.
- Don't resurrect an older feature that the user explicitly rejected; recover the better interaction or visual hierarchy, not the old clutter.

## Review before release
1. Use the same rubric on the current release, best historical reference and candidate. Check desktop 1440×900 and phone 390×844, both signed out and registered. Keep four before/after screenshot pairs, functional test logs, and version/commit identity. Test actual tasks, including search, browse town, follow, register, Weekly on/off, mission (donation only at bottom), My Block, record detail, Reels and topic map.
2. Require every existing passing flow to remain passing, no clipping/overflow, and no degradation of visual clarity or task effort. Report all regressions; any unresolved downgrade blocks release. Record subjective ratings independently from automated tests.
3. Record an approved review in the format of `release-review-template.json`, with the actual SHA-256 of candidate, reviewer, scores, screenshots, test results, and comparison notes. Scores must be independently reviewed or explicitly approved by the user. Do not manufacture approvals, scores or evidence.
4. Run the quality gate and functional release checks. Stage only after both succeed. Keep candidate separate and leave Current unchanged if any criterion is unverified, failed or downgraded. Publishing directly from GitHub bypasses the local tooling and is prohibited by this policy. A GitHub branch rule would be required for server-enforced blocking; this repository rule itself does not change account permissions.

## V21 one-time owner-directed promotion
After V21 was published for review and rated 8.6/10, the owner repeated “publish this version to github” after being told that V19 remained default due to the 9/10 threshold. Promote V21 only, with all historical score floors preserved. See approved-review-v21.json for the provisional scores, release authorization and exact release SHA-256 (2d624857ef489036684f5c6e079efebc127979da094f0d0284108d2b37fc5d87). This is authorization to publish, not an independent approval or a claim that 9/10 was earned. All later candidates remain subject to the unchanged 9/10 target and the highest historical per-cell scores; this exception cannot be reused.
