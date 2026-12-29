# SQ4: cross-sectional and cross-asset option signals (as of 2026-12-29)

## Answer
The evidence does not support "most published option anomalies survive costs": paying the full quoted spread removes most of them, several headline results shrink sharply once look-ahead filters are fixed, and survival mainly depends on execution cheaper than the quotes. Option momentum/reversal and some implied-volatility rankings remain positive in particular studies under favourable cost assumptions, but I found no independent post-publication (2020-2026) after-cost replication of any of them and none shown to work at retail size.

## Findings
- [E] Look-ahead filters inflated published strategies (SQ4-3; SQ4-4 unverified figures 2.27%->0.10% and 1.52%->0.19% a month, gross).
- [E] An average anomaly still shows monthly alpha 0.5%, Sharpe ~0.5 after that correction, per a paper citing it (SQ4-1); in S&P 500 names the average long-short is -0.10% a month, 4 of 18 significant (SQ4-2). Gross.
- [E] Hedge-frequency microstructure bias can create spurious delta-hedged premiums (SQ4-5).
- [E] Effective spreads can be well below quoted (SQ4-6, SQ4-11: 6.6% vs 12.6% on short-dated retail trades; even the effective one is large). [O] The cheapest execution belongs to algorithmic users (SQ4-7).
- [E] Option momentum: fails at full quoted spread, profitable in cost-optimised versions at low-cost assumptions (SQ4-8); composite fragile once stock liquidation is charged (SQ4-9); margin cuts returns 50-55% (SQ4-10).
- [E] Cross-asset: FX option straddle ranking 34% of premium a month after costs, SR 1.03, 5.5% on capital sized at twice max drawdown (SQ4-12, SQ4-13); currency VRP ranking traded in spot/forwards SR 0.61/0.51, 1998-2013 (SQ4-14).
- [O] Zhan et al.: Sharpe above two, survives costs (SQ4-15, search snippet only).
- Margin/fees: SQ4-16, SQ4-17.

## Entry-time filters
- Heston et al.: entry-time-only status of all filters: not found (filter section only glimpsed).
- Garcia and Ares: builds on Duarte-corrected anomalies; own filters: not found.
- FX options, currency VRP, Zhan et al., Muravyev-Pearson: not found.

## Conflicts
- O'Donovan-Yu (known: none of 24 net positive) vs Zhan et al. (survive costs) and momentum authors (survive if optimised). The difference lies in the assumed spread paid and in strategy selection chosen after seeing costs (in-sample).
- Garcia-Ares persistence in the broad universe vs near-disappearance in S&P 500 names (their own paper).
- Muravyev-Pearson effective-spread saving: one third in the working-paper copy, one quarter in the published abstract (search summary).

## Not found
- An independent multiple-testing replication of option predictors beyond O'Donovan-Yu.
- Post-publication or 2015-2026 after-cost tests of implied-minus-realised, idiosyncratic-volatility or option-momentum signals. (Momentum sample ends June 2019.)
- Retail hedging-cost figures; downloadable return series for any strategy (none seen); Heston et al. Table 13 numbers (not extracted before budget ran out).
- Cross-asset commodity or bond volatility against equity volatility with returns and costs.
- Broker portfolio-margin minimum equity; retail uncovered-option margin formula (FINRA page cached, line not extracted).

## Blocked
- None refused during fetches. SSRN known blocked (not tried). CXO Advisory figures are behind a paywall.
- The shared page cache holds an Alpha Architect post on Vasquez term-structure returns (SQ2 topic, not fetched by me).

## Table
| strategy | evidence (period, universe) | return before and after costs | in/out of sample | replicated by | worst drawdown | access and minimum capital | confidence | evidence ids |
|---|---|---|---|---|---|---|---|---|
| Option momentum (straddles) | 1996-2019, US stocks | 3.64%/month before (known); near zero at full spread; optimised versions positive at lower costs | in | not found | not found ("modest relative to mean") | many short and long straddles; minimum capital not found | low-medium | SQ4-8,9,10 |
| Implied vs realised (Goyal-Saretto) | 1996-2005, US stocks | 16.1% gross, 5.5% at 75% spread (known) | in | not found post-publication | not found | not found | low | - |
| Idiosyncratic volatility (Cao-Han) | 1996-2009, US stocks | ~2% mid, ~0 full spread (known) | in | persistence cited by Garcia-Ares (gross) | not found | not found | low | SQ4-1 |
| Average of 18 anomalies | period not captured, US stocks / S&P 500 | alpha 0.5%/month gross; S&P 500 -0.10% | in | not found | not found | not found | low | SQ4-1,2 |
| Zhan et al. predictors | not checked | Sharpe >2, "remain profitable" | not found | not found | not found | not found | low (unverified) | SQ4-15 |
| FX option straddle ranking | period not captured, FX options | 34%/month after costs; 5.5% on capital | in | not found | not found | FX options (institutional OTC data presumably; retail access not found) | low | SQ4-12,13 |
| Currency VRP ranking (spot/forwards) | 1998-2013 | SR 0.61/0.51 after bid-ask | out-of-sample claimed by authors (search summary) | not found | not found | not found | low-medium | SQ4-14 |

## Size facts (USD 25k / 100k / 500k)
Commission up to USD 0.65/contract, USD 1.00 minimum per order (SQ4-16; minimum seen on the cached page, not in the quoted item). Portfolio margin unavailable in IRAs (SQ4-17). Contract multiplier, number of names needed, per-leg spread for current liquid names, and what differs by account size: not found. Arithmetic only, not sourced: decile long-short sorts imply dozens to hundreds of legs a month.

## Search log
| # | query | purpose | new useful sources |
|---|---|---|---|
| 1 | option return predictors replication transaction costs multiple testing | search | 2 |
| 2 | Duarte Jones Mo Khorram option return biases look-ahead | search | 3 |
| 3 | option anomalies disappear after publication transaction costs critique | disconfirm | 2 |
| 4 | cross-asset variance risk premium long-short | search | 1 |
| 5 | Muravyev Pearson trading costs | search | 1 |
| 6 | currency volatility risk premium strategy | search | 1 |
| 7 | option momentum / IV-RV out-of-sample decline after publication | disconfirm | 1 |
| 8 | Duarte et al. pdf | search | 0 |
| 9 | Heston et al. Option Momentum | search | 2 |
| 10 | retail options effective spread 2025 | search | 1 |
Budget used: 20 of 20 (10 searches, 10 fetch/grep/read calls).
