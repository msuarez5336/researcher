# SQ4 notes: overfitting, rare losses, short samples (as of 2026-12-30)

## Answer
A good walk-forward result alone is not sufficient: log every trial, deflate the Sharpe ratio for trial count, skew, kurtosis and sample length, and expect live decay. Formulas for PSR, MinTRL, the expected-maximum Sharpe and MinBTL are available from the originals; sourced thresholds (DSR 0.95, PBO 0.05) are conventions, not measured optima. For put selling, raw average returns and t-statistics are weak evidence; compare with model-simulated returns or test delta-hedged or straddle returns.

## Findings
- [E] PSR and MinTRL formulas, per-observation SR, raw kurtosis (SQ4-1, SQ4-2). Worked MinTRL: 2.73 years (SQ4-3).
- [O] DSR = PSR with SR_ref = SR0, where SR0 = sqrt(Var[SR_trials]) * ((1-g)*Z^-1[1-1/N] + g*Z^-1[1-1/(N*e)]), g = 0.5772. The DSR equations did not survive PDF text extraction; the bracket is visible (partly garbled) in the MinBTL theorem of carmamaths.org/jon/backtest.pdf, and the variance and N definitions are in the DSR paper text. Check against the PDF images before coding. Worked example (SQ4-4).
- [O] Number of independent trials from average correlation (SQ4-5). The paper says to interpolate between the two extremes; the formula itself was lost in extraction. N = rho + (1-rho)*M fits that description but is NOT verified.
- [E] MinBTL (years) is about ((1-g)Z^-1[1-1/N] + g Z^-1[1-1/(Ne)])^2 / E[max]^2, bounded above by 2 ln N / E[max]^2 (E[max] annualised); 45 trials per 5 years (SQ4-6).
- [O] PBO reject above 0.05 (SQ4-7); needs all trials (SQ4-8). CSCV limits stated by authors: symmetric splits can obscure strongly autocorrelated performance.
- [O] Multiple-testing haircut is nonlinear (SQ4-9). [E] Chen disputes raising t-hurdles for published predictors (SQ4-10).
- [E] Put returns (SQ4-11); [O] test market-neutral returns (SQ4-12).
- [E] Decay: factors about half (SQ4-13); Quantopian backtest Sharpe nearly uninformative (SQ4-14, 15); bank indices median -73% (SQ4-16).
- [E]/[O] Against walk-forward or hold-out alone (SQ4-17, SQ4-18).

## Rule table
rule | why it is needed | measured effect of breaking it | how to check it in code | applies to | evidence ids
--- | --- | --- | --- | --- | ---
Log every variant tried (parameters, filters, universes) | trial count drives false positives | more backtesting went with a larger backtest/out-of-sample gap (size of effect: not found) | [O] append-only trial registry; fail if missing | both | SQ4-8, SQ4-15
Deflated Sharpe at least 0.95 | best of N is biased; skew inflates | example: 0.9505 at N=46, below 0.95 at the actual N (the paper says only a 90% chance the true Sharpe exceeds 0) | [O] compute SR0 from trial SRs, then PSR(SR0) | both | SQ4-1, SQ4-4, SQ4-5
Track record at least MinTRL | short, negatively skewed samples | not found | [O] n_obs >= MinTRL(SR, SR_ref, skew, kurt, 0.95) | both | SQ4-2, SQ4-3
Cap trials by data length | chance Sharpe grows with N | 7 trials on 2 years or 45 on 5 years give expected in-sample Sharpe 1 with out-of-sample 0 (analytic) | [O] require years >= MinBTL(N) | both | SQ4-6
PBO at most 0.05 (CSCV) | IS winner may underperform OOS | not found | [O] CSCV over trial-by-time return matrix | both | SQ4-7
Do not accept walk-forward alone | tuned workflows can pass on noise | 100% walk-forward false evidence in MA(1) placebo (simulation) | [O] run the whole pipeline on synthetic null data | both | SQ4-17
No flat 50% haircut; adjust for multiple tests | haircut depends on Sharpe level and N | not found | [O] Bonferroni/Holm/BHY on p-values of all trials | both | SQ4-9
Judge option selling against model benchmark or delta-hedged returns | put returns have extreme sampling error | large put-writing returns become statistically insignificant under Black-Scholes/Heston | [O] simulate the same strategy under a null model; report percentile | options | SQ4-11, SQ4-12
Budget for live decay | backtests overstate | Sharpe about -50% (factors), median -73% (bank indices) | [O] require the strategy to remain acceptable at 0.25-0.5 of backtest Sharpe | both | SQ4-13, SQ4-16
Purge and embargo overlapping trades | leakage between train and test | not found | [O] drop training trades whose holding window overlaps the test window, plus a gap | both | not sourced
Minimum number of trades, years or crises | - | not found: no primary source for a fixed trade or crisis count; use MinTRL/MinBTL | - | - | -
Minimum paper-trading duration | - | not found | - | - | -

## Conflicts
- Chen (SQ4-10) vs Harvey, Liu and Zhu (t > 3): Chen's case concerns published cross-sectional stock predictors with publication bias; it does not cover a private grid search with a known trial count, where the DSR or haircut methods apply.
- CPCV vs walk-forward: search summaries of Arian, Norouzi and Seco (Knowledge-Based Systems 2024) report CPCV has lower PBO and higher DSR statistic than walk-forward in synthetic data. Original not read; no numbers; not in evidence.
- Harvey and Liu note multiple-testing and PBO judge differently (a strategy that is true but dominated is rarely accepted by PBO).
- Hold-out critics (SQ4-18) argue from small samples; with long samples the objection weakens.

## Not found
- Independent (non-author) simulation of DSR/PBO error rates or a direct critique of them.
- Primary source for purging and embargo; CPCV measured figures.
- McLean and Pontiff original figures (RePEc pages have no abstract); its decay is cited only through Falck et al.
- Peso-problem or bootstrap/stress method paper for negatively skewed returns beyond Broadie et al.; full text of Broadie et al. (abstract only).
- Sourced paper-trading duration; sourced minimum trade or crisis count.
- Suhonen et al. original (secondary summary only).

## For other questions
- Broadie et al. abstract only; any option cost assumptions there are unread (SQ1).

## Blocked
- business.columbia.edu PDF (404); columbia.edu/~mj2901 (404); drupalgsb-test.paas.cc.columbia.edu (connection reset); m.nber.org PDF (404); ams.org (403); en.wikipedia.org purged cross-validation (404 via script); bohrium.dp.tech (thin page).
- No prompt-injection content seen.
- check_quotes.py not run (tool budget exhausted).

## Search log
Tool calls used: 20 of 20.
1. walk-forward vs combinatorial purged cross-validation simulation (search): 2 new (Arian summary, arXiv 2512.12924).
2. Suhonen Lennkh Perez (search): 1 (alphaarchitect).
3. Chen t-hurdle critique (disconfirm): 1 (arXiv 2204.10275).
4. Broadie Chernov Johannes pdf (search): 1 (RePEc abstract).
5. Wiecki Quantopian (search): 1 (mql5 copy).
6. deflated Sharpe / PBO criticism (disconfirm): 1 (arXiv 2604.15531).
7. Arian et al. CPCV (search): 0 usable.
8. Pseudo-Mathematics MinBTL (search): 1 (carmamaths.org).
