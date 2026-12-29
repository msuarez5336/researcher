# SQ2: what option selling earned after costs (as of 2026-12-29)

## Answer
The evidence read does not support "option selling beats equities on a risk-adjusted basis" as a general statement. Gross backtests show a high Sharpe on the short-volatility piece, but spreads and margin cut it sharply (SQ2-1 to SQ2-3), and net-of-fee funds mostly lagged a beta-matched stock/T-bill mix over 2020-2025 (SQ2-13, SQ2-14). The counter-case is narrower: short weekly strangles net of spread and margin were positive in 2010-2019 but negative in the 2020 test (SQ2-4, SQ2-5).

## Findings
- [E] Spread cost, S&P 500 options 1996-2002: short puts lose 4 to 6.9 points of monthly return on premium, ATM near straddle 4.9 points; far straddles and strangles go to negative Sharpe (SQ2-1, SQ2-2). Margin calls turn the near strangle negative (SQ2-3).
- [E] Li and Miller: strangle about 3% per month on margin net of spread and margin 2010-2019; all averages negative in 2020 (SQ2-4, SQ2-5). The data section gives the sample as P.M.-settled weeklies, Dec 2010 to Dec 2019. Unrefereed conference paper.
- [E] Methodology: PUT sells at 11:30-12:00 VWAP, settles at SOQ, holds 1m and 3m T-bills (page line: "bills account invested in one-month and three-month Treasury bills"), no fees (SQ2-6 to SQ2-8). VWAP includes spread paid in real trades but excludes commissions, so it is less optimistic than mid. BXM also uses VWAP with last-bid fallback; its window was extended to 11:30-13:30 on 2010-11-19 (BXM methodology, cached; not in evidence file). CNDR prices at mid and holds 10x max loss in bills (SQ2-9, SQ2-10).
- [E] Decomposition 1996-2014: covered call excess 5.9% = equity 3.5 + short vol 1.9 + timing 0.5; alpha to S&P 500 1.7%, beta 0.62 (table in same source) (SQ2-11, SQ2-12). Gross of costs as far as read. The sample predates the post-2010 decay reported by Dew-Becker and Giglio.
- [O] AQR proposes hedging the timing exposure; the same paper reports a covered-call Sharpe improving from 0.37 to 0.52 (hypothetical; which of BXM or BXY it refers to is unclear in the two-column cache).
- [E] Funds: 99 options-based funds 2020-01 to 2025-01, all lagged the S&P 500; 86% had smaller drawdowns than the S&P 500, but 81% had worse drawdowns than the beta-matched mix (SQ2-13, SQ2-14).
- [E] GATEX 10y 6.72% vs S&P 500 15.33% to 2026-09-30 (SQ2-15), net expense 0.94% (SQ2-16). Raw comparison, not equal-risk. The factsheet states average volatility of 6.43% since 1987 for Class A; lead should compute equal-risk from price data.
- [E] Expense ratios: JEPI 0.35%, XYLD 0.60% (SQ2-17).
- [E] Contract size: XSP = 1/10 SPX (SQ2-18). Cboe's product comparison (cached) shows about $75,000 notional for XSP and SPY and $750,000 for SPX at an illustrative S&P 500 of 7,500, so one fully cash-secured XSP or SPY ATM put needs about $75,000 at that level: out of reach at USD 25,000.

### Unverified (not in evidence file)
- WisdomTree PUTW became WTPI on 2025-04-04, moving from the Cboe PUT index to the Volos U.S. Large Cap Target 2.5% PutWrite Index (bi-weekly puts), expense ratio 0.44%. Search summary only; wisdomtree.com and businesswire.com returned 403. URLs: https://www.wisdomtree.com/investments/etfs/alternative/wtpi , https://www.businesswire.com/news/home/20250404917068/en
- QYLD expense ratio 0.60% (search summary of etfdb.com only).
- Kownatzki (Pepperdine WP): SPY strangles about 8-11% annualised on 4x initial margin, sell at bid, settle at ask at expiry. Search summary only. https://digitalcommons.pepperdine.edu/cgi/viewcontent.cgi?article=1024&context=graziadiowps
- Morningstar (cached, verifiable; single-stock covered-call ETFs, for SQ3): 20 largest, Nov 2022 to Sep 2026, about $392m pre-fee gains against about $186m expenses; $12.9bn distributed above earnings. https://www.morningstar.com/funds/these-etfs-made-bundle-their-managers
- Wysocki and Slepaczuk (arXiv 2407.13908): S&P 500 option writing with intraday hedging 2018-2023, costs included; search summary says it generally underperformed benchmarks in raw annualised return with VIX-rank sizing. Not opened.

