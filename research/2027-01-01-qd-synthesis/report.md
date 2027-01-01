# What to build first: synthesis of the quant derivatives set

*Research run `research/2027-01-01-qd-synthesis/` · as of 2027-01-01 · tier: STANDARD · run R19, the capstone. Evidence, not advice to trade.*

**Tags:** [E] measured, [O] opinion. ✓ checked by an independent verifier, in this run or the run named · ✓n checked, then narrowed · ~ not independently checked. **Own** means computed here; scripts are in `calc/`.
**The mix:** S&P 500 plus T-bills at a strategy's volatility. **Alpha:** return left after allowing for exposure to the S&P 500, or to the asset named. **t:** a value above 2 is the usual mark for "probably not luck".

## Answer
**Build no trading system yet. No candidate passes the R15 standard after costs.**

1. **Hold the mix as the default.** It is the yardstick that nothing here has beaten, and it needs no options or futures.
2. **Optional: put 10–20% in a trend ETF, next to stocks.** It is the best-supported candidate and works at any size. Its benefit is plausible but not proven.
3. **Test commodity carry only if the account is around USD 500,000.** The data cost about USD 270 a year. Expect it to fail.
4. **Drop everything else, and stop buying data or running more research for it.**

## Ranking
Ordered by strength of evidence after costs. Returns are yearly.

| # | Candidate | Evidence after costs | Against the R15 standard | Smallest workable account | Verdict [O] |
|---|---|---|---|---|---|
| 1 | **Trend ETF or fund, next to stocks** | Seven surviving funds, 2015–2026: 3.3%, against 8.4% for the mix ✓ (R10). Alpha 2.0% (t 0.7) ✓ [C1] | Fails gate 5: not distinguishable from luck. Real fees and fills, so gates 1 to 3 don't apply | Any | **Optional holding** |
| 2 | **Commodity carry, own futures** | Since 2010: 1.5%, 2.0% and 3.3% left at USD 25,000, 100,000 and 500,000 (t 0.4 to 0.8). On another record, 2005–2025: 2.9%, 3.4% and 4.7% (t 1.4 to 2.3) ✓ [C5] | Not tested on real contracts. Fails gate 5 on the newer record | About USD 500,000 | **One cheap test, at that size only** |
| 3 | **Short S&P 500, long Nasdaq-100 volatility** | Sharpe 0.76 to 0.84 after normal costs, against 0.92 for the mix ✓ [C6] | Fails gate 2 (index levels, not quotes), gate 4 on Sharpe and gate 5 | Not found | **Park it; buy no data** |
| 4 | Monthly S&P 500 put or covered-call selling | Index, before costs, since 2010: 8.1%, against 9.8% for the mix; alpha −0.4% ✓ (R08). Live funds also trail the mix ✓ (R08) | Fails gate 4 | One cash-secured XSP put, about USD 74,000 (R02) | **Drop, except as a stock substitute** |
| 5 | Selling options on gold, silver, oil or Treasuries | Live products: alpha of −1.3% to −3.8% on gold, silver and oil, and +1.3% (t 0.5) on Treasuries ✓n [C2] | Fails gate 4 | One ETF share | **Drop** |
| 6 | VIX futures rules | Short only when above the VIX, since 2010: 7.7%, against 13.5% for the mix ✓ (R09). The hedged rule lost $8 a trade in 2018–2026 ✓ (R09) | Fails gate 4 | USD 25,000 | **Drop** |
| 7 | Weekly or same-day selling, condors, butterflies, naked strangles | Weekly put selling since 2010, before costs: alpha −3.2% (t −2.4) ✓ (R08). Strangles lost 81% to 92% of nine years' profit in early 2020 ✓ (R08) | Fails gates 3 to 5 | Not relevant | **Drop** |
| 8 | Stock-option signals and dispersion | 50-stock dispersion: 1.385 points a month before costs, 0.030 after ✓ (R09) | Fails gate 3 | About USD 1.3 million of index exposure for dispersion (R09) | **Drop** |
| 9 | Multi-asset carry, commodity momentum, seasonal and index-roll trades | Carry since 2010, before costs: Sharpe 0.14 ✓ (R10) | Fails gate 4 | Not relevant | **Drop** |

Rates and credit, crypto and machine-learning strategies aren't ranked, because R12, R13 and R14 weren't run.

