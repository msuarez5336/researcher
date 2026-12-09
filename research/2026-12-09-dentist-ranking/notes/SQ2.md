# SQ2 notes (as of 2026-12-09)

## Answer
Automatable and free: NPPES (identity, taxonomy, practice address) and TSBDE licensee CSV plus lookup (licence status, school, graduation year, specialty, discipline). Rating platforms (Google, Yelp) are available by API only with tight storage limits (no storage except IDs for Google; 24 h cache for Yelp). Zocdoc is partner-only. NPDB, claims-level data and DSO ownership are not publicly available per dentist; these need hand collection or a data-use application.

## Findings
- NPDB closed to the public; only de-identified PUF/DAT (1990-09 to 2026-09) [E] SQ2-1, SQ2-2
- TSBDE: custom lists with filters (city, county, zip, specialty, DOB, grad year, school, licensure method, status, gender) [E] SQ2-3; full dentist/hygienist/assistant CSV refreshed every 24 h [E] SQ2-4; discipline and remedial plans via the lookup form (no bulk field confirmed there) [E] SQ2-5. The page also mentions quarterly disciplinary lists and a "Disciplinary Action" list option (page nav only, not quoted).
- NPPES: monthly full file, weekly increments, deactivation file; V1 retired 2026-03-03, use V2 [E] SQ2-6, SQ2-7. Free, per search-snippet summary of CMS notices (not quoted). The API page (npiregistry.cms.hhs.gov/api-page) is JavaScript-rendered and returned thin content, so the API's fields, rate limits and terms are UNVERIFIED here.
- Google Places: no caching or scraping beyond place ID [E] SQ2-8, SQ2-9. Yelp: 24 h cache, 3 excerpts of ~160 chars [E] SQ2-10, SQ2-11. Both ratings and review counts are returned by API, but they can't be stored for a longitudinal tool. Yelp's page is undated and its API access terms and pricing were not checked.
- Zocdoc: registered partner/agent access only; republishing data banned (self-reported) [E] SQ2-12. The full Terms of Use returned 403.
- Legal context: hiQ v. LinkedIn (9th Cir. 2022) suggests the CFAA does not bar scraping public pages, but this is a secondary summary and contract claims remain [O] SQ2-13. Not read from the opinion itself.
- Medicaid: CMS TAF dental data is state-level, under 19, monthly, last updated 2024-01-05 [E] SQ2-14. No Texas provider-level Medicaid dental file found.

## Conflicts
None direct. Google and Yelp APIs give ratings, but terms conflict with storing them. The scraping-legality view (hiQ, CFAA) differs from site terms (contract) and applies mainly to the Ninth Circuit.

## Not found
- Texas Medicaid provider-level dental claims (a Texas all-payer claims database exists at UTHealth, access by application; from search snippet only, not cached).
- DSO ownership dataset, ADA Find-a-Dentist terms, Healthgrades terms, insurer directories, Texas court/malpractice records, the TSBDE column list (the CSV itself was not downloaded), and the NPPES column layout (Readme not fetched).

## Blocked
- npiregistry.cms.hhs.gov/api-page: thin (JS page)
- zocdoc.com/about/terms: 403
- healthcaredive.com: 403
- Two guessed CMS URLs returned 404 (not used).

## Search log
1. NPDB public access (disconfirm; 1 new source, the PUF statement). 2. TSBDE data download (search; 3 pages). 3. NPPES files (search; CMS NPI Files page). 4. hiQ scraping (search; EFF). 5. Texas Medicaid dental data (search; data.gov dataset). 6. Zocdoc terms (search; agents page). Fetches: 4 batches covering ~16 URLs. Total tool calls: 15.
