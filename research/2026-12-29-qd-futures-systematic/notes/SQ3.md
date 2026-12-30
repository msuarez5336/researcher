# SQ3: commodity term structure, basis and calendar spreads (as of 2026-12-29)

## Answer
The best-supported signal is the cross-sectional basis/carry sort: the long-short version stayed significant in 2005-2025 (gross, 5.98% a year), with stock beta near zero over the full sample. Momentum and basis-momentum look strong to 2018, but that evidence is in-sample and largely pre-dates 2015; I found no verified net-of-cost, out-of-sample result after 2010 for any signal except seasonals (which failed to beat a long benchmark) and index-roll front-running (gone by 2004-2010). "Published commodity signals still work" is therefore only partly supported.

## Findings
- [E] Long-short carry: 5.20% a year, Sharpe 0.46, 1871-2025; 5.98% in 2005-2025; beta -0.03 (SQ3-1, 2, 3). Costs not stated.
- [E] The time-series use of average carry stopped working in 2005-2025 (SQ3-4).
- [E] Basis, momentum, basis-momentum net Sharpe 0.69, 0.62, 0.81 over 1970-2018 (SQ3-8, 9, 10). Hedging-pressure level sort is weak: 0.14 net (SQ3-11).
- [E] Basis nearby-contract effect large only pre-1986 in one 21-commodity sample (SQ3-6).
- [E] Basis-momentum calendar spreads about 4% a year, gross, 1960-2014 (SQ3-7); [O] authors say returns survive costs (SQ3-20). The cost estimate is for large trades at a 4.4 bp half-spread, not retail.
- [E] Position changes (liquidity provision) predict returns, about 9% annualized, 1994-2014 (SQ3-12, 13). It needs weekly trading on CFTC data; net of cost not checked.
- [E] Inventories drive basis and momentum returns (SQ3-14); 1969-2006.
- [E] Gorton-Rouwenhorst held up in 2005-2014 (SQ3-16).
- [E] Index-roll front-running: no profit after costs post-2004 (SQ3-17); ETF roll dates attract liquidity (SQ3-18).
- [E] Seasonals 2016-2024 out of sample: no robust outperformance (SQ3-19).
- [E] Long-only commodities: 0.29 correlation with stocks, 0.47 post-2004 per the same paper's text (SQ3-5; the 0.47 is in Table 7 discussion, not quoted).

## Table
Returns are annual. "Net" means after the study's assumed costs. No row has a result for 2008, 2020, 2022 or 2024-2026 separately (not found), and no row has a figure for adding the strategy to a stock portfolio (not found).

| strategy | evidence (period, universe) | return before / after costs | in/out of sample | replicated by | worst drawdown | access and minimum capital | confidence | ids |
|---|---|---|---|---|---|---|---|---|
| Basis / roll yield (long-short) | 1871-2025, 230 contracts; 1970-2018 | 5.20%, SR 0.46 / not stated; 13.76%, SR 0.81 / SR 0.69. After 2005: holds gross (5.98%, to 2025). After 2010: not found separately | mostly in-sample; 2005-2014 out-of-sample vs Gorton-Rouwenhorst | Several studies (Qiao-Rouwenhorst, EDHEC, Bhardwaj et al.) | not found | minimum capital not found | moderate | 1,2,3,6,8,16 |
| Carry level as timing signal | 1871-2025 | not applicable; no predictive power 2005-2025 | subsample test | not found | not found | not found | moderate (that it stopped) | 4 |
| Hedging pressure (level) | 1970-2018; 1969-2006 | 4.95%, SR 0.24 / SR 0.14. After 2005/2010: not found | in-sample | GHR reject its importance | not found | not found | low | 11,15 |
| Hedging pressure (position changes) | 1994-2014, 26 US commodities | about 9% / not stated. After 2010: not separately verified | in-sample | Marechal (J. Futures Markets 2023) revisits; result not read | not found | weekly trading; capital not found | low for retail | 12,13 |
| Inventories | 1969-2006, 31 commodities | not found / not found | in-sample | not found | not found | needs inventory data; basis is the usual proxy | moderate as explanation, none as standalone trade | 14 |
| Momentum across commodities | 1970-2018 | 14.93%, SR 0.72 / SR 0.62. After 2010: not found | in-sample | Boons-Prado (to 2014) | not found | capital not found | low-moderate today | 9 |
| Basis-momentum | 1960-2014; 1970-2018 | 16.36%, SR 0.93 / SR 0.81. After 2010: not found | in-sample; authors report a cross-section out-of-sample test | EDHEC (overlapping data) | not found | capital not found | low-moderate today | 10,20 |
| Calendar spreads (basis-momentum) | 1960-2014, 21 commodities | about 4% gross / about 4% minus costs (not computed for spreads). Larger post-1986; after 2005/2010: not found | in-sample | not found | not found | spread orders are one trade; spread margin and retail cost not found | low | 7 |
| Seasonal | 2016-2024, 15 commodities | DVR/SSA variants vs long benchmark (benchmark SR 0.19, max DD -41.4%) / costs included. Holds after 2010: no robust evidence | out-of-sample | single preprint | strategy drawdowns "deep", figure not extracted | capital not found | moderate that it is unproven | 19 |
| Index-roll front-running | GSCI roll, to 2010 | positive before 2004 / no profit net 2004-2010 | pre/post split | direction consistent with Bessembinder et al. liquidity evidence | not found | not found | moderate that edge is gone | 17,18 |