## Table
| strategy | evidence (period, universe) | return before and after costs | in/out of sample | replicated by | worst drawdown | vs underlying at equal risk | access and minimum capital | confidence | ids |
|---|---|---|---|---|---|---|---|---|---|
| Put-writing | Cboe PUT index, 2007-2026 (brief); SC 1996-2002 | PUT 7.0%/yr at VWAP, before fees; spread cuts short-put return 4-6.9 pts/month | index backcast/live mix not established; SC in-sample | not found | -32.7% (brief) | Sharpe 0.5 vs 0.59 (brief) | cash-secured XSP/SPY about $75k at S&P 7,500; WTPI fund 0.44% (unverified) | medium | 1, 6-8, 18 |
| Covered calls | BXM-style backtest 1996-2014, S&P 500 | 5.9%/yr excess gross; net not found | in-sample | global extension by same authors (search summary only); no independent replication found | not found | alpha 1.7%, Sharpe 0.52 (table) vs passive-equity component 0.41 | 100 SPY shares plus call about $75k; XYLD 0.60%, JEPI 0.35% | medium | 11, 12, 17 |
| Short straddles | SC 1996-2002; Li-Miller 2010-2020 | spread costs 4.9 pts/month; net below strangle 2010-19; negative 2020 | SC in-sample; 2020 out | not found | not found | not found | margin; minimum not found | low-medium | 2, 4, 5 |
| Short strangles | same | about 3%/month on margin net 2010-19; negative 2020; margin calls turn near-maturity Sharpe negative (SC) | mixed | not found (SC and Li-Miller differ) | not found | not found | margin; minimum not found | low-medium | 3-5 |
| Iron condors | CNDR methodology only | not found (CNDR returns held by lead; priced at mid) | not found | not found | not found | not found | not found | low | 9, 10 |
| Delta-hedged selling | Eight Myths (hypothetical); Wysocki (not opened) | net figures not found | not found | not found | not found | not found | not found | low | none |

## Conflicts
- Strangles after costs: Santa-Clara and Saretto (monthly-type options, pre-2003, margin calls force exits) find negative Sharpe for near strangles; Li and Miller (weeklies, 2010-2019, spread plus margin) find positive. Both turn bad in stress (2020).
- Covered calls: AQR's 1996-2014 backtest shows positive alpha (1.7%); AQR's 2020-2025 fund study shows most funds lagging beta-matched benchmarks. These differ in period, fees and product design (many funds are not BXM-like).
- Gross index versus funds: index values exclude fees (SQ2-8).

## Not found
- Independent replication of any net-of-cost figure.
- Net-of-cost iron condor study; net delta-hedged return figures.
- BXMX expense ratio; issuer-sourced JEPI, XYLD, QYLD, PUTW/WTPI fee pages.
- Closed or heavily-losing strangle or condor funds (not searched: budget).
- Israelov "Which Index Options Should You Sell?", Broadie-Chernov-Johannes (not opened: budget).
- Share of gross profit removed by spread as a ratio: only SC point differences (Table 9 cached, e.g. ATM far put mean 0.070 mid vs 0.030 bid).
- Peer-reviewed options-ETF study (Hadad, Malhotra, McLeod 2025, Borsa Istanbul Review): host 403; only search summary (lower monthly returns than US equities, 2014-02 to 2023-04).

## Blocked
- 403: cdn.cboe.com/api/global/us_indices/governance/ condor path and resources Cboe_SP_500_Condor path (CNDR_Methodology.pdf worked), jdc.jefferson.edu, wisdomtree.com, businesswire.com, am.jpmorgan.com.
- 429: globalxetfs.com. Thin page: nuveen.com (BXMX).
- No prompt-injection content noticed.

## Search log
| query | purpose | new sources |
|---|---|---|
| covered call ETFs underperform study net of fees | disconfirm | 3 useful |
| option selling returns after bid-ask spread and margin | search/disconfirm | 3 useful |
| Cboe PutWrite BuyWrite methodology VWAP | search | 2 |
| Israelov Nielsen covered calls decomposition | search | 3 |
| options-based funds performance study net of fees | search/disconfirm | 2 |
| WisdomTree WTPI expense ratio | search | 1 |
| XYLD QYLD JEPI BXMX GATEX expense ratio | search | 2 |
| XSP SPX SPY contract multiplier | search | 2 |
| Gateway BXMX JEPI fact sheet | search | 2 |
| delta-hedged index option writing net of costs | search | 1 |

Budget used: 20 of 20.
