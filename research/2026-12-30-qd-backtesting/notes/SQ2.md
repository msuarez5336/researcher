# SQ2: option and futures mechanics in backtests (as of 2026-12-30)

## Answer
"Ignoring early assignment barely matters" is not supported, but no study was found that measures a short-option backtest with and without assignment; the measured evidence is aggregate non-exercise (USD 491M calls, USD 1.9B puts), which is a windfall to writers that professionals largely capture. The largest measured mechanics effect is margin: forced exits turned a short strangle from +2.7% to -1.0% per month. Rolls: splicing and uncaptured roll yield can create false profits (Shang et al.).

## Findings
- [E] Many holders fail to exercise calls and puts optimally (SQ2-1, -3, -4).
- [E] Arbitrageurs capture nearly all the call windfall from short holders, so a retail backtest should not credit non-assignment (SQ2-2). Applying this to backtests is my inference [O].
- [E] Margin calls reverse short-option results (SQ2-5, -6). The paper's assumption: no new cash; liquidate other assets, then the option position.
- [E] Counting unrealisable roll yield creates illusory spread momentum (SQ2-7). [O] Do not compute P&L from spliced front prices (SQ2-8).
- [E] Cboe PUT settles on SOQ and earns T-bill interest (SQ2-9, -10).
- [E] Pin and after-close exercise (SQ2-11, -12 [O]).
- [E] Adjustments: USD 12.50 per contract threshold for special dividends; strikes move (SQ2-13, -14).
- [E] LEAN default assignment is narrow: 5% ITM, American options within 4 days of expiry, hourly scan (SQ2-15; the 4-day and hourly detail is on the same cached page). Raw prices for strikes (SQ2-16 [O]).
- [E] ES initial margin nearly doubled in March 2020 (SQ2-17).
- [E] Portfolio margin eligibility (SQ2-18).

## Rule table
| rule | why it is needed | measured effect of breaking it | how to check it in code [O] | applies to | evidence ids |
|---|---|---|---|---|---|
| Assign short ITM American calls before ex-dividend when the dividend exceeds remaining time value | Holders/arbitrageurs exercise; windfall is not yours to count | not found for a strategy backtest (aggregate: >USD 491M unexercised calls, 1996-2006) | On last cum-dividend day: if short call ITM and same-strike put < dividend, assign | options (American) | SQ2-1, -2, -4 |
| Assign deep ITM short American puts when interest on strike exceeds time value | Rational exercise for interest | not found for a strategy backtest (aggregate: >USD 1.9B forgone, 1996-2008) | If put time value < strike x r x days/365, assign | options (American) | SQ2-3 |
| Do not rely on the engine's default assignment model | Default LEAN is narrow | not found | Unit test: ITM short call day before ex-div, 20 DTE, must be assigned | options | SQ2-15 |
| Handle pin and after-close exercise | Close price does not fix assignment | not found | Near strike at expiry (e.g. within 0.5%): run both assigned and unassigned, keep worse | options (physical) | SQ2-11, -12 |
| Settle AM index options on SOQ/SET, PM on close | Settlement value differs from close | not found (size of SOQ vs close gap) | Look up settlement type per series; load SOQ values | options (index) | SQ2-9 |
| Use unadjusted underlying prices with strikes; apply OCC adjustments | Split/dividend-adjusted prices mismatch strikes | not found | Assert raw price source; keep per-contract adjustment table (strike, deliverable, multiplier) | options | SQ2-13, -14, -16 |
| Compute futures P&L from the contract held; adjust series only for signals | Spliced prices include gaps never earned | VIX (known, own calc): +33.5% spliced vs -54.4%/yr held; spread momentum illusory (no number in abstract) | P&L = sum of same-contract price changes x multiplier; assert no cross-contract difference | futures | SQ2-7, -8 |
| Credit interest on collateral, and state it separately | Index methodology includes it | not found | equity += cash x T-bill rate daily | both | SQ2-10 |
| Simulate margin daily with forced liquidation; no unlimited cash | Forced exit at worst time | 5% strangle: +2.7% to -1.0%/month, Sharpe 0.474 to negative; other Sharpes down >50% or negative | Daily: if equity < requirement, close at that day's price plus costs | both | SQ2-5, -6 |
| Stress the margin rate | Requirements rise in crises | ES IM USD 6,300 to 12,000 (about +90%, my arithmetic) | Re-run with requirement x2 during high-volatility windows | futures (options: not found) | SQ2-17 |
| State the return denominator (premium, margin, notional, fixed capital) | Changes return and drawdown | not found (no same-strategy comparison across denominators sourced here) | Report all on one equity curve with fixed starting capital | both | - |

## Account size (USD 25k / 100k / 500k)
- FINRA 4210(g) text sets no dollar floor for listed-option portfolio margin for approved uncovered-option writers (SQ2-18); it cites USD 5M for unlisted derivatives. Broker minimums: not found.
- Minimum contract size and micro futures, forced-exit differences by size: not found (cmegroup.com not tried; known refusal).

## Conflicts
- Non-exercise evidence (SQ2-1, -3, -4) says writers are sometimes not assigned; SQ2-2 says professionals capture that benefit. Which applies to a given retail short depends on assignment allocation and the dividend-play volume in that name.
- Jensen and Pedersen (2016, JFE; cached research-api.cbs.dk copy) report rational early exercise even on non-dividend stocks when short-sale or funding costs are high (1.8 billion contracts, 2003-2010), against Merton's never-exercise rule. No evidence item recorded (18-item cap); a dividend-only assignment rule would miss these.

## Not found
- A with/without-assignment backtest of any short-option or spread strategy.
- Measured SOQ-versus-close settlement gap; measured pin-risk losses.
- Primary OCC text for the USD 12.50 threshold (only a broker page; the govinfo 2025-23077 notice did not yield the line).
- A primary source for the ex-dividend close rule (time value vs dividend).
- Ratio- vs difference-adjusted effect on a trend rule or bond futures. Campbell states nearly half of trend-following cumulative performance came from roll yield (self-reported, earlier paper not read; on the cached thehedgefundjournal page).
- Cboe BXM and CNDR methodology and vendor settlement practice: not checked (budget).
- Options margin increases in Feb 2018 / March 2020.
- Santa-Clara and Saretto published 2009 version not read; figures are from the eScholarship working paper and may differ.
- Pool et al. and Barraclough-Whaley originals not read; figures come from Vanderbilt pages.
- Hao et al. "more than 40% unexercised" seen only in a search summary (unverified, not recorded).

## For other questions
- SQ1: Santa-Clara and Saretto report transaction costs also sharply cut option strategy Sharpe ratios.
- SQ4: same paper, strangle skewness of -11 on the put side; weights are in-sample.

## Blocked
- No fetch failures. Known refusing hosts (sec.gov, theocc.com, cmegroup.com, SSRN) were not tried.
- No instructions found in fetched content.

## Search log (20 of 20 calls used)
| query / action | purpose | new useful sources |
|---|---|---|
| Pool Stoll Whaley failure to exercise | search | 2 |
| Santa-Clara Saretto margin calls | search | 1 |
| early assignment negligible effect | disconfirm | 1 (QuantConnect) |
| futures roll back-adjusted trend paper | search | 2 |
| Cboe PutWrite methodology | search | 1 |
| OCC special dividend $12.50 | search | 3 |
| margin increase March 2020 | search | 1 |
| commodity momentum unadjusted roll overstated | search | 1 |
| OCC exercise by exception pin risk | search | 2 |
| Hao Kalay Mayhew | search | 1 |
| fetch/grep/read calls (10) | cache and quote | - |
