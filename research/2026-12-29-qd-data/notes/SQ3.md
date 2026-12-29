# SQ3: errors in option and futures data, and cleaning

## Answer
The likely answer "standard filters remove bad data without biasing results" does not hold as stated. Filters that use information not available at trade time, and noisy quotes feeding returns and hedge ratios, change results by large amounts; unadjusted futures front-month splices can do the same. Quote-level validity rules (positive bid below ask, no-arbitrage bounds) are common, but I found no measurement showing that a full filter set is unbiased.

## Findings
- [E] US option quotes (15:59) and stock closes (16:00) are not synchronous in OptionMetrics; distorts IV spreads, worst in COVID onset (SQ3-1). European stock-option IVs carry dividend errors (SQ3-2).
- [E] Microstructure noise biases option returns, in some cases over 50 bp/day (SQ3-3, working-paper abstract; period and universe not in the quoted text, no costs figure); the adjustment flips the stock-option volatility risk premium sign (SQ3-4, secondhand).
- [E] Simulation: delta-hedged bias grows with hedge frequency (SQ3-5). [O] Earlier "indirect bias is small" result assumes no rebalancing (SQ3-6).
- [E] Look-ahead filtering: Sharpe ratios inflated over 1000% (SQ3-7, secondhand); a strategy claiming >3% a day used same-day average prices (SQ3-8, SQ3-9). Gross monthly returns 2.27% to 0.10% and 1.52% to 0.19% (SQ3-10, UNVERIFIED search summary; gross of costs; authors replicated first; no third-party replication found).
- [O] Practice: drop straddles with spread > 50% of midpoint value; require open interest > 0 only in holding period (SQ3-11, SQ3-12). Index filter list: bid > 0 and < ask, no-arbitrage bounds, open interest > 0, volume > 0, standard expiry and settlement, IV not missing (SQ3-13; only the first rule is quoted).
- [E] Battalio and Schultz: with intraday data, synthetic and actual stock prices barely diverged in the bubble (SQ3-14). The abstract does not itself say earlier findings came from non-synchronous data.
- [E] Futures roll: model rankings invert and Sharpe near 3.0 goes to near zero on roll-free returns (SQ3-15, SQ3-16). Preprint, 17 commodity markets, 2016-2023, out-of-sample holdout and expanding window; costs not checked; not replicated.
- [O] CJS appendix has a no-entry-filter robustness check (SQ3-17, unverified snippet).

## Table
| error | where documented | usual filter or fix, with threshold | measured effect (number, setup) | evidence ids |
|---|---|---|---|---|
| stale or crossed quotes | Hu-Liu appendix | bid < ask; no-arbitrage bounds | not found | SQ3-13 |
| zero bids | Hu-Liu appendix | best bid > 0 | not found | SQ3-13 |
| wide spreads | Heston et al. | drop straddle if spread > 50% of mid value | not found | SQ3-11 |
| noisy prices (bid-ask) in returns | Duarte-Jones-Wang; Molnar | bias correction; lagged delta | >50 bp/day in some cases; VRP sign flips | SQ3-3, 4, 5, 6 |
| option/underlying time mismatch | Wallmeier; Battalio-Schultz | parity-implied underlying (Wallmeier's method section) | IV spread distortion, no number captured | SQ3-1, 14 |
| wrong implied volatilities (dividends) | Wallmeier | recompute from parity-implied dividends | not found | SQ3-2 |
| look-ahead from filtering | Duarte-Jones-Khorram-Mo-Wang | use only information known at entry | 2.27% to 0.10% and 1.52% to 0.19% per month gross (unverified); Sharpe +>1000% | SQ3-7, 8, 9, 10 |
| open-interest filter and sample loss | Heston et al. | OI > 0 in holding period only | sample up to 50% larger | SQ3-12 |
| missing delisted names | not found | not found | not found | |
| corporate-action adjustments | Heston et al. (split adjustment with CRSP, expiry stock price) | split-adjust using CRSP factors | not found | |
| futures roll gaps | arXiv 2612.04031 | fixed-contract, causal Panama or ratio series | Sharpe ~3.0 to ~0; >half of rankings invert | SQ3-15, 16 |
| open-interest lag | already known (brief) | lag OI one day | not found | |

## Conflicts
- Indirect hedge-ratio bias: Duarte et al. find it relatively small without rebalancing; Molnar finds it grows under frequent rebalancing (SQ3-5, 6).
- Filters: they remove real errors but can create look-ahead bias when they condition on information after entry (SQ3-7, 8, 12).

## Not found
- Goyal and Saretto's own filter list and cost results (only that Heston et al. use their straddle strategy as benchmark); no verified GS return figure.
- CJS Appendix B filter thresholds and their effect.
- Any measured effect of delisted names or corporate actions on option results.
- A measured effect of zero-bid or crossed-quote filters taken alone.
- The DJW published Journal of Finance text (only working-paper abstract).

## Blocked
- HTTP 403: www3.nd.edu (Battalio-Schultz PDF), kops.uni-konstanz.de (CJS), academicnewsletter.sufe.edu.cn, core.ac.uk. HTTP 404: erim.eur.nl (truncated URL). CXO article is paywalled.
- No injected instructions seen.

## Out of question
- None.

## Search log
1. DJW noisy prices (search) - several (Molnar, DJW abstract page).
2. look-ahead bias filtering (disconfirm) - DJKM, Rice, CXO, bond preprint.
3. OptionMetrics errors (search) - Wallmeier.
4. futures roll method (search) - arXiv 2612.04031.
5. DJKM pdf (disconfirm) - 1 (SFS page).
6. CJS and Battalio-Schultz (search) - 3, mostly blocked.
7. Goyal-Saretto filters (search) - nothing usable.
8. DJW filters abstract (search) - nothing new.
Fetch and grep calls: 7. Total 15 of 15.
