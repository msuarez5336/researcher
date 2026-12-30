# Handoff: R09 volatility relative value (2026-12-30)

## Decision answer
No volatility relative-value trade examined here has evidence good enough to trade now. On recent data, none that could be tested beat an S&P 500 and T-bill mix of the same volatility
after costs; the hedged VIX futures basis rule beats it over 2007-2026 only because of gains before 2018. One pair, short S&P 500 against long Nasdaq-100 volatility, tied with it before costs and deserves a test on real quotes; it was picked after the fact.

## Findings
1. Simon and Campasano's hedged VIX futures basis rule, short side, one VX, 5-day hold, $60 cost: $556 a trade from September 2007 to 2011, $247 in 2012-2017 (t 3.2), -$8 in
   2018-2026 (t -0.1). Full-period Sharpe 0.86 against 0.65 (not separately checked). Verified after narrowing. LEAD-1 to LEAD-3, SQ1-1
2. Shorting the front VIX future only when above the VIX, 25% of capital, 0.03 points a side, 2010-2026: 7.7% a year against 13.5% for the mix, alpha -0.5% (t -0.2). Verified. LEAD-9
3. Cboe risk-reversal index RXM, 2010-2026, before costs: 8.5% a year against 8.9%, alpha 0.4% (t 0.3). Skew is paid like stock exposure. Verified. LEAD-26
4. Dispersion on 50 stocks, 1996-2024: 1.385 volatility points a month before costs, 0.030 after half-spreads, -0.94 in 2020-2024; one lot in each stock needs about $1.3 million of short index notional.
   Verified (size after narrowing). SQ3-4 to SQ3-6, LEAD-47
5. Short S&P 500, long Nasdaq-100 30-day variance at Cboe index levels, 2010 to October 2026, before costs: 0.70 points a month (t 3.6), Sharpe 0.96 against 0.92, alpha 0.75 (t 2.9); weak in 2015-2019. Verified, alpha not
   separately checked. LEAD-43, LEAD-52

## Assumed from other runs
- S&P 500 option selling has no alpha since 2010 (R08). If it did, the short index leg of dispersion and of the Nasdaq pair would explain more of their profit.
- Stock-option strategies do not survive costs without cost-saving execution (R03, LEAD-23; R16 owns costs). If the trader can pay well under half the quoted spread, option momentum deserves another look.
- XSP is the default small index option (R02). If its spreads are much wider than SPX's, the Nasdaq pair fails.
- Sizing and leverage limits (R18). VIX futures results here use 25% of capital per leg; 5 February 2018 would still have cost 28%.
- ORATS history from 2007 is good enough to test the pair (R03).

## Open questions
- Does the Nasdaq pair keep any of its 0.75 points a month of alpha after real bid and ask quotes on four option legs?
- Option calendars and earnings calendars after costs: no study found.
- Did dispersion futures ever launch? Planned as of 2024; no launch found.
- Why did the VIX basis rule stop in 2018?

## Terms
- The mix: S&P 500 total return plus T-bills at the trade's volatility. Above 100% it borrows at the T-bill rate without costs. Beating it means having a higher Sharpe ratio.
- Volatility points per unit of vega: profit of a 30-day variance position divided by its sensitivity to one point of volatility.
- Basis (VIX futures): future minus VIX. Daily roll: basis divided by business days to settlement.
- Contango: futures above the VIX. Backwardation: below it.
- Dispersion: short index volatility, long volatility of its stocks. It profits when stocks move less together than index options imply.
- Implied correlation: the average correlation between stocks that index and stock option prices imply.

## Strategy candidates
Same table as `report.md`, where the conventions are explained, plus a verdict.

