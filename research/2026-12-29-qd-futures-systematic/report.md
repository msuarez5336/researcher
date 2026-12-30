# Systematic futures strategies: what to include, and in what account

*Research run `research/2026-12-29-qd-futures-systematic/` · as of 2026-12-29 · tier: DEEP · run R10 of the quant derivatives set. Evidence, not advice to trade.*

**Tags:** [E] measured, [O] opinion. ✓ checked by an independent verifier · • quote matched to the source only · ~ not verified. **Own calculation** means computed here from AQR, Yahoo and Kenneth French data; the scripts are in `calc/`.
**Sharpe ratio:** yearly return above T-bills divided by yearly volatility. **Alpha:** return left after allowing for stock market exposure. **Equal-risk mix:** S&P 500 plus T-bills, set to the same volatility as the strategy.

## Answer
**Include one strategy: slow, diversified trend following, as a small holding next to stocks.** Don't hold it on its own to earn a return. Since 2015 surviving trend funds earned 3.3% a year, against 8.4% for an equal-risk stock and T-bill mix.

**What it adds is protection in slow declines, not in fast crashes.** With 20% in trend funds, the 2022 fall was about 15% instead of 20%. The 2020 fall was about 27% either way.

**Smallest account:** through a trend ETF, any size. Running it yourself starts to look workable at about USD 100,000, and at USD 500,000 it is reasonable. Neither size has evidence of beating the ETF.

**Reject multi-asset carry, commodity momentum, hedging pressure, seasonal trades and index-roll trades.** Commodity carry is the only other candidate worth a proper test, and it has to survive trading costs.

