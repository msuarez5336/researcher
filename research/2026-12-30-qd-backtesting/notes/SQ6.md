# SQ6 notes: formulas and validation gaps (as of 2026-12-30)

## Answer
The SR0 expression is confirmed by a second readable source (SQ6-1). Passing DSR does not prove an edge and failing it does not disprove one: in self-reported simulations it rarely passed noise but had low power (SQ6-3 to SQ6-5), and it sees only the trials and returns it is given [O]. Purging matters greatly against shuffled splits in one synthetic test (SQ6-7, 8); no measured CPCV figures, paper-trading length or historical futures before/after-cost comparison was obtained.

## Findings
- [E] SR0 = mean_null + sd(trial SR) * ((1-g) Z^-1[1-1/N] + g Z^-1[1-1/(N e)]); DSR = PSR(SR0) (SQ6-1, SQ6-2). Matches the reconstruction with mean_null = 0. Both are library code/docs, not a Lopez de Prado paper. fynance takes per-observation Sharpe.
- Effective N: no formula quoted. [O, my inference] procrustes reports 118 rules, average correlation about 0.5, adjusted to about 60; this agrees with N = rho + (1-rho)M (= 59.5), supporting SQ4-5 but not proving it.
- [E, self-reported] DSR size and power (SQ6-3, 4, 5, 6). Power at true Sharpe 2: 77% (N=118), five-year setting per README.
- [E] Leakage (SQ6-7, 8, 9): large effect comes from shuffling; contiguous unpurged folds showed only +0.004 vs +0.000, so the purge effect there is small. Synthetic, 1-NN, preprint.
- [O] CPCV beats walk-forward (SQ6-10); summary only.
- [E] Cost assumptions by era (SQ6-11, 12); these are assumptions, not measured costs. Hurst et al. say in the original (fairmodel.econ.yale.edu/ec439/hurst.pdf) that B1 costs are proprietary 2012 estimates, and that roll costs are not in the simulation; the column layout prevented a clean quote.

## Rule table
rule | why it is needed | measured effect of breaking it | how to check it in code | applies to | evidence ids
--- | --- | --- | --- | --- | ---
Deflate Sharpe for trials (SR0 then PSR) | best of N noise looks good | PSR(0)>95% in 90% of noise runs vs DSR none (self-reported) | [O] code SQ6-1 expression; per-observation SR; empirical variance of trial SRs | both | SQ6-1, 2, 6
Treat a DSR fail as "not shown", not "no edge"; a pass is not proof | low power | power 11-15% at true Sharpe 1 (self-reported) | [O] simulate power for own N and sample length | both | SQ6-3, 4, 5
Never shuffle time series folds | overlapping labels leak | spurious IC +0.318 vs 0 (synthetic) | [O] assert contiguous, time-ordered test blocks | both | SQ6-7
Purge (gap >= label/holding horizon) | train labels overlap test | unpurged contiguous +0.004 vs purged +0.000; walk-forward with gap +0.017 is not an omission test | [O] drop training rows within H of the test block | both | SQ6-8, 9
Embargo after test block | serial dependence | not found | [O] also drop rows for h bars after test end | both | not found
CPCV in addition to walk-forward | one path only | not found (direction only) | [O] path-wise Sharpe distribution | both | SQ6-10
Paper-trade before real money, fixed length | - | not found for options or futures | - | both | not found
Run futures strategies gross and net, costs by era and asset class | old-era costs higher | effect on the same strategy: not found | [O] deduct one-way bp per trade, plus roll cost separately | futures | SQ6-11, 12

## Conflicts
- DSR on noise: both toolkits find it very conservative (0-1.2% passes). The cost is power; a null-distribution threshold had higher power (32% vs 11-15%) at 5.3% false positives.
- "CPCV beats walk-forward" (SQ6-10, synthetic) is not contradicted, but SQ6-8 compares different things (IC bias, not strategy selection).

## Not found
- Measured Arian et al. figures (only summaries; scribd and studylib pages partial).
- Primary source defining purging and embargo (Lopez de Prado 2018 book not read); measured effect of omitting an embargo.
- Peer-reviewed critique of DSR or PBO; any PBO power or error figures.
- Paper-trading or incubation length; options or futures paper-vs-live gap. Only lead: a crypto preprint, https://arxiv.org/pdf/2609.34510 (search summary only, unverified).
- Trend or carry result before and after costs with cost per trade: Hurst et al. exhibits with gross/net figures are images in the text extraction.

## Blocked
- en.wikipedia.org Deflated Sharpe ratio: HTTP 429 via fetch_page.py.
- No instruction-like content acted on; none noticed.

## Search log
| query | purpose | new sources |
|---|---|---|
| deflated Sharpe ratio false positive power simulation critique arXiv | disconfirm | 1 |
| Arian Norouzi Seco CPCV PBO walk-forward synthetic | search | 2 |
| deflated sharpe ratio implementation ... raw.githubusercontent | search | 3 |
| trend following backtest gross versus net transaction costs | search | 3 |
| paper trading vs live trading gap options futures | search | 1 |
| cross-validation purging embargo leakage measured arXiv | search | 1 |
| Monte Carlo power of deflated Sharpe ratio ... | disconfirm | 2 |

Budget: 16 of 16 calls.
