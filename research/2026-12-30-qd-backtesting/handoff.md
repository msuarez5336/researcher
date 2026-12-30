# Handoff: R15 backtesting standard (2026-12-30)

## Decision answer
A strategy must pass six gates in order before real money: written first with every variant logged; real quotes and the contract actually held; profit at 75% of the spread and still at the full
spread; a better Sharpe ratio than an equal-volatility S&P 500 and T-bill mix; at most a 5% chance of luck in a sample that includes crashes; then a small live trial. Plan on half the backtest's Sharpe
ratio or less. No open candidate from R08 to R10 passes today.

## Findings
1. Fills: 360 option-selling designs on SPY, QQQ and IWM, 2018-2026, vendor's own study: average Sharpe 0.10 at mid, -0.25 at 75% of the spread plus one cent, -0.37 at the full spread plus one cent. Verified. SQ1-3
2. Modelled prices: monthly at-the-money S&P 500 put selling priced from the VIX made 11.2% a year with 3.7% alpha in 2007-2026; Cboe PUT, on real option prices, made 7.0% with none. Verified. LEAD-21, LEAD-22
3. Selection: best of 288 VIX futures filters, 25% of capital, after costs: Sharpe 1.05 in 2012-2017, 0.07 in 2018-2026. Eight walk-forward versions were all positive in 2013-2017 and all negative in 2018-2026.
   Verified. LEAD-36, LEAD-39 to LEAD-54
4. Margin calls: a portfolio with about 6% of wealth short a 5% strangle on S&P 500 futures, 1985 to May 2001, went from +2.7% to -1.0% a month. Working paper, in-sample weights. Verified after narrowing. SQ2-5
5. Luck tests: with 10 rules and 10 years, a deflated Sharpe ratio above 0.95 passes a true Sharpe of 1 only 17% of the time, against 72% for an exact 5% threshold. Simulation. Verified. LEAD-69, LEAD-70

## Assumed from other runs
- Retail orders fill about 75% of the way across the spread, for every leg (R16). If multi-leg orders do better, gate 3 is too strict; if worse, too lenient.
- The stock and T-bill mix is the right yardstick (R08). If the strategy is held next to stocks, use alpha.
- ORATS end-of-day quotes are good enough for gate 2 (R03). If not, tests need intraday quotes.
- Position size and leverage limits (R18). Gate 6 uses the smallest size only.
- Margin rules and contract sizes (R02).

## Open questions
- What do retail multi-leg option orders really pay?
- Does the S&P 500 against Nasdaq-100 trade survive real quotes?
- How should a missing exit bid be priced? No study compares the choices.

## Terms
- Fill level: how far across the spread a trade executes. Buy price = bid + level x spread. 50% is mid, 100% is the full spread.
- Effective spread: twice the distance between the trade price and the midpoint.
- Trial: any variant whose result was looked at, including filters, dates and universes.
- Luck test (bootstrap): resample all variants with their averages removed; the strategy passes if at most 5% of the best results beat it.
- Deflated Sharpe ratio: probability that the true Sharpe ratio beats what luck gives the best of N trials. Report it; don't use it alone.
- Walk-forward: refit on past data, trade the next period, repeat.