## What this run added
1. **R08's open question now has an answer.** Selling calls on gold, silver or oil hasn't paid in listed products. After fees, all four gold, silver and oil products had negative alpha to the fund their calls are written on. They also trailed an equal-risk mix of that fund and T-bills. [E] Own ✓n [C2]
   - IGLD's shortfall is the clearest: −2.5% a year (t −3.1), well beyond its 0.85% fee. [E] ([issuer](https://www.ftportfolios.com/retail/etf/etfsummary.aspx?Ticker=IGLD))
   - Three of the five products are notes that charge formula-based option costs rather than real fills. ([issuer](https://etracs.ubs.com/product/detail/index/ussymbol/GLDI)) These are covered calls, so they don't rule out every way of selling options.
   - Index levels agree. Before costs, selling volatility on gold, oil and Treasuries had Sharpe ratios of 0.80, 0.71 and 0.65 since 2010, below 0.92 for stocks. Gold alone had significant alpha (t 2.3), and the live gold products kept none of it. [E] Own ✓ [C3]
2. **The Nasdaq pair fails once costs and selection are both counted.** The chance that luck explains it is 4% before costs and 8–11% after normal costs; the limit is 5%. Counting only the nine hedged trades gives 3–5%, which is borderline. Judged on alpha, it fails either way. [E] Own ✓ [C6]
3. **The two commodity carry records differ mostly by start date.** AQR's factor returned 7.0% a year in 2005–2025, close to the draft's 6.0%. But 2005–2009 gave 14.8% a year, and 2010–2025 gave 4.5% (t 1.1). The draft shows no split after 2010. [E] Own, ([draft](https://www.aeaweb.org/conference/2027/preliminary/paper/id5kdeZK)) ✓n [C4]
4. **A trend fund's benefit can't be proven in a lifetime.** At the funds' alpha and risk since 2015, reaching t = 2 would take about 105 years. DBMF's better record since 2019 would take about 13 in total. [E] Own ~

## First tests for the top three

### 1. Trend ETF: a holding decision, not a backtest
| | |
|---|---|
| **First step** | Decide the share (10–20%) and write down the exit rules before buying |
| **Data and cost** | None. Fund fees are 0.85% to 0.90% a year (R10) |
| **What it did** | With 20% in the seven funds, the 2022 fall was 15% instead of 20%. The 2020 fall was 27% against 28% ✓ (R10) |
| **Pass mark [O]** | Over three years, correlation with stocks stays below 0.3 and the fund stays within 5 points a year of the SG Trend Index |
| **Abandon if [O]** | Either mark is missed, the fee rises above 1%, or you would sell after a fall of 20% to 30%. The ETFs have already had worst falls of 20% to 31% (R10) |
| **Account size** | Any. Running your own version looks reasonable only near USD 500,000 and has no evidence of beating the ETF (R10) |

### 2. Commodity carry: one test, only near USD 500,000
| | |
|---|---|
| **First test** | Each month, go long the half of markets with the highest carry and short the rest. Use only the 16 markets that fit, in whole contracts, with R16's costs and held-contract returns |
| **Data and cost** | Norgate futures, about USD 270 a year (R03) |
| **Data check** | The same rule on all markets before costs should land near the draft's 6% a year for 2005–2025 |
| **Pass marks** | After costs, in 2010–2026 alone: alpha to the S&P 500 with t of at least 2, and still positive with spreads doubled. One rule only, written down first |
| **Expected result** | Fail. AQR's factor leaves 3.3% a year (t 0.8) at this size since 2010 ✓ [C5] |
| **Abandon if** | It misses either mark. Don't try variants, because each one raises the bar |
| **Smaller accounts** | Skip it. At USD 25,000 costs take two-thirds of the return, and only 7 markets fit (R16) |

### 3. Nasdaq pair: free look only
| | |
|---|---|
| **First test** | R16's broker lookup: bid and ask of 30-day, at-the-money QQQ and SPY options on two or three ordinary days |
| **Data and cost** | Free. Don't buy ORATS history (USD 599) for this, because it mostly covers the years already used to pick the trade |
| **Pass mark** | QQQ no wider than about 10 cents, with SPY near 5 cents (R16). Passing only keeps it on the watch list |
| **What could revive it** | New data. At a Sharpe ratio of 0.76, about 7 years of forward record are needed for t = 2 [E] Own ~ |
| **Abandon if** | The lookup fails, or you don't want to wait |

## Where the runs contradict each other
| Question | Position A | Position B | Resolution |
|---|---|---|---|
| What does an option fill cost? | R15: 25% of the spread from mid, plus one cent. From small retail orders in auctions, 2019–2021 | R16: 37% of the spread from mid. From single-stock options in ordinary trading, 2020 | Use whichever costs more: R15 below about 8 cents of spread, R16 above. Stress test at the full half-spread plus a cent, and with R16's crash spreads [O] |
| Buy ORATS for the Nasdaq pair? | R16: reasonable if QQQ spreads are narrow | R15: needs at most a 5% chance of luck | Don't buy. It fails the luck test even at normal spreads ✓ [C6] |
| Is commodity carry significant? | R16, from AQR: no, t 1.1 since 2010 | R10, from the draft: yes, t 2.9 in 2005–2025 | Both are right for their dates. The strong years were 2005–2009 ✓n [C4] |
| Is trend worth including? | R10: yes, as a small holding next to stocks | R15: nothing passes, and no trend ETF beat its mix | Optional. It is a hedge against slow declines, not a proven earner |
| XSP or SPY? | R02: XSP by default | R16: not supported on cost | SPY if you close early, XSP if you hold to expiry (R16). The XSP spread rests on one snapshot ~ |
| Buy data now? | R03: ORATS and Norgate, USD 869 in all | R16: buy nothing yet | Buy nothing, except Norgate if the carry test goes ahead |

## Assumptions the runs made about each other
| Run | Assumed | Checked against | Result and effect |
|---|---|---|---|
| R01, R03, R08 | US-listed options and futures are open to this trader | R02 | Holds |
| R01 | Small contracts make a diversified futures program feasible | R10 | **Mismatch below about USD 500,000.** Use funds instead |
| R01 | Retail costs erase thin edges | R16 | Partly. True for carry in small accounts and for the pair. Not true for calm SPY options |
| R02 | XSP costs are fine for small orders | R16 | **Not supported.** See above |
| R03 | Option selling and futures come first | R08, R10 | **Overtaken.** Neither purchase is needed now |
| R03, R08, R15 | End-of-day quotes are enough | R15, R16 | **Partly.** Closing quotes distort daily returns, and SPY's closing spreads have looked odd since November 2026 |
| R08 | One-month S&P 500 selling costs about 0.2% a year | R16 | Holds, and is cautious |
| R09 | No alpha in S&P 500 option selling since 2010 | R08 | Holds |
| R09 | Stock-option strategies don't survive retail costs | R03, R16 | Holds |
| R09 | XSP spreads aren't much wider than SPX's | R16 | Unknown. It no longer matters, because the pair fails anyway |
| R09, R15 | ORATS history is good enough | R03 | **Untested.** Snapshot times varied before 2019. Split any test there |
| R10 | Contract size limits small accounts, not margin | R02 | Holds |
| R10 | Futures data cost about USD 270 a year | R03 | Holds |
| R15 | Every leg fills at 75% of the spread | R16 | **Mismatch.** R16's figure equals 87%. See above |
| R15 | The mix is the right yardstick | R08 | Holds. For something held next to stocks, use alpha |
| R16 | The pair's alpha is 0.75 points (t 2.9) | R09 | Number holds, but it ignores that the trade was picked from 13 |
| R16 | Carry earns 4.6% a year | R10 | One of two records. See above |
| R03, R08, R09, R15, R02 | Storage, forecasts, sizing and leverage limits | R06, R17, R18 | **Unanswered.** Those runs don't exist |

## What to do with the remaining runs
- **Found:** R01, R02, R03, R08, R09, R10, R15 and R16.
- **R17 (software) and R18 (risk, sizing, tax):** run them only if the carry test passes, or if you decide to sell options anyway. [O]
- **R04 to R07 and R11 to R14:** don't run them. They refine pricing, hedging and forecasting for strategies that are now dropped. [O]
- **One question stays open:** whether a volatility forecast (R06) could make option selling pay some of the time. Nothing here tests it.

## What would change this answer
- Commodity carry passes its test on real contracts after 2010.
- A trend fund's alpha stays near DBMF's 7% a year for about six more years.
- Trading costs for your account turn out far lower than R16's estimates.

## Method and limitations
- No researchers were launched. The eight finished runs supplied the evidence, and the lead filled three gaps with free data. Two verification batches (6 claims): 4 supported and 2 narrowed in wording or dates; every number was reproduced.
- **Trend funds have survivor bias.** Only funds that still exist are included, so real results were probably worse (R10).
- **Carry costs are estimates.** Spreads come from one holiday week, and the return records come from broader markets than a small account can hold. They leave out the data fee, which is 1.1% of capital a year at USD 25,000.
- **The pair's luck test uses index levels** and assumes QQQ options are as wide as SPY's.
- **Live covered-call products cover 52 to 167 months,** and only monthly call selling.
- **Taxes, sizing and software weren't studied,** because R17 and R18 weren't run.
- **Blocked:** blackrock.com, so the terms of the Treasury fund TLTW were seen only in search results. blogs.cfainstitute.org returned a missing page.
