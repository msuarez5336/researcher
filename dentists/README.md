# DFW dentist scorer

Personal tool. Ranks active Texas general dentists in Dallas, Tarrant, Collin and Denton
counties, using the model in `research/2026-12-09-dentist-ranking/report.md`.
Python 3 standard library only. Run everything from the repo root.

## Steps
1. `python3 dentists/ingest_tsbde.py`: downloads the Texas dental board file (refreshed daily)
   and keeps active, private, general (or type-unstated) dentists.
2. `cp dentists/manual_template.csv dentists/data/manual.csv` and add a row per dentist you're
   considering, keyed by licence number (shown in the report):
   - `zocdoc_url`, `zocdoc_rating`, `zocdoc_reviews`: copy these from the dentist's Zocdoc page.
     There's no automated Zocdoc access without their partner programme.
   - `review_language`: from −1 (reviews mention upselling, pressure, unnecessary work) to +1
     (reviews say "explained options", "didn't push").
   - `posts_prices` yes/no; `ownership` independent / small_group / dso; `peer_list` yes/no
     (D Magazine or Texas Monthly lists).
3. Optional: `export YELP_API_KEY=...` then `python3 dentists/yelp.py --zip 75206` (or `--top 25`).
   Yelp ratings are kept for 24 hours only, per Yelp's terms.
4. `python3 dentists/score.py`, then open `dentists/data/report.html`.

Tests: `python3 -m unittest discover -s dentists/tests`

## Things to know
- **Zocdoc order is never used.** Zocdoc only supplies a link and the rating you copy in.
- **Missing data counts as neutral (half points).** "Coverage" shows how much of a score rests
  on real data. With only board data, every clean-record dentist scores 60, so add notes for
  your shortlist.
- **The board file gives a yes/no for disciplinary actions and remedial plans, without details.**
  Read the actual order through the board lookup before ruling someone out.
- **Board addresses are what dentists report and are sometimes home or mailing addresses**
  (for example "Apt 1511"). Yelp matching needs the street number and ZIP to match, so those
  dentists won't match.
- **Yelp rates practices, not dentists.**
- **`dentists/data/` is gitignored** (downloaded data, your notes, the report).

## Artifact (the easy way)
`dentists/artifact/` is the same scorer as a web page, published as a private claude.ai
artifact. It adds per-account saved notes, Claude reading pasted reviews, and the first-visit
checklist with the second-opinion rule. To refresh its data: `python3 dentists/ingest_tsbde.py
&& python3 dentists/build_artifact_data.py`, then republish `index.html` and `dentists.json`.