Correlation with stocks: published here only for long-short carry (beta -0.03, SQ3-3) and long-only commodities (SQ3-5). Latest period end date: carry 2025; the others 2018 or earlier.

Account size (USD 25k / 100k / 500k): no source found. My inference, not evidence: a cross-sectional sort holds several long and short contracts across many commodities, so the published returns are unlikely to be reproducible at USD 25k; SQ4 should size this.

## Conflicts
- Basis: Boons-Prado find the nearby effect weak after 1986 (21 commodities, portfolio of 4 per leg); Qiao-Rouwenhorst find the median-split carry spread significant in 2005-2025 (broader universe, two halves). Universe and sort breadth differ.
- Hedging pressure: GHR reject it; Kang et al. say level tests mix two opposing premia; EDHEC finds a small level premium.
- Qiao-Rouwenhorst is a December 2026 conference draft, not peer reviewed; its carry is interest-adjusted and its returns are gross.
- Long-only correlation: Gorton-Rouwenhorst reported negative; Qiao-Rouwenhorst report positive 0.29.

## Not found
- Verified net-of-cost, post-2014 out-of-sample test of basis, momentum, basis-momentum or hedging pressure.
- Results by year (2008, 2020, 2022, 2024-2026), worst drawdowns, effect of adding to a stock portfolio, retail minimum capital.
- Szymanowska et al. "Anatomy of commodity futures risk premia": no open copy retrieved; known here only as cited by Boons-Prado. Not verified.
- CFTC positioning research newer than the Bessembinder ETF study.

Unverified leads (search summaries only, no evidence item):
- Mou, Front-Running the Goldman Roll (https://papers.ssrn.com/abstract=1716841): roll price impact cost investors about 3.6% a year in the earlier period.
- Bloomberg-published back-test of a GSAM commodity carry index, 2000 to June 2022: 4.4% excess, SR 1.02, drawdown -8.1% (https://www.bloomberg.com/professional/?p=109684, fetch refused). Seller's figure.
- A secondary write-up of Jung and Uhl reports a weaker slope-signal alpha since 2010 (0.17% vs 0.42% a month), not statistically conclusive (source page on alphaarchitect.com, which refuses requests).
- A non-peer-reviewed GitHub replication (2002-2026) reports weak momentum and carry after costs (https://github.com/Techno-Quant10/Commodity-Factor-Investing, fetch refused). Worth a look if the lead can reach it: it bears directly against the likely answer.

For SQ1: an arXiv paper on the post-2009 trend break was already in the shared page cache; not used here.

## Blocked
403: nber.org (w21243, w13249 PDFs), acfr.aut.ac.nz, github.com, core.ac.uk (4832758), bloomberg.com. Connection reset: run.unl.pt. No prompt-injection content seen.

## Search log
| query | purpose | new useful sources |
|---|---|---|
| carry momentum premia disappeared after financialization | disconfirm | 3 |
| Bhardwaj Gorton Rouwenhorst ten years later | search | 1 |
| basis-momentum calendar spread out-of-sample 2024 2025 | search | 1 |
| index roll front-running profits disappeared | disconfirm | 2 |
| Kang Rouwenhorst Tang hedging pressure | search | 2 |
| factor decay transaction costs 2010-2023 | disconfirm | 1 |
| seasonal calendar spread data snooping | search | 2 |
| Bessembinder ETF roll / Irwin index roll | search | 1 |
| factor premia weak since 2014 (extended) | disconfirm | 3 |
| curve carry index 2020 2022 2025 equity correlation | search | 1 |

Budget: 20 of 20 tool calls used. Quotes were copied from cached text; check_quotes.py was not run by this worker.
