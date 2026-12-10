# Plan: DFW dentist scorer with Zocdoc links

*2026-12-10 · based on `research/2026-12-09-dentist-ranking/report.md`*

## Goal
A local tool that builds a ranked list of DFW general dentists, shows why each one scored as it
did, and links each to where you can book (Zocdoc) and check them (Texas dental board). After a
visit, you fill in a scorecard, and the tool tells you when to get a second opinion.

## What the research settles for the design
- **Candidate list comes from the Texas dental board (TSBDE), not Zocdoc.** It's free, updated
  daily, and has no storage limits. Zocdoc forbids copying or republishing its provider data, so
  it can't be the database. ✓
- **Zocdoc has an official route for agents.** It offers a registered partner programme with an
  MCP server or REST API (search, real-time availability, booking) and a "deep-link handoff" to a
  pre-filled Zocdoc search. Its rules include: "Do not copy, resell, or republish Zocdoc
  provider, review, insurance, availability, or appointment data" and "Preserve relevant ranking
  and sponsored labels." ✓ (cached `welcome-agents.md`)
  - The URL format for the deep link wasn't readable: `zocdoc.com/llms.txt` returned 403. Until
    it's known, the tool uses a profile URL you paste in, or a plain Zocdoc search link.
- **Google ratings can be read live but not stored.** Only place IDs may be kept indefinitely,
  and coordinates for 30 days. ✓
- **Score weights:** v0 from the report (review language 30, adjusted rating 15, discipline 15,
  posted prices 10, ownership 10, review volume 10, peer lists 5, availability 5).

## Architecture
Python 3 standard library plus SQLite, per the repo conventions. Code lives in `dentists/`, and
the data lives in `dentists/data/`, which is gitignored.

| Module | Does | Source | Automated? |
|---|---|---|---|
| `ingest_tsbde.py` | Download the licensee CSV; keep active general dentists in Dallas, Tarrant, Collin and Denton counties | TSBDE CSV | Yes |
| `match_npi.py` | Attach NPI and practice address (name + zip match, with a confidence score) | NPPES monthly file or NPI Registry API | Yes |
| `discipline.py` | Record board actions per dentist, with link and date | TSBDE licence search | Semi-automated: depends on the form allowing automated queries; otherwise you check flagged rows |
| `enrich.py` | Posted prices, DSO or ownership, peer-list mentions; each field stores its source URL and date | Practice website, D Magazine list | Claude reads the site and you confirm |
| `reviews.py` | Live fetch of rating, count and review text, then: adjusted rating (Bayesian average); an LLM classifier (upselling or pressure vs "explained options") turns the text into a number. Only the numbers and the place ID are stored. | Google Places API (your key) | Yes, at scoring time |
| `score.py` | Gates (active licence; no standard-of-care or fraud action in 10 years), weighted score, breakdown | `weights.json` | Yes |
| `report.py` | Static HTML: ranked table, score breakdown per dentist, links | — | Yes |
| `scorecard.py` | 7-item first-visit scorecard; applies the second-opinion rule (3+ fillings or crowns, deep cleaning, or > $1,000 for a new patient with no symptoms) and suggests the next dentist on the list | You fill it in | Yes |

**Links per dentist in the HTML report:**
- **Zocdoc:** the profile URL you saved (paste it once from your browser). If there isn't one,
  a "Find on Zocdoc" link. That becomes a pre-filled deep link once the format is confirmed, and
  live availability once API access is granted.
- **Texas board:** licence and discipline lookup.
- **Practice website and Google Maps.**

## Phases
| Phase | Delivers | Done when |
|---|---|---|
| 0. Confirm inputs (half a day) | TSBDE CSV URL and columns; NPPES API fields; Zocdoc deep-link format (opened in your browser); whether Zocdoc's agent programme accepts an individual; legal read on storing scores derived from reviews | Each answered or marked blocked |
| 1. Candidate list + discipline + HTML | Ranked list of DFW dentists on gates and discipline only, with board and Zocdoc links | Report opens with all DFW active general dentists, NPI matched for ≥ 90% of them |
| 2. Ratings + review language | `reviews.py`, adjusted rating, review classifier | Spot-check: 20 dentists, and your reading of their reviews agrees with the classifier |
| 3. Enrichment + scorecard | Prices, ownership, peer lists; scorecard and second-opinion prompt | 20-dentist pilot scored end to end |
| 4. Zocdoc availability (if approved) | Next open slots per shortlisted dentist via Zocdoc's API; booking stays in Zocdoc | Live slots shown for shortlisted dentists |

## Risks and open points
- **Re-ranking vs Zocdoc's rule to "preserve ranking".** We rank our own TSBDE list and ask Zocdoc
  only for availability per dentist. Confirm with Zocdoc that this is acceptable before phase 4.
- **The review classifier isn't validated** against outcomes (research gap). Treat it as a
  screen, and let the scorecard and second opinions override it.
- **Personal vs public tool.** Platform terms are stricter if the list is published or shared.
  This plan assumes personal use.
- **Cost:** Google Places API calls (paid per request beyond the free tier) and a small LLM cost
  per dentist scored.

## Decisions (2026-12-10)
- **Personal use only.**
- **Ratings come from Zocdoc and Yelp, not Google.** Zocdoc's search order is never used.
- **No Zocdoc partner registration.** Zocdoc ratings and profile links are entered by hand, and
  Find on Zocdoc is a web search.
- **Phases 0–2 built in `dentists/`.** The board file includes yes/no discipline and
  remedial-plan flags, so no per-dentist lookup is needed. NPI matching is deferred: nothing in
  the score needs it yet.
