# SQ5: VIX futures term-structure tests after 2012, products and costs (as of 2026-12-29)

## Answer
"The basis rule stopped working after 2011" is not established: two tests with data to 2018 (not the simple basis rule) find VIX futures premium or relative-value signals with positive alpha after bid-ask costs, while Aragon et al. find no predictability and a blog finds the basis signal much weaker after 2018. No net-of-cost, post-publication test of the simple basis rule reaching 2019-2026 was found.

## Findings
- [E] Aragon, Mehra, Wahal: no predictability in VIX futures (SQ5-1). Full text not obtained. A search summary (unverified) says the JPM 2020 version (46(7):144-159) also finds time-series momentum unprofitable, especially after risk and transaction costs.
- [E] Van Tassel 2004-2018: relative value against option-implied bound survives bid-ask; annualised Sharpe 0.73 (stock hedge, net) vs 0.51 for stocks and 0.65 for always-short front VX (gross), both in the same text (SQ5-2 to 5). 2010-2018 weekly Sharpe 0.12 net (about 0.87 annualised, derived). Needs option-surface data to build the signal. Table 8 also gives mean 0.14%/week full, 0.16%/week 2010-2018 at 10% volatility, net. Strategy trades better on front two contracts.
- [E] CBS thesis 2006-2018: premium-timed VX beats SPXT and always-short net of spread (SQ5-7, 8). Market beta (CAPM): 0.53 cash/short, 0.16 long/short, 0.07 long/short/cash; CAPM alpha 9.9%, 10.2%, 23.6%; max drawdown 37%, 38%, 35% at 19% volatility. Volatility scaling is ex post; no commissions.
- [E] Basis explanatory power fell after 2018 (SQ5-10, self-reported blog).
- [E] Costs: multipliers (SQ5-11, 12); VX spread about 0.05 point to 2018 (SQ5-6) or 40 bp average (SQ5-9); VXM commission USD 0.25 (SQ5-13, plus second quote on the same page: "USD 0.25 /contract" under "<= 1,000").
- [E] Fees: SVXY/UVXY 0.95% (SQ5-15), SVIX 1.47% (SQ5-16), UVIX 2.19% (SQ5-17), VXX 0.89% (SQ5-18). SVXY -0.5x since 2018-02-27 (SQ5-14).
- [O] Why SVXY was cut: search summaries only (unverified) tie it to the 2018-02-05 spike, to shrink rebalancing needs and the risk of a termination event. The cached ProShares line gives the date, not the reason.
- Downloadable return series: not found for any strategy.

## Conflicts
- Aragon et al. (unpredictable) vs Van Tassel and CBS/Cheng-type signals (predictable). Signals differ: Aragon tests past VIX/futures-price predictability; Van Tassel uses option-implied bounds; CBS uses a model-based ex ante premium. Simon-Campasano basis results (SQ1) are 2007-2011, in-sample.
- Spread: 0.05 point typical (Van Tassel, "recent years") vs 40 bp average over 2006-2018 (CBS).

## Table
| strategy | evidence (period, universe) | return before and after costs | in/out-of-sample | replicated by | worst drawdown | access and minimum capital | confidence | ids |
|---|---|---|---|---|---|---|---|---|
| Past-price / VIX-predictability timing (Aragon et al.) | VX; period not found | not found | not found | not found | not found | VX/VXM; capital not found | low (abstract only) | SQ5-1 |
| Law-of-one-price relative value, stock hedge | VX front contracts, 2004-2018 | weekly SR 0.20 gross, 0.10 net; alpha-to-margin 3.6% gross, 2.6% net per week; beta not found | rolling estimates (pseudo out-of-sample), not post-publication | not found | 16.68% net at 10% vol (8.17% 2010-2018) | VX plus equity hedge and option data; capital not found | medium-low | SQ5-2..6 |
| Same, variance-swap hedge | 2004-2018 | weekly SR 0.42 gross; net not found | same | not found | 6.72% gross | OTC-style hedge, not retail | low for retail | SQ5-2, 4 |
| Cash/short on ex ante premium | VX monthly, 2006-2018 | SR 0.83 gross, 0.78 net; mean excess 15% net at 19% vol; alpha 9.9%; beta 0.53 | out-of-sample forecasts, ex post vol scaling | follows Cheng's method (partial) | 37% | VX/VXM; capital not found | low (thesis) | SQ5-7..9 |
| Long/short on ex ante premium | same | SR 0.70 gross, 0.64 net; mean excess 12%; alpha 10.2% CAPM, 10.8% four-factor; beta 0.16 | same | follows Cheng (partial) | 38% | same | low | SQ5-7..9 |
| Long/short/cash with thresholds | same | SR 1.27 gross, 1.26 net; mean excess 24%; beta 0.07 | in-sample thresholds | not found | 35% | same | very low | SQ5-7, 8 |

## Not found
VXM bid-ask spread; VX commission and CFE exchange fee at a retail broker; any study with net results after 2018 on a basis/roll rule or volatility-ETP timing rule; Aragon sample, rule returns and cost assumptions; return series.

## Blocked
nber.org (403), jpm.pm-research.com (503), asu.elsevierpure.com (403), etfexpress.com (403), cnbc.com (403), ipathetn.barclays VXX page (thin). No page content attempted to give instructions.

## Search log (20 of 20 calls used; 3 searches before the pause are included)
1. search: Aragon Mehra Wahal (paper, JPM version)
2. search: roll-yield out-of-sample with costs (CBS/arXiv/EFMA leads)
3. disconfirm: basis strategy stopped working after 2018 (CBS, blog)
4. search: Aragon JPM author copy (rajnishmehra page, no PDF link captured)
5. search: SVXY -1x to -0.5x (8+ news sources, not cached)
6. search: IBKR VX/VXM commission (IBKR page)
Other 14 calls: fetches, greps and one WebFetch.

For other workers: none.
