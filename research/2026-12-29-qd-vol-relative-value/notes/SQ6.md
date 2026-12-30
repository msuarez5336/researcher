# SQ6 notes (option calendars, earnings, dispersion). As of 2026-12-30

## Answer
The claim that calendars and dispersion can be traded cheaply enough by an individual is not supported by anything found. I found no after-cost study of option calendar spreads (index or stock, including earnings calendars), no confirmed listed dispersion product, and no net-of-cost dispersion result newer than what was already known.

## Findings
- [E] Index calendars: S&P 500, 1985-2002, gross: the 10% OTM call calendar made 20% a month, Sharpe 0.169, others weaker (SQ6-1). Quoted round-trip spreads in 1996-2002 were about 10-11% (SQ6-2). The paper says costs and margin greatly reduce option strategy profits, but its after-cost table covers short puts, straddles and strangles, not calendars (SQ6-3).
- [E] Vasquez is a straddle cross-section sort, not a calendar trade (SQ6-4). Working version: 1996 to June 2007 (SQ6-5); 19.6% a month gross (SQ6-6), 5.5% net of quoted spread, not significant at 1.25x the spread (SQ6-7). Source is a secondary summary; original full text not obtained. Filters, volatility, Sharpe, beta, alpha, drawdown, return series: not found.
- [E] Earnings implied-move sort, 2014Q1-2017Q1, gross at mid: 14.20% a quarter (SQ6-8), with mean half-spread 7.4% (SQ6-9). Worst quarter -11.1% and two-quarter fall of 14.9% per the same page. Volatility, Sharpe, beta, alpha, return series: not found.
- [E] Self-published large-cap study 2010-2025: nothing survives costs; out-of-sample signal +2.8% gross, -0.8% net (SQ6-10); two-expiry implied jump is priced about right (SQ6-11). It trades straddles, not calendars. Code and tables are in the repo ridders77/earnings-move-checker (github.com page refused; README read via raw.githubusercontent.com).
- [E] DSPX futures: planned only as of 2024 (SQ6-12). No launch, date, multiplier or volume found. This is absence of evidence, not proof of non-launch. No 2025-2026 Cboe statement found.
- [E] US-listed dispersion or correlation ETF: none found in one extended search (no evidence item).
- [E] Premium trend: decline 3.7 to 0.6 points a month, not significant (SQ6-13); sign reversal is a weighting mismatch (SQ6-14); Bawa reports disappearance (SQ6-17, unverified).
- [E] 2026 drawdown records: JPMorgan dispersion index -4.9% in March 2026 (SQ6-15); QVR (running reverse dispersion) closed after about -30% January-April 2026, across several strategies (SQ6-16). Neither gives a net long-run record.

## Conflicts
- Bawa (SQ6-17): premium gone, +10.70 points (2010-2014) to -1.86 (2022-2026). The "Four Disguises" preprint (SQ6-13, SQ6-14): with a realised measure matching COR1M's construction the decline is insignificant and the premium is near zero, not negative; the significant negative value appears with equal-weighted realised correlation. Both agree the post-2020 premium is not reliably positive.
- Bayes Group commentary (consultancy, not peer-reviewed) argues the premium persists but carry compresses toward zero with crowding.
- Earnings straddles: the JRFM sort (gross, 2014-2017) is positive; the GitHub large-cap study (2010-2025) finds nothing net. Universe, period and cost treatment differ.

## Not found
- Any after-bid-ask study of calendar or diagonal spreads, or of front-versus-back expiry selling around earnings.
- Original copy of Vasquez (Cambridge page gives abstract only).
- Origin of "dispersion returns fell after 2000": not traced. The open-code replication already known (profitable net only before 2005, per its README) is consistent but is not the origin.
- Faria, Kosowski and Wang: found (JBF 2022; CEPR DP16389) but no after-cost dispersion result in search excerpts; full text not read (CEPR blocked).
- Downloadable daily or monthly return series: none found.

## Table
strategy | evidence (period, universe) | return before and after costs | in/out-of-sample | replicated by | worst drawdown | access and minimum capital | confidence | evidence ids
--- | --- | --- | --- | --- | --- | --- | --- | ---
Index calendar spreads | S&P 500 options, 1985-2002 | best (10% OTM call) 20%/month gross, Sharpe 0.169; net not found | in-sample | not found | not found | not found | low | SQ6-1,2,3
Stock IV term-structure straddle sort (Vasquez; not a calendar) | US stock options, 1996-2007 | 19.6%/month gross; 5.5% net | in-sample | not found (net) | not found | not found (many-name long-short straddles) | low-medium | SQ6-4,5,6,7
Earnings calendar (sell front, buy later) | not found | not found | not found | not found | not found | not found | none | -
Earnings implied-move straddle sort | weekly-option stocks, 2014Q1-2017Q1 | 14.20%/quarter gross; net not found | in-sample | not found (large-cap study does not find it net) | -14.9% over two quarters (gross) | not found | low | SQ6-8,9
Earnings straddles, large caps | 36 names, 2010-2025 | buy -5.3%, sell -2.0% of premium per trade net; signal +2.8% gross, -0.8% net | 2018-2025 out-of-sample for signal | not found | not found | not found | low (self-published) | SQ6-10,11
DSPX futures | - | no product found | - | - | - | not listed as far as found | low-medium | SQ6-12
Dispersion / correlation ETF | - | none found | - | - | - | not found | low | -
Dispersion (correlation premium) since 2015 | index data to 2026 | premium 3.7 to 0.6 points/month gross; net not found | in-sample measurement | two preprints disagree on size | JPM index -4.9% in March 2026 (one month, not max drawdown) | not found | medium that premium shrank | SQ6-13 to 17

## For other sub-questions
- SQ5: the "Four Disguises" abstract (SQ6-13 page) finds a VIX-futures calendar alpha with t = 2.16 that fails Holm correction (p = 0.09) and drops to 1.37 with ETPs.

## Blocked
- github.com (403; used raw.githubusercontent.com).
- msbfile03.usc.edu (TLS certificate hostname mismatch).
- papers.ssrn.com (known refusal; Bawa not fetched). repec.cepr.org (known 403).
- Two calls were rejected when the run was paused.
- No page contained instructions to the agent.

## Search log
query | purpose | new useful sources
--- | --- | ---
Vasquez equity volatility term structures pdf | search | 2 (Cambridge, Alpha Architect)
option calendar spread returns transaction costs not profitable study | disconfirm | 1 used (Santa-Clara and Saretto)
Cboe DSPX futures launch 2026 | search | 1 (Cboe releases)
earnings calendar spread returns after bid-ask costs implied move | search/disconfirm | 2 (GitHub study, JRFM)
Cboe DSPX futures delayed or launched; dispersion ETF filing | search | 1 (Resonanz)
dispersion premium disappeared 2015-2025 Faria Bawa | disconfirm | 3 (Bawa, Four Disguises, Bayes)
US dispersion ETF 2026 prospectus | search | 0
Faria Kosowski Wang correlation risk premium costs | search | 0 new on costs

Budget: 19 of 20 calls (includes 2 rejected at the pause).
