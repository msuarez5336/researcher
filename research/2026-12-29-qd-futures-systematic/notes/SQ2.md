# SQ2: Carry across futures markets (as of 2026-12-29)

## Answer
Diversified carry looks strong in the original study (Sharpe 1.49, or 0.95 with a 12-month smoothed signal, apparently gross of costs) but much weaker over long history (0.57, AQR authors). "A premium in every asset class" is positive in point estimates but weak for equity indices (0.17, t = 1.70) and has decayed in one commodity backtest (1.07 to 0.34). Drawdowns cluster in global recessions and liquidity crises (1992, 1997-98, 2007-09).

## Definition
- Carry is the return on a futures position if market conditions do not change (SQ2-7 source, following Koijen et al.). Equity indices: excess dividend yield. Bonds: 10-year term spread. Currencies: short-rate differential. Commodities: slope between nearest and next-nearest contract. (Read from the cached century paper; not a separate evidence item.)

## Findings
- [E] Original within-class Sharpe 0.6-0.9, combined 1.5 (SQ2-1, SQ2-2).
- [E] Skewness: currencies negative (-0.75 to -1.07), commodities mild (-0.41 to -0.83), equities and bonds near zero or positive, diversified -0.22 to -0.53, compared with -1.07 for passive long (SQ2-2, SQ2-3).
- [E] Worst episodes: Sep-Dec 1992, May 1997-Sep 1998, Nov 2007-Jan 2009. Equity, currency and commodity carry fall together then; bond carry does well (SQ2-4, SQ2-5). The quoted text also says currency except Asia. Stock-market coincidence: the paper says these carry legs are long markets that fall more in those episodes; no measured stock correlation was extracted.
- [E] Market beta averages near zero but varies and is at times significantly positive (SQ2-6).
- [E] Long history: Sharpe by class 0.17 to 0.65, all-class 0.57, skew -0.4 (SQ2-7, SQ2-15; the other class figures are in the same cached table, not separate items). Post-sample vs pre-sample not significantly different (SQ2-8). The source also says post-sample carry is about three quarters of the original sample (SQ2-14). AQR sells these strategies.
- [E] Commodity cross-sectional carry decayed after 2014 (SQ2-9).
- [E] Carry plus trend agreement beats either being against, 1960-2014 (SQ2-10, SQ2-11). The paper also says positive-trend can match or exceed positive-carry over many periods. No combined Sharpe extracted.
- [E] Live retail account mixing trend and carry lost 16.3% in 2024-25 (SQ2-12); relative carry held up in backtested rule P&L (SQ2-13).
- [O] Research Affiliates (Masturzo and Suvak, 2026; 83 contracts, 1989-2025) reportedly finds that trend filtered by positive carry has higher Sharpe, but the filter blocked short bonds in 2022 and would block long gold and silver. Read only through search summaries; unverified, no evidence item.

## Conflicts
- Diversified Sharpe 1.49/0.95 (Koijen et al., about 1980s-2011, in-sample) vs 0.57 (AQR authors, 1926-2020). Different samples and construction.
- Equity carry: Sharpe 0.93 (original, 1988-2011) vs 0.17 (long history).
- Decay: no significant post-sample decline in the pooled long-run test (to 2020, all classes) vs a large fall in commodity-only carry 2015-2024.
- Currency post-sample carry is stated to be larger than in the original sample, so decay is not uniform.

## Table
All cells without a source read "not found". "Access and minimum capital" was not researched here (SQ4).

