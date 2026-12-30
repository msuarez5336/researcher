# SQ5: look-ahead size and exit pricing (as of 2026-12-30)

## Answer
Look-ahead from filtering on exit-date information can be very large for some published option strategies, but the headline figures are second-hand: Sharpe 0.5 to above 5 (preprint citing Duarte et al., SQ5-3) and monthly returns 2.27% to 0.10% and 1.52% to 0.19% (search summary of CXO, unverified, SQ5-2). "Standard filters are harmless" is false as a general statement, though the selection bias is reported negligible for liquid ATM options (SQ5-10). No measured rule for zero or very wide quotes at exit was found; only missing underlying data at exit was measured (at most 7 bp a month, SQ5-6).

## Findings
- [E] Two strategies re-examined, with their periods (SQ5-1). CXO's free page withholds the results.
- [E, unverified] Before/after returns (SQ5-2). SQ3 saw 2.27/0.10 in a summary only; it is still absent from the cached free page.
- [E, second-hand] Sharpe 0.5 to above 5 (SQ5-3). This corrects the doubt in SQ3: the preprint's sentence is explicitly about equity options, although the preprint itself studies corporate bonds.
- [O] Cause: filters on exit-date option prices correlate with returns (SQ5-4). The same paper's footnote: such filters remove options that end deep ITM or OTM, which would have lost money for delta-neutral call writers (not recorded as an item).
- [E] Bias is magnified net of costs (SQ5-9; no number read).
- [E] Affects some characteristic premia and the illiquidity premium (SQ5-11).
- [E] Exit data: 676 / 1,010 missing observations (SQ5-5); effect of dropping them at most 7 bp (SQ5-6).
- [O] Fill rule for missing one-month exit: model price plus average spread (SQ5-7).
- [E] Spreads 24% at entry, 57% at exit (SQ5-8).

## Rule table
| rule | why it is needed | measured effect of breaking it | how to check it in code [O] | applies to | evidence ids |
|---|---|---|---|---|---|
| Apply quote filters (bid>0, price floor, no-arbitrage, moneyness, volume) at entry only, using data known at formation; never drop a held position because its exit quote fails a filter | Exit filters remove losers | Sharpe 0.5 to above 5 (second-hand); 2.27% to 0.10% a month gross (unverified) | Freeze the trade list at entry; assert len(exits) == len(entries); diff results with exit filters on and off | options | SQ5-2,3,4 |
| A filter must use only fields announced before formation (e.g. dividends by declaration date) | Later knowledge selects the sample | not found | assert declaration_date <= formation_date for any dividend screen | options | SQ5-4 |
| Apply the exit-filter check to net returns too | Exit filters also lower measured costs | direction only (bias larger net); number not found | Compare measured exit spread with and without filters | options | SQ5-9 |
| Never drop a trade for missing data at exit; use delisting price, then last trade times delisting return | Mergers and delistings are not random | at most 7 bp a month (delta-hedged long-short, 2003-2021) | Count unpriced exits; fail if any are silently dropped | options | SQ5-5,6 |
| State the fill rule for a missing exit quote (hold-to-expiry: exercise value; earlier exit: model price with a spread) | Otherwise the row disappears | not found | Flag every imputed exit; report their share and results under a worst-case price (buy at ask, sell at 0) | options | SQ5-7 |
| Do not use the entry spread as the exit spread | Options drift away from the money | spread 24% entry vs 57% exit (cost effect on returns not isolated) | Cost each exit from exit-date quotes | options | SQ5-8 |
| Treat very high Sharpe as a trigger to audit for look-ahead | Such values accompany the error | Sharpe above 5 (second-hand) | Flag Sharpe above a preset level for manual review | both (futures by analogy, not sourced) | SQ5-3 |
| Point-in-time optionable and futures universe | Survivorship | not found | Universe table keyed by date including delisted names | both | not found |

## Conflicts
- Large bias (SQ5-2,3,11) versus negligible for liquid ATM options (SQ5-10) and at most 7 bp for missing exit data (SQ5-6). These measure different things: exit-date quote filters on broad stock-option cross-sections, selection bias in liquid ATM contracts, and missing underlying data. None contradicts the others.

## Not found
- Full text, slides or replication code of Duarte et al. (OUP 403, ResearchGate 403, SSRN known refusal; author pages list the paper without a file). RFS DOI per search listing: 10.1093/rfs/hhag061, published 2026-06 (not verified on the page). Straddle results and the list of exact filters per strategy.
- Any published comparison of exit at zero vs intrinsic value vs last mid for zero-bid or very wide quotes. Broadie-Chernov-Johannes and Goyal-Saretto exit rules not read. Constantinides-Jackwerth-Savov: whether exit filters are omitted is unconfirmed (Konstanz repository 403). Cboe settlement/zero-bid rules not obtained.
- Effect of using today's stock or optionable list on option or futures strategy results (one search; only non-option equity evidence).

## Blocked
- academic.oup.com (RFS abstract): HTTP 403.
- researchgate.net: HTTP 403.
- kops.uni-konstanz.de: HTTP 403.
- nowpublishers.com: HTTP 403.
- cboe.com PutWrite methodology URL and faculty.chicagobooth.edu CJS URL: HTTP 404.
- ink.library.smu.edu.sg: thin page.
- No instruction-like content found. check_quotes.py not run.

## Search log
| query | purpose | new sources |
|---|---|---|
| Duarte ... Too Good to Be True ... RFS | search | 4 |
| option return data filters look-ahead, with and without | disconfirm / other papers | 2 |
| look-ahead conference paper straddle filter | search | 3 |
| missing / zero bid at exit | search | 0 usable |
| Duarte Sharpe falls after correcting | search | 0 (summary figures only) |
| survivorship, optionable stocks, put writing | search | 0 |
| Constantinides Jackwerth Savov buy side filters | search | 1 (not fetchable) |

Budget: 16 of 16 calls.
