# Handoff: R08 volatility risk premium and option selling (2026-12-29)

## Decision answer
Do not treat S&P 500 option selling as a separate source of return: the premium exists, but since 2010 index option-writing records show no positive alpha even before
costs. If used, use fully collateralised one-month index puts or covered calls in place of stock exposure. Weekly at-the-money, routine same-day, condor and butterfly selling are not supported.

## Findings
1. VIX minus next-30-day realised volatility: 4.1 points (1990 to Nov 2026), 3.7 from 2010; the change is not significant (t -0.8). Gross. Verified. LEAD-1, LEAD-2, LEAD-3
2. Cboe PUT, 2010-2026: 8.1% a year, Sharpe 0.71, against 9.8% for an S&P 500 and T-bill mix of equal volatility; alpha -0.4% (t -0.3). Before costs. Verified. LEAD-7.
   Same direction in Dew-Becker and Giglio, data to Dec 2022. Verified. SQ1-7
3. Weekly put-write (WPUT), 2010-2026: alpha -3.2% a year (t -2.4), before costs. Verified. LEAD-9
4. A 5% out-of-the-money wing took about half of an at-the-money put seller's excess return and halved the worst month-end drawdown (-21% to -10%), 2010-2026. Hypothetical
   combination of index records. Verified. LEAD-13. Iron condor index: 0.3% a year. Verified. LEAD-10
5. Short strangles lost 92% (monthly) and 81% (weekly) of about nine years of profit, Feb to May 2020, after spread and margin. Verified. LEAD-34

## Assumed from other runs
- Cash-secured XSP puts and defined-risk spreads are open to this trader (R02). If only spreads are, expect about half the income.
- One-month S&P 500 spread costs near 0.2% of notional a year, own estimate from quoted spreads (R16). If much higher, the case gets weaker still.
- No volatility forecast makes selling pay (R06). If one does out-of-sample, conditional selling deserves its own test.
- Leverage limits (R18). The records here are unlevered; naked margin adds forced exits.

## Open questions
- After-cost results of selling one-month options on gold, oil and Treasuries, 2012-2026, from real bid and ask quotes.
- Conditional selling. Three-month expiries. Account-level results of US option sellers.
- How much of the post-2010 premium is stock beta: about 87% with 28 February 2020 in the sample, about 40% without it (LEAD-5, LEAD-25).

## Terms
- Volatility risk premium: implied volatility minus the volatility realised over the option's life, in points.
- Variance premium: the same with both squared. Crashes weigh far more, so results differ. Always state which one is used.
- Alpha: return beyond what S&P 500 exposure explains.
- Equal-volatility mix: S&P 500 total return plus T-bills, weighted to the strategy's volatility.
- Wing: the further out-of-the-money option bought to cap the loss.
- Share of excess return given up: wing cost divided by the naked seller's return above T-bills.

## Strategy candidates
Same table as `report.md` section 2, where the cost and "mix" conventions are explained, plus a verdict [O].

| Strategy | Evidence (period, universe) | Return before and after costs | In- or out-of-sample | Replicated by | Worst drawdown | Access and minimum capital | Confidence | Verdict |
|---|---|---|---|---|---|---|---|---|
| Monthly at-the-money put-write | Cboe PUT, 2010-2026 | Before: 8.1%/yr, mix 9.8%. After: see WTPI | Rule-based index; launch date not checked | Direction by Dew-Becker and Giglio; number recomputed by verifier | -28.9% (2020); -37.1% (2008-09) | One cash-secured XSP put, about $74,000 | High | Keep, only in place of stock exposure |
| Monthly covered call | Cboe BXM, 2010-2026 | Before: 7.2%/yr, mix 10.1%. After: see XYLD | As above | not found | -30.3% (2020); -40.1% (2007-09) | 100 SPY shares or an ETF | High | Keep, only in place of stock exposure |
| Weekly at-the-money put-write | Cboe WPUT, 2010-2026 | Before: 4.5%/yr, mix 9.2%. After: not found | As above | Bondarenko, 2006-2018, same direction | -25.9% | As PUT | High | Reject |
| Short 5% strangle, monthly | Li and Miller, S&P 500, 12/2010-12/2019 | 4.35%/month on margin before, 3.40% after spread | In-sample; 2020 test lost 5.88%/month | not found | Lost 92% of prior profit, Feb-May 2020 | Naked margin; minimum not found (R02) | Medium-low | Reject naked; R18 if revisited |
| Short 5% strangle, weekly | Same | 2.96%/month before, 2.30% after | In-sample; 2020 test lost 4.84%/month | not found | Lost 81% of prior profit | As above | Medium-low | Reject naked; R18 if revisited |
| Short straddle, monthly / weekly | Same | 3.22% / 2.08% a month before, 1.89% / 0.17% after | In-sample; 2020 test lost 6.07% / 10.25% a month | not found | not found | As above | Medium-low | Reject |
| Iron condor, monthly | Cboe CNDR, 2010-2026 | Before: 0.3%/yr, T-bills 1.5%. After: not found | Rule-based index | not found | -19.7% | Defined risk; index holds bills worth 10 times the maximum loss | High for the index, low for other designs | Reject |
| Iron butterfly, monthly | Cboe BFLY, 2010-2026 | Before: -3.2%/yr. After: not found | Rule-based index | Li and Miller weekly version also lost after spread | -54.5% | Defined risk | Medium | Reject |
| At-the-money put spread (5% wing) | Own, PUT plus the put bought in PPUT, 2010-2026 | Excess 3.3%/yr against 6.8% for the naked put. After: not found | Hypothetical combination | not found | -10.5% month-end, against -20.7% | About $3,700 at risk per XSP spread | Medium | Only if cash-secured puts do not fit |
| Same-day at-the-money call, delta-hedged | Almeida et al., SPX, 1/2012-3/2025 | Sharpe about 0 before, -0.04 to -0.01 at the bid (annualisation not stated) | In-sample | not found | not found | Intraday hedging needed | Medium | Reject |
| Put-write fund | WTPI (formerly PUTW), 3/2016-12/2026 | After: 7.8%/yr, mix 10.9% | Live | n/a | -28.4% | One share | High | Dominated by a stock and T-bill mix |
| Covered-call funds | XYLD, 7/2013-12/2026; QYLD, 1/2014-12/2026 | After: 8.0%/yr, mix 11.2%; 7.9%/yr, mix 11.9% | Live | n/a | -33.5%; -24.8% | One share | Medium | Dominated by a stock and T-bill mix |
| Active income fund | JEPI, 6/2020-12/2026 | After: 10.6%/yr, mix 11.7% | Live, no 2008 or Feb 2020 | n/a | -13.7% | One share | Medium | No evidence of an edge |
| Collared equity fund | GATEX, 2010-2026 | After: 5.5%/yr, mix 7.3% | Live | n/a | -16.4% | Fund minimum not found | High | Dominated by a stock and T-bill mix |
| Commodity variance | Prokopczuk et al., 21 markets, mostly to 2011 | 13 of 21 significant before costs, 7 to 9 after assumed costs | In-sample, synthetic | not found | not found | Futures options; minimum not found | Low | Test with listed quotes |
| Treasury variance | Choi, Mueller and Vedolin 2017 | Sharpe almost 2; still significant after costs (authors) | In-sample; period not in abstract | not found | not found | Futures options; minimum not found | Low | Test with listed quotes |
| Single-stock volatility | Driessen et al., S&P 500 stocks, 1996-2012 | Implied 43.4% against realised 42.0%, not significant at 5%. After: not found | In-sample | not found | not found | not found | Medium | Reject as a blanket strategy |
