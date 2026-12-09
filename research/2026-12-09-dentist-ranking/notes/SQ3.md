# SQ3 notes (as of 2026-12-09)
## Answer
Online ratings are weak proxies for clinical quality: the best outcome-linked studies found (medical, not dental) show no correlation with risk-adjusted outcomes, and dental reviews mostly capture service and pricing experience. Review text can surface upselling themes (Healthgrades dental study), but star averages with few reviews are noisy and gameable; use Wilson or Bayesian shrinkage and treat ratings as a screen, not a quality measure. No dental study linking ratings to clinical outcomes was found.
## Findings
- Medical: ratings do not track outcomes (r=-0.06 cardiac mortality; no association across 8 specialties) [E] SQ3-5, SQ3-6 (unverified: journal pages blocked/thin; snippets only)
- Dental reviews reflect service; dentists solicit reviews [O] SQ3-4
- Healthgrades dental review mining found sales-pressure/unnecessary-work topics [E, unverified] SQ3-7
- Zocdoc: verified-visit reviews, personalized ranking, sponsored results (vendor claims) [O] SQ3-8, SQ3-9
- Yelp filters reviews with recommendation software; ~11% not recommended in one sample [O] SQ3-10
- FTC rule on fake reviews: published 2024-08-22, 5-0 vote, effective 60 days later (about 2024-10-21; per FTC template) [E] SQ3-1, SQ3-2
- Wilson lower bound for ranking binary ratings [O] SQ3-3
## Conflicts
Older studies (2012) found correlations of ratings with experience, board certification and malpractice claims; a systematic review (Doyle) reported positive correlation with safety and effectiveness. Newer outcome-based studies find none. Likely depends on proxy (credentials) versus measured outcomes. Zocdoc help pages conflict on whether paid advertisers always appear on top vs. core ranking not purchasable (search summary).
## Not found
Dental study of ratings vs clinical outcomes; Google and Healthgrades verification policies (not searched, budget); FTC enforcement actions in healthcare; Zocdoc per-booking fee amounts; Bayesian average original source (Evan Miller bayesian-average-ratings page seen in search, not opened).
## Blocked
zocdoc.com (403 on fetch_page), academic.oup.com (403), jmir.org / PMC / pubmed (thin or cookie-check pages).
## Search log
1 physician ratings vs quality (disconfirm/support): ~10 sources. 2 Zocdoc ranking: ~8. 3 FTC rule: ~8. 4 dental review themes: 6. 5 Wilson: 3. 6 Zocdoc verification: 3. 7 Yelp filter: 3. 8 more fetches. ~14 calls used.
