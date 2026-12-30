# Handoff: R10 systematic futures strategies (2026-12-29)

## Decision answer
Include slow, diversified trend following only, as a small holding next to stocks and not as a stand-alone earner.
Use a trend ETF at any account size; an own micro-futures program starts to look workable at about USD 100,000 and is reasonable at 500,000, with no evidence that it beats the ETF.
Reject multi-asset carry, commodity momentum, hedging pressure, seasonal and index-roll trades. Commodity carry is the only other candidate to test, after costs.

## Findings
1. AQR trend factor, before costs: 16.8% a year above T-bills, Sharpe 1.41 in 1985-2009; 5.3%, Sharpe 0.40 in 2010 to May 2026, correlation with US stocks -0.17. Verified. LEAD-1, LEAD-2
2. Seven surviving trend funds, 2015-2026, after fees: 3.3% a year against 8.4% for a stock and T-bill mix of equal volatility. Verified. LEAD-17
3. 80% stocks with 20% trend funds against 20% T-bills: 11.4% and 11.1% a year; worst daily drawdown -27% and -28%; 2022 fall -15% and -20%. Verified. LEAD-18, LEAD-19, calc/daily_drawdown.csv
4. AQR all-macro carry, before costs: Sharpe 0.90 in 1985-2009, 0.14 in 2010 to Feb 2026 without May 2025 (0.02 with it). Verified. LEAD-7, LEAD-8
5. Micro markets that fit at 10% volatility, one per asset group first: about 3 at USD 25,000, 5 at 100,000, 10 to 12 at 500,000. Verified. LEAD-24, LEAD-25, LEAD-26

## Assumed from other runs
- Contract sizes and margin (R02). If margin is the limit instead of contract size, fewer markets fit.
- Futures data can be bought for about USD 270 a year (R03). Needed only if commodity carry or an own trend program is tested.
- Backtest standards (R15). Stricter rules would lower confidence in every in-sample row below.

## Open questions
- Does commodity carry survive small-account costs since 2010?
- Can about 10 micro markets track a trend ETF closely?
- Was AQR's May 2025 bond figure corrected later?

## Terms
- Trend following (time-series momentum): long what has risen and short what has fallen, usually over the past 12 months.
- Carry: the return a position earns if prices don't change.
- Basis: the gap between near and later contract prices, a commodity carry measure.
- Equal-risk mix: S&P 500 and T-bills combined to match a strategy's volatility.
- Worst drawdown: the largest fall from a peak. State whether daily or month-end; month-end figures look milder.

## Strategy candidates
Sharpe ratios are the most comparable figure, because the sources use different volatility levels. "Before costs" means no trading costs were deducted.

| Strategy | Evidence (period, universe) | Return before and after costs | In- or out-of-sample | Replicated by | Worst drawdown | Access and minimum capital | Confidence |
|---|---|---|---|---|---|---|---|
| **Slow trend, own program** | AQR factor, 2010 to May 2026: commodities, equity indices, bonds, currencies ✓ | Before: 5.3% a year, Sharpe 0.40. After: not found for this series | Mostly out-of-sample; the original paper is from 2012 | A 2026 preprint on about 100 futures: slowest signal 0.40 (±0.26) in 2009–2025 ✓ | −27.9% (month-end) • | Futures account; about USD 100,000, better at 500,000 | Medium that it diversifies; low on the size of the return |
| **Trend through funds** | Seven surviving funds, 2015–2026 ✓; SG Trend Index, 2000–2025 ✓ | After fees: 3.3% a year (seven funds); 4.2% above T-bills, Sharpe 0.31 (SG Trend) | Live | Two separate records | −19.1% (seven funds) • | ETF or mutual fund, any size | Medium |
| **Fast trend** | About 100 futures, 2009–2025, preprint ✓ | Sharpe 0.12 (±0.24), down from 0.84 in 1995–2009 | Not a clean split | Not found | Not found | Futures account | Rejected |
| **Multi-asset carry** | AQR factor, 2010 to Feb 2026 ✓ | Before: 0.5% a year, Sharpe 0.14 | Partly out-of-sample; the published study ends in 2012 | The authors' original: 1.20 before costs ✓ | −15.3% at 3.3% volatility • | Many markets; not found for a small account | Rejected |
| **Trend plus carry, 50/50** | AQR factors, 2010 to Feb 2026 ✓ | Before: Sharpe 0.33, against 0.41 for trend alone | Mostly out-of-sample | A 1960–2014 study found the combination helped • | −26.7% at 7.2% volatility • | As above | Rejected for now |
| **Commodity carry** | (a) AQR, 2010 to Feb 2026 ✓; (b) conference draft, 2005–2025 ✓ | Before: (a) 4.6% a year, Sharpe 0.27; (b) 5.98% (t 2.9). After: not found for either period | (a) mostly out-of-sample; (b) long history | The two agree on direction | (a) −50.7% ✓ | Many commodity markets; micros cover only a few | Low; test next |
| **Commodity momentum** | AQR, 2010 to Feb 2026 ✓; EDHEC, 1970–2018 ✓ | Before: 0.1% a year, Sharpe 0.00 (AQR). After: Sharpe 0.62 (EDHEC) | EDHEC is in-sample | Not since 2010 | −72.1% (AQR) ✓ | Many commodity markets | Rejected |
| **Basis-momentum** | EDHEC, 1970–2018 ✓ | After: Sharpe 0.81 | In-sample | The original 1960–2014 paper • | Not found | Needs two contract months in many markets | Low; no evidence after 2018 |
| **Commodity calendar spreads** | 21 commodities, 1960–2014 ✓ | Before: about 4% a year. Authors' rough cost: 2.1% | In-sample | Not found | Not found | Assumes costs for large traders | Low |
| **Hedging pressure** | EDHEC, 1970–2018 ✓ | After: Sharpe 0.14 | In-sample | A 1969–2006 study also rejects it as an important driver • | Not found | Weekly CFTC position data | Rejected |
| **Seasonal commodity trades** | 15 futures, 2016–2024, preprint ✓ | After costs: no robust gain over simply holding the commodities | Out-of-sample | Not found | Not found | Futures account | Rejected |
| **Trading ahead of the index roll** | S&P GSCI roll, data to 2010, poster ✓ | After costs: no abnormal profit | Not clear | Disputed, see below | Not found | Futures account | Rejected |