| Strategy | Evidence (period, universe) | Return before and after costs | In- or out-of-sample | Replicated by | Worst drawdown | Access and minimum capital | Confidence | Verdict [O] |
|---|---|---|---|---|---|---|---|---|
| VIX basis rule, short side, hedged | Simon and Campasano 2007-2011; Own to 2026 | After: $556 a trade 2007-11, $247 2012-17, -$8 2018-26. Sharpe 0.86 against 0.65 over 2007-26, but 0.48 against 0.94 in 2012-26 and -0.03 against 0.72 in 2018-26 | Both | This run | Worst trade -$4,992 per VX; drawdown not computed | One VXM plus a micro S&P future; $25,000 is enough | High that it stopped | Reject; watch only |
| VIX basis rule, long side, hedged | Same | After: $1,632 a trade 2007-11, -$198 2012-26 | Both | This run; failed after 2011 | Worst trade -$14,034 per VX | Same | Medium | Reject |
| Short front VIX future, always | Own, 2010-2026 | Before 10.4%/yr; after 8.9%, mix 17.5% | Rule fixed in advance | Cboe VPD, same direction | -50.9% | One VXM, about $1,800 of exposure | High | Reject |
| Short front VIX future only above VIX | Own, 2010-2026 | Before 9.8%/yr, mix 13.4%; after 7.7%, mix 13.5% | Same | not found | -33.1% | Same | High | Reject |
| VIX futures calendar, short 1st, long 4th | Own, 2010-2026 | Before 6.9%/yr; after 4.4%, mix 11.1% | Same | not found | -31.7% | Two VXM; far contracts may be thin | Medium | Reject |
| VIX futures against option-implied value | Van Tassel, 3/2004-12/2018 | After spread: Sharpe 0.62 (2020 version; 0.73 in the 2019 draft) | Rolling estimates, no later test | not found | 16.7% at 10% volatility (2019 draft) | VX, stock hedge, live option data; minimum not found | Low to medium | Test after 2018 only if option data are bought anyway |
| Short-VIX funds | SVXY 3/2018-12/2026; SVIX 4/2022-12/2026; SVOL 6/2021-12/2026 | After: 10.2%, 9.2%, 5.1% a year. Sharpe 0.39 against 0.72; 0.37 against 0.58; 0.18 against 0.61 | Live | n/a | -62.2%; -79.3%; -33.5% | One share | High | Reject |
| Long-VIX funds as a hedge | VIXY and VIXM, 2/2011-12/2026 | After: -48.0%/yr; -17.6%/yr | Live | Eraker and Wu, about -30%/yr 2006-2013 | -100%; -96.5% | One share | High | Reject as a standing hedge |
| S&P 500 risk reversal (RXM) | Cboe index, 2010-2026 | Before 8.5%/yr, mix 8.9%. After: not found | Rule-based index | Kozhan et al., same direction | -26.5% | One XSP pair, about $74,000 if cash-secured | High | No edge; only as a substitute for stock exposure |
| Skew swap, variance hedged | Kozhan et al., S&P 500, 1996-2012 | 0.216% a month before costs, not significant (market risk hedged too) | In-sample | not found | not found | Option strip plus hedging; not practical | Medium | Reject |
| Stock term-structure straddles | Vasquez working paper, 1996-6/2007 | 19.6%/month before, 5.5% after quoted spread, nil at 1.25 times the spread | In-sample | O'Donovan and Yu find no strategy of this type survives | not found | Dozens of long and naked short straddles; minimum not found | Low | Reject at retail costs |
| Index option calendar | Santa-Clara and Saretto, S&P 500, 1985-2002 | Best one 20%/month before. After: not found | In-sample | not found | not found | One XSP spread | Low | Untested after costs |
| Earnings calendar | not found | not found | not found | not found | not found | not found | None | No evidence |
| Earnings straddles, cheap against rich | Self-published, 36 US large caps, 2010-2025 | 2.8% of premium before, -0.8% after | Out-of-sample 2018-2025 | A 2014-2017 study is positive before costs only | not found | One straddle | Low to medium | Reject |
| Dispersion, 50 stocks | Open-code study, 1996-2024 | 1.385 points a month before, 0.030 after; -0.94 in 2020-24 | Rule fixed in advance | Driessen et al. 2009, same conclusion on costs | -169 points, against 10.5 earned | About $1.3 million short S&P notional | Medium | Reject |
| Dispersion, 5 stocks | Own, 2011-2026, Cboe volatility levels | Before 0.47 points a month (t 1.5), Sharpe 0.35 against 0.87. After: not found | Rule fixed in advance; stocks set by data | not found | Worst month -28.6 points | Five or six short XSP straddles, about $371,000 to $445,000 notional | Medium | Reject |
| Option momentum | Heston et al., US stocks, 1996-6/2019 | 3.64%/month before; not profitable at the full spread | In-sample | O'Donovan and Yu, none survives | not found | Many naked straddles; minimum not found | Medium | Reject at retail costs |
| Implied against realised (stocks) | Goyal and Saretto, 1996-2005 | 16.1%/month before, 5.5% at 75% of the spread | In-sample | not found after publication | not found | Same | Low | Reject at retail costs |
| Idiosyncratic volatility (stocks) | Cao and Han, 1996-2009 | About 2%/month at mid, about zero at the full spread | In-sample | not found after costs | not found | Same | Medium | Reject at retail costs |
| Rich against cheap across up to 8 markets | Own, 4/2011-10/2026 | Before 1.18 points a month (t 1.6), Sharpe 0.40 against 0.85. After: not found | Rule fixed in advance | not found | Worst month -24.4 points (stale data, see section 4) | Several ETF straddles; minimum not found | Medium | Reject |
| **Short S&P 500, long Nasdaq-100 volatility** | Own, 2010-10/2026 | Before 0.70 points a month (t 3.6), Sharpe 0.96 against 0.92. After: not found | **Picked after the fact** | not found | Worst month -14.7 points | XSP and Nasdaq-100 straddles; minimum not checked | Low | **Test with real quotes** |
| Currency option ranking | City University paper, FX options | 34% of premium a month after costs, Sharpe 1.03 | In-sample | not found | not found | Mainly a dealer market; retail access not found | Low | Not reachable |