## Top findings
1. **Trend following is much weaker than its history suggests.** Before costs, AQR's trend factor earned 16.8% a year above T-bills in 1985–2009 (Sharpe 1.41), but 5.3% from 2010 to May 2026 (Sharpe 0.40). The later return on its own is not statistically significant (t 1.7). [E] (own calculation, [AQR data](https://www.aqr.com/Insights/Datasets/Time-Series-Momentum-Factors-Monthly)) ✓
2. **It still moves differently from stocks.** Since 2010 its correlation with US stocks was −0.17 and its alpha 7.2% a year before costs (t 2.1). That is the case for holding it next to stocks. [E] (own calculation, same data) ✓
3. **Real funds delivered little of that.** Seven surviving trend funds earned 3.3% a year after fees in 2015–2026, against 8.4% for an equal-risk mix. [E] (own calculation, [Yahoo prices](https://finance.yahoo.com/quote/AQMIX/history/)) ✓
4. **Multi-asset carry has earned almost nothing since 2010.** AQR's all-macro carry factor went from a Sharpe of 0.90 in 1985–2009 to 0.14 (0.02 if a suspect month is kept). Adding it to trend brought no benefit. [E] (own calculation, [AQR data](https://www.aqr.com/Insights/Datasets/Century-of-Factor-Premia-Monthly)) ✓
5. **Contract size limits a small account.** At a 10% volatility target, spread across asset groups, USD 25,000 holds about 3 micro markets, USD 100,000 about 5 and USD 500,000 about 10 to 12. [E] (own calculation, [contract sizes](https://www.ampfutures.com/trading-info/contract-specifications)) ✓

## Main table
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

## What trend adds next to stocks
Own calculation, 2015 to 2026-12-28, rebalanced monthly, after fund fees. Falls are peak to trough. ✓

| Portfolio | Return a year | Worst fall, month-end data | Worst fall, daily data | Feb–Mar 2020 | Jan–Oct 2022 |
|---|---|---|---|---|---|
| 80% S&P 500, 20% T-bills | 11.1% | −19% | −28% | −28% | −20% |
| 80% S&P 500, 20% trend funds | 11.4% | −15% | −27% | −27% | −15% |

- **Month-end figures flatter trend.** They show a four-point smaller worst fall. Daily data shows almost none, because the 2020 crash was too fast for the signals. [E] ✓
- **The ETF alone looks similar.** With DBMF as the 20%, the 2020 fall was about 29% and the 2022 fall about 15%. [E] ✓
- **The funds' advantage isn't statistically significant.** Their alpha in 2015–2026 was 2.0% a year (t 0.7). [E] ~
- **The benefit leans heavily on 2022.** From the start of 2023, DBMF earned 6.5% a year against 15.7% for an equal-risk stock mix. [E] ✓
- **Fully invested stocks earned more.** The S&P 500 returned 13.2% a year in 2015–2026. Any cushion cost return in this period. [E] ✓
- **A longer record points the same way.** In 2000–2025 SG Trend's Sharpe was 0.31, against 0.46 for stocks and 0.53 for a hypothetical 80/20 mix of the two. [E] ([Fidelity](https://institutional.fidelity.com/app/proxy/content?literatureURL=%2F9922231.PDF)) ✓

## Trend: how much of it is real?
- **All four asset groups are weak on their own.** Sharpe ratios since 2010 were 0.45 in bonds, 0.19 in currencies, 0.18 in commodities and 0.09 in equity indices. None is statistically significant. [E] (own calculation) ✓
- **The fade shows in live results too.** SG Trend's Sharpe fell from about 0.41 in 2000–2009 to 0.21 in 2010–2019. [E] ([Goulding, Harvey and Mazzoleni](https://people.duke.edu/~charvey/Research/Published_Papers/P167_Breaking_bad_trends.pdf)) ✓
- **Slower signals held up better.** The fastest signal's Sharpe fell from 0.84 to 0.12. The slowest went from 0.70 to 0.40, which is within the margin of error. [E] ([2026 preprint](https://arxiv.org/pdf/2607.01550)) ✓
- **Part of the historical edge may not be trend at all.** One study finds little evidence of predictability asset by asset ([Huang et al.](https://econpapers.repec.org/article/eeejfinec/v_3a135_3ay_3a2020_3ai_3a3_3ap_3a774-794.htm)). Another finds no significant advantage over buy-and-hold without volatility scaling ([Kim et al.](https://econpapers.repec.org/RePEc:eee:finmar:v:30:y:2016:i:c:p:103-124)). Only the abstracts were read. [E] ✓
- **The famous long record is a simulation.** AQR's 1880–2013 study shows 11.2% a year after simulated costs and fees, with a −26.3% worst drawdown. AQR sells the strategy. [E] ([AQR paper](https://www.TrendFollowing.com/whitepaper/Century_Evidence_Trend_Following.pdf)) ✓
- **2026 has been a better year.** SG Trend was up an estimated 12.3% to 18 December. [E] ([secondary source](https://www.toptradersunplugged.com/trend-following-week-in-review-december-18-2026/)) •

### Trend ETFs
Own calculation, after fees, from launch to 2026-12-28.

| ETF | Launched | Return a year | Equal-risk stock mix | Worst drawdown | Yearly fee |
|---|---|---|---|---|---|
| DBMF | May 2019 | 9.2% ✓ | 10.7% ✓ | −20.4% • | 0.85% ✓ |
| KMLM | Dec 2020 | 5.3% ✓ | 12.9% ✓ | −31.0% ✓ | 0.90% ✓ |
| CTA | Mar 2022 | 4.4% ✓ | 14.9% ✓ | −24.7% ✓ | 0.86% after a waiver ✓ |

No ETF beat its equal-risk mix. The start dates differ, so don't rank the three on these returns. CTA was still in its worst drawdown on the last day, so its return depends heavily on the end date, and its comparison mix is slightly leveraged (106% stocks).

## Carry
- **The published result was strong.** Diversified carry had a Sharpe of 1.20 before costs on data to 2012. Its three biggest drawdowns were in 1972–1975, 1980–1982 and 2008–2009. [E] ([Koijen et al., 2018](https://research-api.cbs.dk/ws/files/57294842/lasse_heje_pedersen_et_al_carry_acceptedmanuscript.pdf)) ✓ The authors say it survives realistic costs in the main asset classes. •
- **Since 2010 only commodities earned much.** Sharpe ratios were −0.43 in equity indices, 0.17 in bonds, 0.23 in currencies and 0.27 in commodities, all before costs. None is statistically significant, and bonds turn slightly negative (−0.06) if May 2025 is kept. [E] (own calculation) ✓
- **Currency carry was partly stock risk.** Its correlation with US stocks since 2010 was 0.59. [E] (own calculation) ~
- **It added nothing to trend.** At equal risk, the 50/50 mix had a Sharpe of 0.33 against 0.41 for trend alone. That gap is within the margin of error, so it shows no benefit, not harm. [E] (own calculation) ✓

## Commodity strategies
- **Carry is the best-supported signal.** A December 2026 draft reports 5.98% a year for 2005–2025 (t 2.9) before costs, with almost no stock exposure over the full sample. [E] ([AEA conference paper](https://www.aeaweb.org/conference/2027/preliminary/paper/id5kdeZK)) ✓
- **But the ride is rough.** AQR's version lost 51% at worst since 2010, and its return is not significant (t 1.1). [E] (own calculation) ✓
- **After-cost evidence is old.** EDHEC's 1970–2018 Sharpe ratios after costs were 0.69 for basis (a carry measure), 0.62 for momentum, 0.81 for basis-momentum and 0.14 for hedging pressure. They assume a 4.4 basis point half-spread and cover monthly rolls only. [E] ([EDHEC](https://climateinstitute.edhec.edu/system/files/publications/factor_based_commodity_investing_1.pdf)) ✓

## Account size
How many micro markets fit with at least one contract each at an average signal. Own calculation from two years of prices, spreading across asset groups first. ✓ for the 10% column, ~ for the 20% column.

| Account | Markets at 10% volatility | Markets at 20% volatility | What that means |
|---|---|---|---|
| USD 25,000 | 3 (corn, British pound, 10-year Treasury) | 4 | Too few to call diversified. Use an ETF. |
| USD 100,000 | 5 (adds natural gas, small-cap stocks) | 9 | Possible at higher risk, but coarse. The ETF is simpler. |
| USD 500,000 | 10 to 12 | 14 | A reasonable program from micros alone. |

- **Choosing only the lowest-risk contracts fits more:** about 5–6, 8 and 13 markets at 10% volatility. At the smaller sizes those are mostly currencies and grains. [E] ✓
- **The micro S&P 500 contract is big for a small account.** At about USD 37,000 it is worth more than a whole USD 25,000 account. [E] (own calculation) •
- **A practitioner's simulation gets more markets by taking more risk.** With a 25% volatility target and 224 candidates, it held about 5, 12 and 30 on average. It applies today's contract list back to 2006, and it counts micro and mini versions separately. [E] ([Garcia](https://plaintape.substack.com/p/how-much-does-it-really-cost-to-hold)) ✓
- **Rounding has a cost.** Rob Carver estimates about 0.1 of Sharpe at USD 100,000 and 0.3 at USD 50,000, from a backtest of 45 markets. [E] ([Carver, 2021](https://qoppac.blogspot.com/2021/10/mr-greedy-and-tale-of-minimum-tracking.html)) ✓ Against a trend Sharpe near 0.4, 0.3 would be most of the return. [O]
- **Doing it yourself isn't clearly cheaper.** Carver's live trading cost 0.88% of capital in 2025/26 ([source](https://qoppac.blogspot.com/2026/04/annual-performance-update-year-12.html)). ETFs charge 0.85% to 0.90% plus their own trading costs, which are not disclosed in that fee. [E] ✓
- **More markets help less and less.** In a 2016 Carver backtest, the Sharpe was 0.61 with 8 markets and 0.70 with 37. [E] ([Carver, 2016](https://qoppac.blogspot.com/2016/03/diversification-and-small-account-size.html)) •

## Where sources disagree
| Question | Position A | Position B | When each holds |
|---|---|---|---|
| Did carry fade? | AQR-authored study to 2020: no significant fall after publication (p 0.31) • | Own calculation: Sharpe 0.90 to 0.14 after 2009 ✓ | A tests about a century of data with wide error bands. B looks only at the period since 2010. |
| Do carry and trend work better together? | 1960–2014 study: yes • | 2010 to Feb 2026: no ✓ | The combination helped while carry earned a premium. |
| Does commodity carry still work? | 2026 draft: 5.98% a year in 2005–2025 ✓ | AQR since 2010: 4.6%, not significant ✓ | Different start dates and portfolio rules. Neither deducts costs. |
| Did trading ahead of the index roll pay? | Dubois and Maréchal: no, after costs ✓ | Mou (2010): Sharpe up to 4.39 in 2000 to March 2010 ~ | Different strategy versions. Mou was read only through a search summary. |
| Does trend protect in crises? | It gained 29.6% before costs in the 2008 crisis and 24.7% in 2022 • | It gave no protection to an 80/20 mix in the 2020 crash ✓ | It works when a decline lasts long enough for signals to turn. |

## Outdated or superseded material
- **A draft of the carry paper** gives a Sharpe of 1.49 and different drawdowns. The 2018 published version gives 1.20.
- **Trend's record before 2010** should not be used as an expected return.
- **EDHEC and Boons and Porras Prado** stop in 2018 and 2014, so neither shows the recent period.

## Method and limitations
- Four researchers, one brief review and five independent verification batches (25 claims). Verifiers recomputed the calculation claims from raw data.
- **Suspect data:** AQR's bond series shows −13.4% for May 2025, when a 7–10 year Treasury ETF lost 1.2%. That month is left out of the multi-asset and bond carry figures. Keeping it lowers the Sharpe since 2010 from 0.14 to 0.02 for all-macro carry and from 0.33 to 0.21 for trend plus carry. AQR has not confirmed an error. ✓
- **Survivor bias:** the fund mix holds only funds that still exist, so real investors probably did worse.
- **Costs:** AQR's carry file says returns are before costs. Its trend file doesn't say so; that was inferred from its formula.
- **Small-account evidence is thin:** it rests on two practitioners and my own sizing calculation, not peer-reviewed work. No live record of a small account was found.
- **Taxes and margin** are not covered.
- **Blocked sites:** core.ac.uk, nber.org PDFs, github.com, bloomberg.com, acfr.aut.ac.nz, advisorperspectives.com, researchaffiliates.com, run.unl.pt, us.etrade.com and papers.ssrn.com. The main effect is that Mou (2010), a 2026 Research Affiliates study on trend with carry, and a public commodity-factor replication could not be read.

## Open questions
- Does commodity carry survive realistic small-account costs since 2010? Test it with individual contract prices.
- Does a slow trend program with about 10 micro markets track a trend ETF closely enough to be worth running?
- Was AQR's May 2025 bond figure corrected later? Check the next data release.