| strategy | evidence (period, universe) | return before and after costs | in/out of sample | replicated by | worst drawdown | access and minimum capital | confidence | evidence ids |
|---|---|---|---|---|---|---|---|---|
| Equity index carry | KMPV, 1988-2011, global index futures; AQR authors, 1926-2020 | gross: 9.9%/yr, SR 0.93 (smoothed 0.61); long run 2.2%, SR 0.17. After costs: not found | KMPV in-sample; long run includes pre-sample | AQR authors (two co-authors overlap: Moskowitz) | size not found; loses in carry downturns 1992, 1997-98, 2007-09 | not found | low to medium | SQ2-2, 5, 15 |
| Bond carry | KMPV (to 2011); AQR, 1926-2020 | gross: 5.1%, SR 0.82 (0.48); long run 2.9%, SR 0.65. After costs: not found | as above | AQR authors (overlapping) | size not found; does well in carry downturns | not found | medium | SQ2-2, 5, 7 |
| Currency carry | KMPV (to 2011); AQR, 1974-2020 | gross: 5.3%, SR 0.68 (0.55); long run 2.8%, SR 0.42. After costs: not found | as above; post-sample larger than original | AQR authors (overlapping) | size not found; crashes, skew -0.6 to -1.07 | not found | medium | SQ2-2, 3, 7 |
| Commodity carry | KMPV (to 2011); AQR, 1926-2020; blog, 28 futures 2000-2024 | gross: 11.7%, SR 0.62 (0.67); long run 4.6%, SR 0.28. Net (2 bp/side as I read it): SR 0.34 over 2015-Mar 2024 | 2015-24 out of sample for the rule | partial; blog not replicated | size not found | not found (see SQ3) | low | SQ2-2, 7, 9 |
| Combined carry | KMPV; AQR 1926-2020 | gross: 7.3%, SR 1.49 (4.8%, 0.95); long run 2.6%, SR 0.57. After costs: not found | as above | AQR authors (overlapping) | three episodes above; depth not found | not found | medium that positive, low on size | SQ2-1, 2, 4, 7, 8 |
| Carry with trend | 1960-2014, four classes (Wharton-hosted paper); Carver live 2024-25 | SR not extracted; Carver -16.3% net, tax year to Apr 2025 (mixed rules) | in-sample; live for Carver | not found | Carver about 17% mid-Jul to end-Sep 2024 (read on the page, not a separate item) | not found | medium on direction, low on size | SQ2-10, 11, 12, 13 |

Per-row extras:
- Correlation with stocks: not found (KMPV reports near-zero average beta, SQ2-6).
- Latest period: AQR series ends Nov 2020; commodity blog ends Mar 2024; Carver to Apr 2025.
- 2008: inside the Nov 2007-Jan 2009 downturn (all classes; bonds did well). 2020, 2022, 2024-2026 returns for pure carry: not found.
- Effect of adding to a stock portfolio: not found.

## Not found
- Any post-publication (after 2012/2018) test of the full cross-asset carry portfolio through 2024-26.
- Net-of-cost figures for the cross-asset portfolio; maximum drawdown depth; correlation with equities; pure carry returns in 2020, 2022, 2024-26.
- The published JFE 2018 version of Koijen et al. was not read; numbers are from an author-hosted draft and may differ.
- Roll-adjustment method was not checked in the blog or the Wharton-hosted paper.
- Authors of "Carry and Trend in Lots of Places" were not checked.

## For other workers
- SQ3: the same blog (delphicalpha, 2026-10-23) reports basis momentum Sharpe 0.92 for 2015 to Mar 2024.
- SQ4: Carver's 2024-25 all-in costs were about 0.9% of capital (qoppac, 2025-04).

## Blocked
- nber.org (w20433): 403. advisorperspectives.com (www, files, api): 403. researchaffiliates.com PDF: thin by script, 403 by WebFetch; the article page returned no text. assets.super.so (Baltas "Optimising Cross-Asset Carry"): 404.
- No content tried to issue instructions.

## Search log
| query or action | purpose | new useful sources |
|---|---|---|
| KMPV "Carry" NBER | search | 2 |
| carry strategy decay out-of-sample replication | disconfirm | 0-1 |
| carry and trend combined futures 2025 | search | 1 (RA) |
| Baltas/Baltussen carry out-of-sample, skewness criticism | disconfirm | 1 (Baltas, 404) |
| carry factor live performance since 2013 | search | 1 (century paper) |
| Carver carry vs trend 2025 | search | 1 |
| "should trend follow carry" 83 contracts | search | 1 (Wharton paper) |
| cross-asset carry out-of-sample 2012-2024 | disconfirm | 1 (blog) |

Budget used: 20 of 20.
