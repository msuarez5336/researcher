# Picking a good dentist: signals, data sources and a scoring model

*Research run `research/2026-12-09-dentist-ranking/` · as of 2026-12-09 · tier: STANDARD*

Tags: **[E]** measured result, with the number and setup · **[O]** opinion, policy or vendor
claim · **✓** checked against the original page (quote check plus independent verifier where
noted) · **~** read only via a summary or search snippet, not verified.

## Top findings

1. **Overtreatment is common enough to plan around.** In a Swiss field experiment, a test
   patient who needed no treatment visited 180 dentists, and 28% recommended treatment anyway,
   with large differences between dentists. [E] ([Gottschalk, Mimra & Waibel, *Economic Journal*
   2020](https://econpapers.repec.org/RePEc:oup:econjl:v:130:y:2020:i:629:p:1346-1383.), DOI 10.1093/ej/ueaa024) ✓ (verified)
   This is Swiss data, and no comparable US field experiment was found.
2. **Star ratings measure service, not clinical quality.** The outcome studies found are all
   medical, not dental. In cardiac surgery, online ratings did not correlate with risk-adjusted
   mortality (r = −0.06, P = .13). [E] ([Okike et al., JMIR 2016](https://www.jmir.org/2016/12/e324)) ✓ (verified)
3. **Review text is more useful than the star average.** A text-mining study of Healthgrades
   reviews of US dentists found "high-pressure sales and unnecessary dental work" as a review
   theme. [E] ([JMIR 2020](https://jmir.org/2020/7/e18652/PDF)) ✓ (verified)
4. **No public dataset rates individual dentists' clinical quality.**
   - Dental Quality Alliance measures are plan and programme level. Clinician-level measures
     are still in interim testing. [O] ([ADA/DQA](https://www.ada.org/en/science-research/dental-quality-alliance)) ✓
   - Malpractice reports in the National Practitioner Data Bank are closed to the public by law.
     [O] ([NPDB](https://www.npdb.hrsa.gov/faqs/puf4.jsp)) ✓
   - So any ranking is built from proxies plus what you observe at a visit.
5. **Texas has an unusually good free source.** The Texas State Board of Dental Examiners
   (TSBDE) publishes its whole licensee database as CSV, updated every 24 hours. Its licence
   search shows all disciplinary actions and remedial plans.
   ([licensee lists](https://tsbde.texas.gov/resources/licensee-lists/),
   [licence search](https://tsbde.texas.gov/resources/public-license-search)) ✓ ✓
6. **Ratings can be read but not stockpiled.**
   - Google Places forbids caching or storing its content, except place IDs (indefinitely)
     and coordinates (up to 30 days). ✓
   - Yelp allows a 24-hour cache and returns only three short review excerpts. ✓
   - Zocdoc's agent policy forbids republishing its provider and review data. ✓
   - The tool therefore has to fetch these live, or go through an approved partner programme.
7. **The strongest protection is a process, not a score.** Because a single dentist's diagnosis
   is unreliable (finding 1) and no outcome data exists (finding 4), the design below works in
   three steps:
   - Use data to build a shortlist.
   - Use a guideline-based scorecard at the first visit.
   - Get a second opinion automatically before any large treatment plan.

## What predicts overtreatment

- **[E] It varies a lot by dentist.** In the Swiss experiment, the same healthy patient got
  anything from no treatment to several procedures recommended. ✓
  - In standard visits, patients who appeared better off received significantly fewer
    overtreatment recommendations. The authors call the role of socio-economic status
    complex. [E] ✓
  - Practical point for the tool: patients who seem informed may get more conservative advice.
    The first-visit scorecard is partly about signalling that.
- **[E~] Price transparency and waiting times, from the same experiment (search summary only,
  full text paywalled):**
  - Dentists who post their prices overtreated about 16 percentage points less.
  - Shorter waiting times went with more overtreatment.
  - Dentist density had no significant effect.
  - These are plausible signals but unverified. They get low weights below until the paper is read.
- **Private-equity ownership.**
  - [E] A US claims study of PE-acquired offices found submitted charges rose about 3.3%, with
    a shift from preventive toward restorative procedures. Negotiated payments were unchanged.
    ([Nasseh et al., *Health Services Research* 2025, via Dental Economics](https://dentaleconomics.com/macro-op-ed/industry-news/news/55341670/how-does-private-equity-ownership-really-affect-dental-practices)) ✓ (verified)
  - This shows a change in treatment mix, not that the extra treatment was unnecessary.
- **[O] Corporate dentistry in Medicaid.** The 2013 Senate staff report (Grassley–Baucus) found
  "unnecessary treatment on children". It is largely a single-company case (Small Smiles), and
  dental groups disputed generalising from it.
  ([Grassley press release](https://www.grassley.senate.gov/news/news-releases/senators-release-report-dental-clinics-skirt-regulations)) ✓
- **[E~] Practice size points the other way.** US practice-based research network studies
  reported that solo and small-practice dentists chose surgical treatment of enamel-only decay
  more often than large-group dentists. Fee-for-service dentists X-rayed more than salaried
  ones (+9.6 points). Search summaries only.
- **No evidence found** on years in practice, or on any direct comparison of overtreatment
  between DSO-owned and independent practices.

## What online ratings can and cannot tell you

- **No link to outcomes in medicine.** [E] Ratings did not track surgical mortality (Okike 2016, ✓ via Europe PMC full text). [E~]
  Ratings also did not track specialty performance scores (Daskivich et al., JAMIA 2018, 78 physicians). Older studies
  found positive correlations with credential-type measures.
- **[O] Dentists solicit reviews, and dental reviews mostly reflect service.** ProPublica's
  2015 analysis of Yelp health reviews found dentists more often "actively seeking out customers
  to review them" than doctors are.
  ([ProPublica](https://www.propublica.org/article/stay-far-far-away-and-other-things-gleaned-from-yelp-health-reviews)) ✓
- **[O] Fake reviews are now federally banned.** The FTC's final rule (5–0 vote, published
  2024-08-22, effective 60 days after publication) bans incentives conditioned on review
  sentiment.
  ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)) ✓
  This lowers the risk of fake reviews but doesn't remove it.
- **[O~] Platform mechanics (vendor claims; zocdoc.com returned 403 to us):**
  - Zocdoc says it posts "verified" reviews only from patients who booked and visited.
  - Zocdoc orders search results by availability, insurance, location and visit reason.
  - Zocdoc sells "Sponsored Results" placed above the regular results. So Zocdoc's order is
    not a quality ranking, and the tool should re-rank Zocdoc's candidates itself.
  - Yelp's recommendation software leaves some reviews out of the star average.
- **Comparing ratings fairly.** A 4.9 from 8 reviews is weaker evidence than a 4.7 from 400.
  Use the lower bound of the Wilson score interval, or a Bayesian average that pulls
  small-sample ratings toward the local mean.
  ([Evan Miller, 2009](https://evanmiller.org/how-not-to-sort-by-average-rating.html)) ✓

## Data sources and what they allow

| Source | What it gives | Access | Limits | Status |
|---|---|---|---|---|
| TSBDE licensee CSV | All Texas dentists; filter by city, county, zip, specialty, graduation year, school, licence status | Free download, daily refresh | Column list not yet checked | ✓ |
| TSBDE licence search | Disciplinary actions, remedial plans | Web lookup per dentist | No bulk discipline file confirmed | ✓ |
| NPPES (federal NPI registry) | Identifier, practice address, taxonomy (specialty) for every US dentist | Free monthly full file plus weekly updates; Version 2 only since 2026-03-03 | API page didn't render for us | ✓ |
| Google Places API | Rating, review count, up to a few reviews | Paid API | Only place IDs (indefinitely) and coordinates (30 days) may be stored; no scraping | ✓ |
| Yelp Places API | Rating, three ~160-character excerpts | API | 24-hour cache | ✓ |
| Zocdoc | Candidates, availability, insurance, verified reviews | Registered agent or partner only | No copying or republishing | ✓ policy page; terms page 403 |
| NPDB | Malpractice and licensure reports | Not public per practitioner | De-identified public-use file only | ✓ |
| CMS Medicaid/CHIP dental | State-level counts, under 19 | data.gov | Not usable per dentist; last updated 2024-01-05 | ✓ |
| D Magazine Best Dentists | Peer-nominated Dallas list | Public | Peer vote; licence and discipline checked, no outcomes; winners may buy ads | ✓ |
| Texas all-payer claims database (UTHealth) | Claims by provider, in principle | Application | Seen in a snippet only | ~ |
| DSO / ownership | — | Not found | Manual: practice website, "managed by" | gap |

**[O] Scraping law.** A 2022 Ninth Circuit ruling (hiQ v. LinkedIn) held that the federal
computer-access law (CFAA) likely doesn't bar scraping public pages. Breach of a site's terms is
a separate risk.
([EFF summary](https://www.eff.org/deeplinks/2022/04/scraping-public-websites-still-isnt-crime-court-appeals-declares)) ✓
This is a summary, not legal advice. Get advice before building a scraper for Zocdoc or Google.

## Guidelines a patient can check against

- **X-rays (ADA/FDA guidance, 2012 table):**
  - Adults on recall with no cavities and not at increased risk: bitewings every **24–36 months**.
  - Adults with cavities or at increased risk: every **6–18 months**.
  - The guidance supplements the dentist's professional judgment. [O]
    ([FDA](https://www.fda.gov/radiation-emitting-products/medical-x-ray-imaging/selection-patients-dental-radiographic-examinations)) ✓
  - Bitewings every 6 months for a low-risk adult is a flag worth asking about.
  - A 2026 ADA/AAOMR update exists. Our fetch script couldn't read the PDF, so check it for changes.
- **Early decay doesn't always need drilling.**
  - [O] The ADA's 2018 non-restorative guideline covers sealants, fluoride varnish and silver
    diamine fluoride for early lesions.
    ([ADA](https://www.ada.org/resources/research/science-and-research-institute/evidence-based-dental-research/caries-management-clinical-practice-guidelines/evidence-based-clinical-practice-guideline-on-nonrestorative-treatments-for-caries-lesions)) ✓
  - [O] The 2023 restorative guideline endorses selective removal of decayed tissue in most
    moderate and advanced lesions.
    ([ADA News](https://adanews.ada.org/ada-news/2023/june/ada-releases-new-clinical-practice-guideline-on-caries-restorations/)) ✓
  - A dentist who offers "watch and remineralise" for early spots follows current guidance.
    One who drills every spot doesn't.
- **Deep cleaning.** [O~] The ADA's 2015 guideline names scaling and root planing as first-line
  non-surgical therapy for chronic periodontitis. Its diagnostic criteria weren't extracted. A
  deep-cleaning recommendation should come with recorded pocket depths.
- **Shared decision-making.** No questionnaire validated in dentistry was found. SDM-Q-9 and
  CollaboRATE are validated in medicine and can be adapted.

## Proposed scoring model (v0, for DFW)

Three stages. Only stages 1 and 2 can be automated. The weights are starting points chosen from
the evidence strength above. Tune them against real outcomes, such as how often a second opinion
agreed, once the tool has users.

**Stage 1. Candidate pool and hard gates (automated)**
- Start from Zocdoc search results (bookable, in-network, near you), or from the TSBDE CSV
  filtered by DFW counties (Dallas, Tarrant, Collin, Denton) for full coverage.
- Join the sources on name plus address. Use the NPI (NPPES) as the stable ID.
- Exclude any dentist whose TSBDE licence isn't active.
- Exclude a dentist with a disciplinary action for standard of care, fraud or unnecessary
  treatment in the last 10 years. Older or administrative actions lose points instead (stage 2).

**Stage 2. Pre-visit score, 0–100 (mostly automated)**

| Signal | Weight | Source | Evidence | Notes |
|---|---|---|---|---|
| Conservative-care language in reviews: mentions of upselling, pressure, "said I needed X, second dentist said no" (−); "explained options", "didn't push", "watch and wait" (+) | 30 | Review text from Zocdoc, Google or Yelp, read live | [E] JMIR 2020 theme ✓; not validated against outcomes | Classify with an LLM on the fly; store only the derived score. Check that this is allowed under each platform's terms. |
| Adjusted rating (Wilson lower bound or Bayesian average) | 15 | Zocdoc, Google | [E~] weak link to quality | Service quality only; never the main term. |
| Discipline record (not excluded by the gate) | 15 | TSBDE lookup | [O] regulator record | Full points if clean. |
| Posts prices or gives written estimates up front | 10 | Practice website, Zocdoc profile (manual or LLM-checked) | [E~] Gottschalk, unverified | Raise to 15 if the paper confirms the effect. |
| Practice model: independent or small group (+); PE-backed DSO (−) | 10 | Practice website, "managed by" notices (manual) | [E] mix shift (PE); conflicting on size | Low confidence; see disagreements. |
| Review volume and recency (≥ 30 reviews, recent activity) | 10 | Platforms | [O] | Reduces noise and stale profiles. |
| Peer recognition (D Magazine or Texas Monthly lists) | 5 | Lists | [O] peer vote | Small tie-breaker; popularity bias. |
| Availability (very short waits) | 5 | Zocdoc | [E~] short waits went with more overtreatment | Mild penalty for "always same-day"; unverified. |

**Stage 3. First-visit scorecard (patient fills in; score after the visit)**

Each item is yes / no. A "no" on any starred item triggers a second opinion before treatment.
1. ★ You got an itemised written treatment plan with fees, and time to decide (no same-day
   pressure).
2. ★ X-ray frequency matches your risk: low-risk adults are not X-rayed every 6 months
   (ADA/FDA 24–36 months).
3. ★ Early or "watch" spots were offered non-drilling options (fluoride, sealant, monitoring)
   where appropriate (ADA 2018).
4. Each recommendation came with the finding behind it (shown on the X-ray or photo, or pocket
   depths recorded for deep cleaning).
5. Options were explained, including doing nothing, with pros and cons (adapted from SDM-Q-9 or
   CollaboRATE).
6. They welcomed a second opinion and offered your X-rays.
7. No pressure to finance, join a membership plan or prepay.

**Second-opinion rule (automated prompt):** if a new patient with no symptoms is told they need
three or more fillings or crowns, deep cleaning, or anything over about $1,000, the tool suggests
a second opinion from the next dentist on the shortlist before any work starts. Given the 28%
overtreatment rate in the Swiss study, this rule probably protects more than any weight above.
Over time, how often second opinions agree becomes the tool's own quality data.

## Where sources disagree

| Question | Position A | Position B | When each holds |
|---|---|---|---|
| Do corporate or large practices treat more aggressively? | Yes: PE-acquired offices shift toward restorative work and raise charges (Nasseh 2025); Senate report on Small Smiles | No: large groups drilled early decay less than solo dentists (US research-network studies, ~) | A fits PE ownership and Medicaid chains with production incentives. B fits integrated or salaried groups with clinical protocols. Ownership model and pay structure matter more than size. |
| Do online ratings reflect quality? | Positive correlation with credentials and safety measures (older studies, Doyle review, ~) | No correlation with measured outcomes (Okike 2016 ✓, Daskivich 2018 ~) | A holds for credential proxies, B for hard outcomes. Neither is dental. |
| Are Zocdoc advertisers always at the top? | Zocdoc pages describe Sponsored Results "above" regular results | Other Zocdoc help text describes personalised ordering | Unresolved; zocdoc.com blocked our fetches. |

## Outdated or superseded material

- The ADA/FDA radiograph table is from 2012. A 2026 ADA/AAOMR update exists but wasn't read.
- NPPES Version 1 files were retired on 2026-03-03. Use Version 2.
- hiQ v. LinkedIn (2022) is the latest scraping ruling found. Case law moves, so check before building.

## Method and limitations

- Four `researcher` agents, about 15 tool calls each, on 2026-12-09.
- 41 evidence items. 33 quotes matched their cached pages word for word. The other 8 rest on
  search snippets of pages that were blocked, and are marked ~.
- Ten load-bearing claims went to two independent `claim-verifier` agents (see `verdicts/`):
  eight supported, two narrowed (socio-economic effect limited to standard visits; Google also
  allows caching coordinates for 30 days). None were contradicted. The Okike and JMIR 2020
  studies were verified through Europe PMC after jmir.org failed.
- **Blocked:**
  - zocdoc.com (403 on every page)
  - academic.oup.com, houstoniamag.com, healthcaredive.com (403)
  - PMC and PubMed (reCAPTCHA or thin pages)
  - jmir.org (cookie wall)
  - the 2026 ADA/AAOMR PDF (unsupported by the fetch script)
  - the NPPES API page (JavaScript-rendered)
  - Because of these, the ratings-versus-outcome studies, the Zocdoc mechanics and several
    Swiss-study details remain unverified.
- **No DFW-specific evidence** on overtreatment or ownership was found.
- **No dental-specific evidence** that review text predicts overtreatment. That weight rests on
  the theme existing, not on validation.

## Open questions

- Read the full Gottschalk paper (posted prices, waiting times) and the Nasseh paper. Either
  could move 5–10 points of weight.
- Get the TSBDE CSV column list and check whether discipline can be bulk-downloaded.
- Ask Zocdoc about its partner or agent programme terms. Get legal input on storing scores
  derived from platform reviews.
- Find a source for DSO ownership in Texas (state corporate filings, DSO location pages).
- Pilot: score 20 DFW dentists by hand with this model and compare against second-opinion results.
