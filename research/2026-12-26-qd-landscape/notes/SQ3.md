# SQ3: strategy families and evidence on returns (as of 2026-12-29)

## Answer
"Vol selling and trend/carry have durable returns" holds only with qualifications. Long-sample support exists (SQ3-2, -4, -8), but index-option alpha is reported as indistinguishable from zero over the last 15 years (SQ3-1) and the SG Trend Index had its second-largest drawdown in 2024-25 (SQ3-5). No clear missing family met the gap rule with verified evidence; cross-sectional option strategies are a provisional gap.

Only SQ3-2, -4 and -11 are verified against cached text. The other 12 items come from search summaries, so their "quote" fields may be paraphrases and must not be presented as quotations. The budget ran out before the cached pages' long lines could be read.

## Table
| family | best evidence (period, universe, costs, in/out of sample) | sign of fading | main risk | planned project / gap | ids |
|---|---|---|---|---|---|
| Selling volatility / options | PUT index 1986-2015 vs S&P 500, index level, costs not found, live/backfill split not found | Index-option alpha about zero over past 15 years | crash losses (drawdown figure not found) | VRP and option selling | 1,2,3 |
| Vol relative value (skew, term structure, dispersion) | dispersion on S&P 100 options; period, costs not found | dispersion weaker after 2000 (second-hand); skew not found | correlation spikes | Vol relative value | 15 |
| Cross-section of option returns | review article: not found | not found | option spreads (not sourced here) | gap (provisional) | none |
| Futures trend following | time-series momentum from 1880, multi-asset backtest; costs not found | SG Trend -20.4% May 2024-May 2025; statistical critique | long drawdowns | Systematic futures | 4,5,6 |
| Futures carry / roll yield | many asset classes; period, costs not found | not found | not found | Systematic futures | 8 |
| Futures spreads / arbitrage | exchange arbitrage durations 2005-2011; return figure not found | shorter windows; profit trend not found | latency competition; leverage in Treasury basis | Systematic futures (spreads); Treasury basis: rates and credit | 14 |
| Option market making | not found | not found | not found | Option MM and flow | none |
| Option flow / dealer hedging signals | OVI, PHLX, before costs; sample dates not found | not found | costs | Option MM and flow | 11,12 |
| Crypto funding / basis | BIS carry study, period not found; Nov 2026 basis snapshot | basis 4.1-5.1% vs 5.0-6.1% a month earlier (one month only) | price crashes after high carry | Crypto derivatives | 9,10 |
| Machine learning | anomaly strategies (equities, not derivatives), post-2005, net of costs | large loss of return after costs and decay | overfitting, costs | Machine learning | 13 |

## Findings
- [E] Index-option alpha has faded in the last 15 years (SQ3-1). The same search summary says synthetic options over 100 years never carried negative alpha; read the paper before leaning on either.
- [E] Cboe's own index comparisons favor option writing (SQ3-2 self-reported, SQ3-3).
- [E] Trend: long backtest positive (SQ3-4, AQR runs these strategies); recent live index drawdown large (SQ3-5).
- [O] Time-series momentum may be statistically weak (SQ3-6).
- [E] Published stock predictors decay after publication (SQ3-7). This is context only: no derivatives-specific post-publication study was found.
- [E] Carry across asset classes (SQ3-8); crypto carry large, unstable, crash-prone (SQ3-9, -10).
- [E] Flow and gamma signals exist, gross of costs (SQ3-11, -12).
- [E] ML returns shrink after costs and decay (SQ3-13).

## Gaps in the planned list
- Cross-section of option returns: no planned project names it (nearest: vol relative value or machine learning). A search summary mentioned a 1996-2020 US equity option machine-learning study with profits after costs, but its URL could not be identified among the results, so it has no evidence item. Provisional.
- Low-latency arbitrage is treated as distinct (SQ3-14) but no return figure was obtained, so it does not meet the gap rule.
- No other family outside the list was found. The search for omitted families was not exhaustive.

## Conflicts
- Vol selling: Cboe long-sample index results (SQ3-2, -3; samples ending 2015 or about 2021, index level) versus Dew-Becker and Giglio (SQ3-1; alpha, last 15 years). Raw and risk-adjusted index returns can be positive while CAPM alpha is near zero.
- Trend: AQR long backtest (SQ3-4) versus Huang et al. asset-by-asset tests (SQ3-6) and the 2024-25 drawdown (SQ3-5). The disagreement depends on portfolio versus single-asset testing (my reading, not sourced) and on horizon.

## Not found
Review article on the cross-section of option returns; option market maker profitability; decay of option-flow signals; calendar spread return decline; disappearance of the correlation risk premium; PUT/BXM performance since 2010; year-end 2025 SG Trend figure; returns for Treasury basis or HFT arbitrage; maximum drawdown figures for PUT; costs for most headline figures. Replication status was not established for any item (McLean-Pontiff and the carry paper are widely cited, not checked here).
Note: SQ3-15's attribution of the summary text to that PDF is inferred from the search result list. SQ3-12's authors were not confirmed (the search summary's attribution looked wrong). SQ3-6 date is from the summary. SQ3-13 and -14 dates are approximate to month from the venue or issue.

## Blocked
- fetch_page.py returned "unsupported" for every PDF except the BIS one: chicagofed.org, fairmodel.econ.yale.edu, gwern.net, aeaweb.org, arxiv.org/pdf, www3.nd.edu.
- No host refused a request in this run. Known refused hosts were not retried.
- No instructions found in fetched content.

## Search log
(new sources = roughly how many results bore on the question)
1. vol selling decline (disconfirm): 3
2. trend following and criticism (disconfirm): 3
3. option predictability post-publication (disconfirm): 3
4. BIS crypto carry and decline: 2
5. carry and calendar spreads: 1
6. dispersion and VIX term structure: 3
7. option flow, gamma, market maker: 4
8. ML costs and arbitrage: 3
9. Cboe PUT/BXM and arbitrage: 2
10. McLean-Pontiff and SG Trend drawdown (disconfirm): 3
11. HFT arbitrage and Treasury basis: 3
Plus 3 fetch_page batches and 1 grep. Budget used: 15 of 15.

## For other questions
None.
