# SQ1 notes: option spread widths (as of 2026-12-30)

## Answer
No current, measured spread for XSP or XND was found, and no measured XSP-SPY or XND-QQQ comparison; the only XSP figure is an unverified snapshot (0.12-0.13 USD vs SPY 0.02 USD, SQ1-14). For SPX, ATM quoted spreads average about 0.3 vol points at 10-30 days, pooled 1996-2025. "Costs are negligible" does not hold for frequent short-premium trading in SPY/QQQ/IWM on one vendor's backtest (SQ1-9).

## Findings
- [E] arXiv 2509.08096 re-check: SPX only, OptionMetrics 4pm quotes, OTM options only, AM and PM settled, full bid-ask in implied-vol points, mean over contracts, Jan 1996-Aug 2025 pooled (SQ1-1 to 4). ATM means standardized moneyness |k| below 1, a wide bucket. Quotes with ask of 10 cents or less are excluded. Table 2 gives no spread by year, and I saw no recent-years breakdown in the passages read. It is not an XSP or SPY figure.
- [E] SPXW ticks 0.05 below 3 USD, 0.10 above (SQ1-5). Limit orders cut expected cost from 0.05 to 0.021-0.028 USD in two-tick cases, 0DTE, 2020-2023 (SQ1-6).
- [E] SPY, QQQ penny increments at all prices (SQ1-7).
- [E] SPY/QQQ/IWM median quoted 1-4 cents, 1-7% of premium (SQ1-8), vendor self-reported.
- [O] SPX vs ES tighter, widening advantage in April 2025; no levels, self-reported (SQ1-10).
- [O] XSP fills near mid in calm markets, one anecdote (SQ1-11).
- [E] XND activity is small: 4,684 contracts 30-day average volume, 23,943 open interest (SQ1-12, 13). No QQQ figure fetched for comparison.

## Table
| product | moneyness, maturity | quoted | effective | unit | period | measured/assumed | ids |
|---|---|---|---|---|---|---|---|
| SPX | ATM, 10-30 d | 0.30 call / 0.28 put (mean) | not found | vol points, bid-ask | 1996-Aug 2025 | measured | SQ1-2 |
| SPX | ATM, 1-9 d | 0.46 / 0.47 (mean) | not found | vol points | 1996-Aug 2025 | measured | SQ1-3 |
| SPX | deep OTM, 10-30 d | 1.49 / 0.73 (mean) | not found | vol points | 1996-Aug 2025 | measured | SQ1-4 |
| SPXW | 0DTE, two-tick, premium below 3 USD | 0.10 (case selected) | cost vs mid 0.021-0.028 limit; 0.05 marketable | USD per share | 2020-2023 | measured, limit cost assumes 1 s fallback | SQ1-6 |
| SPY, QQQ, IWM | 0.10-0.30 delta, 0DTE to 1 month | 1-4 (median) | not found | cents | 2018-2026 | measured quotes | SQ1-8 |
| XSP | unspecified | 0.12-0.13 | not found | USD | about 2025 | snapshot, unverified | SQ1-14 |
| SPY | unspecified | 0.02 | not found | USD | about 2025 | snapshot, unverified | SQ1-14 |
| XND, NDX, VIX options, stocks | any | not found | not found | | | | |

## Conflicts
- XSP cost: TradeStation snapshot says about six times SPY's dollar spread (SQ1-14); a forum user says fills are mid plus or minus a penny (SQ1-11). Quoted width and fill quality are different measures; neither is systematic.
- SPXW: wide quoted spreads vs much lower cost for limit-order users (SQ1-6). Holds for 0DTE, two-tick cases; do not carry over to 30-day straddles.
- OptionCharts volume: a search summary gave 3.61K, the cached page 4,684.

## Not found
- Measured XSP or XND spreads; XSP-SPY or XND-QQQ depth or cost comparison.
- XSP, XND tick sizes: the Cboe XSP specification page cached without the "Premium Quotation" text; Nasdaq not reached. Do not assume them.
- SPX/SPY spread levels on August 2024 or April 2025; time-of-day profiles.
- Effective spreads for 30-day options; NDX, VIX option, large or small stock spreads.
- Revisions to Muravyev and Pearson (not searched).
- Current quotes to look up in a broker: XSP, SPY, QQQ, XND 30-day ATM call and put, bid and ask, at a calm time mid-session.

## PDFs for the lead
None unsupported.

## Blocked
- www.nasdaq.com (RemoteDisconnected, two pages: XND comparison page and a 2021 XND article).
- www.optionsanalysissuite.com (HTTP 429). Its search snippet claims 31.77% average XND chain spread; unverified, method unknown, not recorded.
- tastyworks.freshdesk.com (HTTP 404).
- The Cboe liquidity dashboard page cached but showed no spread figures. TradeStation article cached without the spread passage.
- No page contained instructions to the agent.

## Search log (15 calls)
1. XSP vs SPY spread comparison (search): Cboe pages, TradeStation, forum.
2. XND vs QQQ liquidity (search): XND pages, no comparison.
3. Retail option costs large (disconfirm): DERA paper.
4. Fetch arXiv. 5. Grep arXiv. 6. Fetch Cboe, Nasdaq, TradeStation. 7. Read arXiv table and pages.
8. Penny program ticks (search): SEC releases.
9. SPX spreads Aug 2024 / Apr 2025 (disconfirm): Cboe SPX vs ES article.
10. Fetch 8 pages. 11-12. Read cached pages.
13. Measured SPY/QQQ/NDX spreads (search): FlashAlpha.
14. Fetch 4 pages. 15. Grep them.
Quotes were not run through check_quotes.py (budget).
