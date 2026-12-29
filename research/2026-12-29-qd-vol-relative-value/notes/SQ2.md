# SQ2: skew and term-structure trades (as of 2026-12-29)

## Answer
No trade in scope is shown to earn after-cost return beyond stock-market exposure on recent data. The index skew premium existed in 1996-2012 and survived bid-ask in one study, but it is largely the variance premium (hedged skew return is insignificant); the stock term-structure straddle sort has a large gross return that shrinks sharply after spreads. No after-cost test of index calendars or earnings calendars was found.

## Findings
- [E] Risk premium is about half the S&P 500 implied skew; same risk as variance premium (SQ2-1). Hedged of variance, skew swap earns an insignificant 0.216% (SQ2-2).
- [E] Unhedged skew premium remains after bid-ask (SQ2-3); net monthly return 4.78% at one rebalancing setting, on an implied-skew base (SQ2-4). The paper's gross comparison figure was not captured.
- [O] Hull and Sinclair: index risk reversals improve an equity portfolio's Sharpe ratio (SQ2-5); no figure or cost treatment in the abstract.
- [E/O, self-reported] RXM: CAGR 2.5%, vol 5.4%, information ratio 0.47, against about 0.31 for S&P 500 (SQ2-6, SQ2-7). My inference: 0.47 is about CAGR/vol and RXM holds a T-bill account, so it is probably not an excess-of-cash Sharpe. The lead should test RXM from its own data.
- [E] RXM enters at VWAP, holds to expiry (SQ2-8); strikes 25-delta, rolled third Friday.
- [E] Vasquez: high-minus-low slope straddles significant (SQ2-9); 19.6% a month gross, 5.5% after bid-ask, insignificant at 1.25x quoted spread (SQ2-10 to 12, secondary summary of the working paper, not the JFQA version).
- [E] Variance term structure: news about future volatility unpriced; realised-variance exposure Sharpe -1.7 (SQ2-13, 14). So a long/short across expiries beyond the front has little premium to collect. Institutional variance swap spreads 1-4% (SQ2-15).
- [E] Johnson: slope predicts variance-asset returns (SQ2-16). A CXO Advisory summary seen only in search results says returns are gross (unverified, not recorded).
- [E] Earnings: long straddle +3.34% from day -3 (SQ2-17). This is buying the front expiry, not a calendar.

## Conflicts
- Skew: SQ2-3/5/6 say tradable; SQ2-2 says it is variance risk under another name. Both hold: unhedged earns, variance-hedged does not. Neither tests alpha against a stock and T-bill mix after 2012.
- Earnings: SQ2-17 (long straddle positive) against the IVolatility figure in the brief (-18.5% at ask/bid, 2021-2026, self-reported). Cost basis, period and holding window differ; SQ2-17's basis was not captured.
- Dew-Becker figures here are from a conference draft; the JFE 2017 version may differ (sample in figures: 1996:01-2013:10).

## Entry-time filters
KNS: not found. Vasquez: not found. Dew-Becker: not applicable/not found. Johnson: not found. Hull-Sinclair: not found. Earnings straddle paper: not found.

## Return series downloadable
RXM daily series is published by Cboe (lead already holds it). None found for the other strategies.

## Table
| strategy | evidence (period, universe) | before / after costs | in/out of sample | replicated by | worst drawdown | access and minimum capital | confidence | ids |
|---|---|---|---|---|---|---|---|---|
| Index skew swap, unhedged | 1996-01 to 2012-01, S&P 500 options | gross not captured / 4.78% a month on implied-skew base; Sharpe, vol, beta, alpha not found | in | not found | not found | needs option strip plus delta hedging; minimum not found | medium that premium existed; low for retail | SQ2-1,3,4 |
| Skew swap, variance-hedged | same | 0.216% gross, insignificant / not found | in | not found | not found | same | medium: no edge | SQ2-2 |
| Index risk reversal (RXM, Hull-Sinclair) | RXM, period not captured | CAGR 2.5%, vol 5.4%, IR 0.47 at VWAP, commissions not found; beta, alpha not found | index backtest | not found | not found (lead computes) | short put plus long call; XSP about $74,000 notional, SPX $742,000; strategy margin not found | low for alpha | SQ2-5 to 8 |
| Stock term-structure straddle long/short (Vasquez) | US stock options, about 386 stocks a month; years not captured | 19.6% / 5.5% a month; Sharpe, vol, beta, alpha not found | in | not found | not found | decile long and short straddles (dozens of names, short side naked); minimum not found | low | SQ2-9 to 12 |
| Index calendar / forward variance | S&P 500 variance swaps, 1996-2013 | forward news premium about zero gross; calendar after costs not found | in | partly consistent with NY Fed work seen in search only (unverified) | not found | institutional variance swaps; listed-option calendar not tested | medium: little premium beyond front | SQ2-13 to 16 |
| Earnings calendar | not found | not found | not found | not found | not found | not found | none | SQ2-17 (related only) |
| Single-stock skew trade | not searched | not found | not found | not found | not found | not found | none | none |

## Minimum size facts
No strategy clearly survives. Brief-supplied: XSP about $74,000 notional, SPX $742,000 (2026-12-28), portfolio margin about $110,000-125,000. FINRA Rule 4210 requires at least $2,000 equity for a margin account (page fetched 2026-12; not recorded as an item). Per-leg spread, commission and naked-put margin: not found. So differences at $25,000 / $100,000 / $500,000 are not sourced beyond the brief's facts.

## Not found
After-cost index calendar spread returns; earnings calendar returns; replication or failure of Vasquez; net-of-cost risk reversal Sharpe; Bali and Murray (not searched directly); AQR risk-reversal figures (search gave none; Israelov et al. 2017 cached but not read); post-2012 skew premium test.

## Blocked
- run.unl.pt/bitstreams/b7ad96e4-... : connection reset
- cdn.cboe.com/.../Cboe_SP_500_Risk_Reversal_Index_Methodology.pdf : 403 (the RXM_Methodology.pdf URL worked)
- www.nber.org/papers/w21182.pdf : 403
- econ.au.dk Price of Variance Risk PDF : 404
- econpapers JFQA v52 i05 URL (wrong issue guess) : 404
- www.cboeoptions.com/micro_options : connection reset
No instructions to the agent were seen in fetched content.

## Other sub-questions
- SQ1: Johnson's slope predicts VIX futures returns (SQ2-16).

## Search log
1. Kozhan Neuberger Schneider skew risk premium (search): KNS PDF.
2. AQR Israelov risk reversal (search): AQR paper, JoIS risk-reversal paper.
3. Vasquez term structure replication (search): JFQA record, Alpha Architect.
4. Skew premium disappears after costs (disconfirm): 1-2 new (Constantinides/NBER, Wallmeier), not read.
5. Earnings calendar spread returns (search): straddle paper; no calendar study.
6. Dew-Becker price of variance risk (search): drafts.
7. Hull Sinclair risk reversal after costs (search): Cboe article, JoIS abstract.
8. Johnson VIX term structure / Dew-Becker update (search): JFQA record, CXO summary.
Budget: 20 of 20 calls.
