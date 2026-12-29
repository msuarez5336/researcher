# Volatility risk premium and option selling

*Research run `research/2026-12-29-qd-vol-risk-premium/` (R08) · as of 2026-12-29 · tier: DEEP*

**Tags:** [E] measured result, [O] opinion. ✓ checked by an independent claim-verifier (claim number in brackets, see `verdicts/`),
✓n narrowed after that check, ~ quoted from a cached page or calculated here but not independently checked.
**Own** = calculated in this run by `calc/vrp_calc.py` from daily Cboe index and Yahoo price data to 2026-12-28.
"Excess" means above T-bills. "Alpha" means return beyond what stock-market exposure explains.

## Answer
**Index option selling is not worth adding as a separate source of return.** The S&P 500 premium is still there, but since 2010 none of
the eleven Cboe option-writing or hedged-equity indexes tested here earned a positive, significant alpha, even before trading costs. An S&P 500 and T-bill mix of the same
volatility did better. The evidence is about indexes and funds. No study found here gives a retail trader's own after-cost result.

**If the trader sells options anyway,** the least bad case in the evidence is:
- **Market:** S&P 500 index options. Oil, gold and Treasury options also show a premium, but no after-cost retail record was found.
- **Structure:** fully collateralised one-month puts or covered calls, held *in place of* some stock exposure rather than on top of it.
- **What the evidence speaks against:** weekly at-the-money selling, routine same-day selling, and iron condors or butterflies as income.

This reports evidence. It is not advice to trade.

## Top findings
1. **The premium still exists, and has not clearly shrunk.** VIX exceeded the volatility realised over the next 30 days by 4.1 points on average
   (1990 to Nov 2026) and by 3.7 points from 2010. The before-and-after-2010 difference is not significant (t -0.8), although a straight-line
   trend over the whole period is (t -2.2). Gross. [E] Own ✓ [C2]
2. **What sellers earn beyond stock exposure did shrink.** A Chicago Fed working paper finds that alphas on traded S&P 500 options fell to about zero after a
   break around 2010 (data to Dec 2022). [E] ([Dew-Becker and Giglio 2025](https://www.chicagofed.org/-/media/publications/working-papers/2025/wp2025-17.pdf?sc_lang=en)) ✓ [C1]
   The index record agrees through 2026: Cboe PUT made 8.1% a year from 2010, against 9.8% for an equal-volatility stock and T-bill mix. [E] Own ✓ [C6]
3. **Shorter expiries did worse for simple put selling.** The weekly put-write index had an alpha of -3.2% a year from 2010 (t -2.4), before costs. [E] Own ✓ [C7]
   After spread and margin, weekly straddles made 0.17% a month against 1.89% for monthly ones (Dec 2010 to Dec 2019).
   [E] ([Li and Miller 2025](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2025-Greece/papers/LiandMillerTheta2025.pdf)) ✓ [C11]
4. **Wings cap the loss but take much of the income.** Adding a 5% out-of-the-money put to an at-the-money put seller gave up about half of the excess return
   and halved the worst month-end drawdown (-21% to -10%), 2010 to 2026. [E] Own ✓ [C21] Cboe's iron condor index earned 0.3% a year over
   that period, less than T-bills. [E] Own ✓ [C8]
5. **One crash can remove years of income.** In Li and Miller's test, short strangles lost 92% (monthly) and 81% (weekly) of about nine years of profit between
   February and May 2020. [E] ✓ [C13]

## 1. How large is the premium, and has it shrunk?

| S&P 500, 30 days (Own, gross) | 1990-2009 | 2010-2026 |
|---|---|---|
| VIX minus later realised volatility, points | 4.5 | 3.7 |
| Same, variance points | 136 | 86 |
| Share of days with VIX above later realised volatility | 87% | 84% |

- **Published figures agree on size.** VIX averaged 19.3% against 15.1% realised for 1990-2018, a gap of 4.2 points.
  [E] ([Bondarenko 2019, Cboe-published](https://cdn.cboe.com/resources/education/research_publications/PutWriteCBOE19_v14_by_Prof_Oleg_Bondarenko_as_of_June_14.pdf)) ~
- **The usual day looks better than the average.** The median gap is 4.7 points and the mean 4.1 (Own ~). The worst case came in early 2020, when a sale of variance
  lost about 37 times the premium (Own ~).
- **Ordinary stock exposure explains an uncertain share.** In variance points, S&P 500 beta explains about 16% of the premium in 1990-2009 and 87% in 2010-2026. ✓ [C3]
  **That 87% rests on one month-end, 28 February 2020.** Without it the share is about 40% and the remaining alpha is significant (t 4.0). Measured per unit
  of premium, alpha since 2010 is positive either way. [E] Own
- **A variance swap at the VIX level is not something this trader can sell.** The tradable indexes in section 2 show no alpha with or without
  February and March 2020: PUT -0.4% a year (t -0.3) with them, +0.6% (t 0.5) without. [E] Own ~
- **Why it fell.** Dew-Becker and Giglio link the decline to dealers carrying less risk they cannot hedge. That rests on correlation and a model.
  They also suggest, without testing it, that more option sellers added supply. [O] ~

**"The premium is stable and will persist":** half right. The gap has been fairly stable. The part that rewards sellers beyond stock risk has not.

## 2. What option selling earned

### Main table
Costs: Cboe indexes exclude fees and commissions. PUT and WPUT sell at the average traded price in a time window, CNDR at the mid-price.
Fund returns are net of fund fees. "Mix" is the S&P 500 (QQQ for QYLD) plus T-bills at the same volatility. Drawdowns are daily unless noted.

| Strategy | Evidence (period, universe) | Return before and after costs | In- or out-of-sample | Replicated by | Worst drawdown | Access and minimum capital | Confidence |
|---|---|---|---|---|---|---|---|
| Monthly at-the-money put-write | Cboe PUT, 2010-2026 | Before: 8.1%/yr, mix 9.8%. After: see WTPI | Rule-based index; launch date not checked | Direction by Dew-Becker and Giglio; number recomputed by verifier | -28.9% (2020); -37.1% (2008-09) | One cash-secured XSP put, about $74,000 | High |
| Monthly covered call | Cboe BXM, 2010-2026 | Before: 7.2%/yr, mix 10.1%. After: see XYLD | As above | not found | -30.3% (2020); -40.1% (2007-09) | 100 SPY shares or an ETF | High |
| Weekly at-the-money put-write | Cboe WPUT, 2010-2026 | Before: 4.5%/yr, mix 9.2%. After: not found | As above | Bondarenko, 2006-2018, same direction | -25.9% | As PUT | High |
| Short 5% strangle, monthly | Li and Miller, S&P 500, 12/2010-12/2019 | 4.35%/month on margin before, 3.40% after spread | In-sample; 2020 test lost 5.88%/month | not found | Lost 92% of prior profit, Feb-May 2020 | Naked margin; minimum not found (R02) | Medium-low |
| Short 5% strangle, weekly | Same | 2.96%/month before, 2.30% after | In-sample; 2020 test lost 4.84%/month | not found | Lost 81% of prior profit | As above | Medium-low |
| Short straddle, monthly / weekly | Same | 3.22% / 2.08% a month before, 1.89% / 0.17% after | In-sample; 2020 test lost 6.07% / 10.25% a month | not found | not found | As above | Medium-low |
| Iron condor, monthly | Cboe CNDR, 2010-2026 | Before: 0.3%/yr, T-bills 1.5%. After: not found | Rule-based index | not found | -19.7% | Defined risk; index holds bills worth 10 times the maximum loss | High for the index, low for other designs |
| Iron butterfly, monthly | Cboe BFLY, 2010-2026 | Before: -3.2%/yr. After: not found | Rule-based index | Li and Miller weekly version also lost after spread | -54.5% | Defined risk | Medium |
| At-the-money put spread (5% wing) | Own, PUT plus the put bought in PPUT, 2010-2026 | Excess 3.3%/yr against 6.8% for the naked put. After: not found | Hypothetical combination | not found | -10.5% month-end, against -20.7% | About $3,700 at risk per XSP spread | Medium |
| Same-day at-the-money call, delta-hedged | Almeida et al., SPX, 1/2012-3/2025 | Sharpe about 0 before, -0.04 to -0.01 at the bid (annualisation not stated) | In-sample | not found | not found | Intraday hedging needed | Medium |
| Put-write fund | WTPI (formerly PUTW), 3/2016-12/2026 | After: 7.8%/yr, mix 10.9% | Live | n/a | -28.4% | One share | High |
| Covered-call funds | XYLD, 7/2013-12/2026; QYLD, 1/2014-12/2026 | After: 8.0%/yr, mix 11.2%; 7.9%/yr, mix 11.9% | Live | n/a | -33.5%; -24.8% | One share | Medium |
| Active income fund | JEPI, 6/2020-12/2026 | After: 10.6%/yr, mix 11.7% | Live, no 2008 or Feb 2020 | n/a | -13.7% | One share | Medium |
| Collared equity fund | GATEX, 2010-2026 | After: 5.5%/yr, mix 7.3% | Live | n/a | -16.4% | Fund minimum not found | High |
| Commodity variance | Prokopczuk et al., 21 markets, mostly to 2011 | 13 of 21 significant before costs, 7 to 9 after assumed costs | In-sample, synthetic | not found | not found | Futures options; minimum not found | Low |
| Treasury variance | Choi, Mueller and Vedolin 2017 | Sharpe almost 2; still significant after costs (authors) | In-sample; period not in abstract | not found | not found | Futures options; minimum not found | Low |
| Single-stock volatility | Driessen et al., S&P 500 stocks, 1996-2012 | Implied 43.4% against realised 42.0%, not significant at 5%. After: not found | In-sample | not found | not found | not found | Medium |

Verified rows: PUT [C6], WPUT [C7], CNDR and BFLY [C8], WTPI and GATEX [C9], strangles and straddles [C11, C13], same-day [C19], commodities [C17], Treasuries [C18],
stocks [C16], put spread [C21]. The other fund and BXM rows are own calculations, not independently checked.

### What this shows
- **Lower risk is not better risk-adjusted return.** Sharpe ratios from 2010: PUT 0.71, BXM 0.61, S&P 500 0.88. From 1988 to 2009 the related
  30-delta covered-call index (BXMD) did beat stocks: alpha 2.6% a year (t 3.6). It then fell by 3.4 points (t -2.7). [E] Own ~
- **Sellers keep most of the fall and give up much of the rise.** From 2010 PUT moved about 0.77 for each 1.0 of market fall and 0.41 for each 1.0 of rise. [E] Own ~
- **Funds agree.** In a study of 99 options-based funds (Jan 2020 to Jan 2025, net of fees), more than two thirds had lower returns and worse drawdowns than a beta-matched
  mix. The author, AQR, sells alternatives to such funds.
  [E] ([AQR 2025](https://www.aqr.com/Insights/Perspectives/Rebuffed-A-Closer-Look-at-Options-Based-Strategies?aqrPDF=1)) ✓n [C10]
- **An older result went the other way.** For 1996-2014, AQR's covered-call backtest found a Sharpe near 1.0 for the short-volatility part, though it was only 10% of the
  risk. No costs were shown. [E] ([Israelov and Nielsen 2015](https://abramofranchetti.github.io/FireSWR/covered_call/Covered%20Calls%20Uncovered.pdf)) ~

### Costs
- **Old studies:** paying the spread cut short-put returns by 4 to 6.9 points of premium a month (1996-2002) ✓ [C15]. Simulated margin calls turned a portfolio with a
  short strangle from +2.7% to -1.0% a month (1985-2001) ✓ [C14].
  [E] ([Santa-Clara and Saretto, working paper](https://www.anderson.ucla.edu/documents/areas/fac/finance/santa_clara_option.pdf))
- **A longer sample points to smaller costs.** At-the-money S&P 500 options averaged a quoted spread of 0.28 to 0.30 volatility points at 10-30 days, and 0.46 to 0.47 at 1-9 days (1996-2025).
  [E] ([arXiv 2509.08096](https://arxiv.org/pdf/2509.08096)) ~
- **Rough drag from those figures (own estimate):** about 0.2% of notional a year for one-month at-the-money selling and 0.6% for weekly, paying half the spread once per sale.
  Costs are therefore not the main problem for monthly index selling. The missing alpha is.

### By account size
XSP is one tenth of SPX ([Cboe](https://www.cboe.com/tradable-products/sp-500/xsp-options/)). At the 28 December close of 7,419, one cash-secured at-the-money
XSP put ties up about $74,000 and one SPX put about $742,000.

| Account | Fully collateralised | What changes |
|---|---|---|
| USD 25,000 | None | Only spreads or a fund fit. Spreads give up about half of the income. Cboe also lists $750-notional Nanos; their liquidity was not checked |
| USD 100,000 | One XSP put (74% of the account) | All in one expiry and strike |
| USD 500,000 | Six XSP puts (89%) | Expiries can be staggered. One SPX put would need borrowing |

Margin rules belong to R02 and sizing to R18.

## 3. Where else the premium exists

Own figures: implied index minus volatility realised over the next 30 days. Gross, overlapping daily data.

| Market | Gap, points | Period | Reading |
|---|---|---|---|
| S&P 500 | 3.7 | 2010-2026 | Present |
| Nasdaq-100, Russell 2000 | 2.9, 3.5 | 2009-2026 | Present |
| Oil (USO) | 6.1 ✓ [C20] | 2009-2026 | Present, on a much higher volatility level |
| Gold (GLD) | 2.3 ✓ [C20] | 2009-2026 | Present |
| Treasuries (TLT) | 1.5 ✓ [C20] | 2004-2026 | Present, small |
| Gold miners (GDX) | 0.5 (t 0.5) | 2011-2026, with a gap | Absent |
| AAPL, AMZN, GOOGL, GS, IBM | 2.6 to 3.9 | 2011-2026 | Present, but five survivors, not a sample |

- **Single stocks are weak on average.** The average gap across S&P 500 stocks was not significant at the 5% level (p 0.08), yet 410 of 919 stocks individually showed one.
  [E] ([Driessen et al.](https://www.netspar.nl/wp-content/uploads/061_Driessen.pdf)) ✓n [C16] The five large names above fit that minority.
- **Commodities.** Thirteen of 21 markets had a significant seller premium before costs, and 7 to 9 after two assumed cost levels. Samples mostly end in 2011, and the
  authors urge caution. [E] ([Prokopczuk et al. 2017](https://centaur.reading.ac.uk/70494/1/Variance%20risk%20in%20Commodity%20Markets%20MArch%202017.pdf)) ✓n [C17]
- **Treasuries.** A synthetic short variance position had a Sharpe of almost two and stayed significant after costs, but only the abstract was readable.
  [E] ([Choi, Mueller and Vedolin 2017](https://econpapers.repec.org/RePEc:oup:revfin:v:21:y:2017:i:3:p:987-1022.)) ✓ [C18]
- **Currencies.** One-year volatility swaps averaged 0.8 points above realised volatility in developed currencies.
  [E] ([Della Corte et al.](https://spiral.imperial.ac.uk/server/api/core/bitstreams/c988ac14-6658-4c33-aa07-b4a8d70e94a1/content)) ~ No seller return was found.
- **Sector ETFs.** 0.0 to 0.9 points, and negative for energy, against *past* realised volatility in a master's thesis. Weak evidence.
  [E] ([Aalto 2025](https://aaltodoc.aalto.fi/server/api/core/bitstreams/c58d299a-4e6a-4d63-8fe5-f33195678a78/content)) ~

### Same-day and weekly options
- **The headline is true only when annualised.** From 2012 to mid-2023 the same-day variance premium was about five times that of 11-22 day options per year, but only about 0.01% a day.
  The authors call it "hardly profitable" after hedging and costs. [E] ([Dim, Eraker and Vilkov 2024](https://westernfinance-portal.org/viewpaper?n=950096)) ✓ [C5]
- **Each trade earns less and risks more.** Since May 2022, selling one day of variance kept 12% of the premium on average, against 26% for 30 days. The worst single day
  lost 33 times the premium. Gross. [E] Own ~
- **Selling every day did not pay.** Delta-hedged same-day calls had a Sharpe near zero before costs and negative at the bid, at every entry time tested.
  [E] ([Almeida et al. 2025](https://fmai.memberclicks.net/assets/docs/Derivatives2025/Almeida.pdf)) ✓ [C19] Their *selective* rule made money until 2022 and faded
  once daily expiries arrived ~.
- **Weekly strangles are the exception.** They earned less than monthly ones but with half the volatility (2.30% ± 4.54% against 3.40% ± 8.63% a month), so a better Sharpe
  before 2020. The 5% strike is also further away in weekly terms, which hides more of the risk in rare crashes. [E], reading [O] ~

### Overnight against intraday
Delta-hedged S&P 500 option buyers lost about 1% a day overnight and gained about 0.3% in the trading day, before costs, in a 2020 study whose data run from 2004 to 2013 (dates from
a secondary summary). [E] ([Muravyev and Ni](https://econpapers.repec.org/RePEc:eee:jfinec:v:136:y:2020:i:1:p:219-238)) ✓n [C4] So sellers who enter at the open and
exit at the close held the losing part. No later check was found.

**"The premium is strongest in the shortest expiries":** not supported per unit of risk or after costs.

## 4. How bad are the losses?

Fall from the high, and calendar days from that high to full recovery. Own, daily closes, gross. PUT and BXM rows for 2020 were verified for PUT only [C25].

| Event | PUT | BXM | PUTY (2% out-of-the-money puts) | Iron condor (CNDR) | S&P 500 total return |
|---|---|---|---|---|---|
| Oct 1987 | not found | not found | -40.6% / 755 | -19.8% / 380 | -33.5% / 701 (price only) |
| 2007-09 | -37.1% / 899 | -40.1% / 1,469 | -33.0% / 971 | -10.6% / 274 | -55.2% / 1,637 |
| Feb 2018 | -7.6% / 115 | -7.7% / 49 | -6.0% / 41 | -5.9% / 30 | -10.1% / 180 |
| Mar 2020 | -28.9% / 322 | -30.3% / 396 | -27.3% / 396 | -11.2% / 1,158 | -33.8% / 173 |
| Aug 2024 | -5.0% / 24 | -5.1% / 29 | -3.8% / 13 | -3.2% / 13 | -8.5% / 65 |
| Apr 2025 | -15.1% / 204 | -15.5% / 240 | -12.7% / 202 | -10.2% / 356 | -18.8% / 127 |

- **After the larger fast crashes, sellers recovered more slowly than stocks.** In 2020 and 2025 they took most of the fall and then had their rebound capped. After the milder falls of 2018 and 2024 PUT recovered sooner.
- **A put seller can lose more than the index in a day.** On 19 October 1987 PUTY fell 29.8% against 20.5% for the S&P 500, because option prices themselves jumped. ✓n [C25]
  This is index history that starts in 1986, and probably reconstructed.
- **Monthly records hide risk.** PUT's 2008-09 fall is 32.7% at month-ends and 37.1% on daily closes.
- **Leverage turns drawdowns into ruin.**
  - LJM, a manager selling options, lost over 80% on 5-6 February 2018, the CFTC alleged. [E] ([CFTC 2021](https://www.cftc.gov/PressRoom/PressReleases/8392-21)) ✓ [C24]
  - Catalyst's fund, short S&P 500 futures calls, fell almost 18% in February 2017 while the market *rose* about 3%, the CFTC alleged.
    [E] ([complaint](https://cftc.gov/media/3356/enfedwardswalczak012720/download)) ~
  - Allianz Structured Alpha lost over $7 billion in March 2020. Prosecutors alleged the manager had secretly bought cheaper hedges than promised.
    [E] ([OCCRP](https://www.occrp.org/en/news/german-allianz-pays-6b-to-settle-fraud-scandal-in-the-us)) ~
- **Margin calls come when cash is scarcest.** On 19 October 1987 end-of-day calls at the CME were about ten times normal.
  [E] ([Federal Reserve 2007](https://www.federalreserve.gov/pubs/feds/2007/200713/200713pap.pdf)) ~

### Do wings or tail hedges fix it?
- **Wings work as a cap, at a real price.** At equal volatility, 2010 to 2026, the put spread earned 3.3% a year above T-bills with a -10.5% month-end drawdown. A smaller naked position earned
  4.0% with -12.5%. Selling less does nearly the same job. [E] Own ~
- **For 2%-out-of-the-money puts, the 5% wing took 71%** of the excess return from 2010 and 79% from 1988. [E] Own ~
- **An independent paper agrees on cost.** Crash insurance took about half of the monthly straddle's income at mid-prices. Weekly insured versions lost money after the spread. [E] ✓ [C12]
- **In 2020 wings helped monthly sellers and hurt weekly ones.** Monthly condors lost 2.97% a month on average against 5.88% for strangles (Jan 2020 to Feb 2021). For weekly
  positions the insured versions lost more. [E] Li and Miller ~
- **Standing long-put hedges cost over 7% a year** (one-month at-the-money S&P 500 puts, 1985-2018, before costs).
  [E] ([Harvey et al. 2019, Man Group co-authors](https://people.duke.edu/~charvey/Research/Published_Papers/P140_The_best_of.pdf)) ✓ [C22]

**"Buying cheap wings makes option selling safe at small cost":** not supported. Wings limit the loss per trade, but not a run of losing trades: Cboe's butterfly index fell 54.5% with every trade capped.

## Where sources disagree

| Question | Position A | Position B | When each holds |
|---|---|---|---|
| Has the premium shrunk? | Yes: option alphas about zero since 2010 (Dew-Becker and Giglio) | No: implied minus realised is nearly unchanged (Own) | A measures return beyond stock risk. B measures the raw gap. |
| Does stock beta explain what is left? | Almost all of it, 2010-2026, in variance points | Less than half, without one month-end or per unit of premium | Depends on how much weight a crash gets. A seller cannot leave the crash out. |
| Is put selling abnormally profitable? | Returns not justified by standard models (Santa-Clara and Saretto, 1985-2002) | Large returns on far puts are statistically insignificant against standard models ([Broadie et al. 2009](https://econpapers.repec.org/RePEc:oup:rfinst:v:22:y:2009:i:11:p:4493-4529)) ~ | Samples are short and hold few crashes. |
| Do strangles pay after costs? | Yes: 2.3% to 3.4% a month on margin, 2010-2019 (Li and Miller) | No: negative after margin calls, 1985-2001 (Santa-Clara and Saretto) | A had no crash. Its own 2020 test was negative. |
| Are tail hedges worth it? | Yes: a 3.33% overlay beat the S&P 500 by 3.6 points a year over 12 years ([Universa, self-reported](https://www.institutionalinvestor.com/article/2bsxbe3qsygknlfwk81z4/culture/calpers-cio-called-out-by-ex-head-of-tail-risk-program)) ~ | Mostly no: AQR makes a stronger overall case for trend following except in fast falls, and says holding less stock usually beats puts ([2021](https://www.Aqr.Com/-/media/AQR/Documents/Journal-Articles/Journal-of-Systematic-Investing-Vol-1-Issue-1--Tail-Risk-Hedging-AQR.pdf?sc_lang=en), [2018](https://www.aqr.com/Insights/Research/White-Papers/Pathetic-Protection-The-Elusive-Benefits-of-Protective-Puts?aqrPDF=1)) ✓n [C23] | Both sell what they recommend. Universa's window holds two crashes and its trades are not public. AQR tests simple, fixed put buying. |
| Independent view on tail hedges | Monthly protection cost under 2% a year over 29 years ([FAJ 2016 summary](https://rpc.cfainstitute.org/research/financial-analysts-journal/2016/the-disaster-risk-equation)) ~ | Simulated hedges lagged holding less risk unless well timed ([MSCI](https://www.msci.com/research-and-insights/blog-post/did-hedging-tail-risk-pay-off)) ~ | Strike and cost assumptions of A were not established. |

## Outdated or superseded
- **Option-writing records that stop before 2010** no longer describe the market. The often-quoted PUT advantage over the S&P 500 (1986-2015) has not continued: PUT made 8.1% a year from 2010 against 13.9%.
- **PUTW is now WTPI.** It also changed its strategy in April 2025, so its record spans two put-write rules.
- **Bid-ask costs from 1996-2002** probably overstate today's costs for S&P 500 options (compare section 2, Costs). [O]

## Method and limitations
- **Work done:** 4 researchers (20 calls each), 2 follow-up researchers (16 each), 1 brief review, 5 verification batches. 25 claims: 19 supported, 6 partial and reworded, 0 contradicted.
- **Quotes:** every evidence quote passes `check_quotes.py`. Two that could not be checked were dropped and replaced.
- **Own calculations:**
  - Realised volatility uses daily closes. Overlapping windows are handled with autocorrelation-robust errors.
  - Index records exclude commissions and spreads, and are hypothetical.
  - The put-spread test combines two index records. It was not traded.
  - VIX is not at-the-money implied volatility and overstates what an at-the-money seller receives.
- **Blocked hosts:** nber.org PDFs, osf.io, wisdomtree.com, businesswire.com, globalxetfs.com, am.jpmorgan.com, several university sites, and justice.gov (empty pages). SSRN, SEC, CME, OCC and Wiley were already
  known to refuse. Effect: Vilkov's same-day study was not read, Treasuries rest on an abstract, and Allianz on a press report.
- **Not found:**
  - account-level results of US retail option sellers;
  - after-cost studies of listed commodity, Treasury or currency option selling;
  - an after-cost study of iron condors against naked selling outside Li and Miller;
  - what option writers lost in dollars in October 1987, or in August 2024 and April 2025.

## Open questions
- Does selling only when implied volatility is high against a forecast restore the alpha? R06 owns the forecast. Almeida's selective rule suggests timing mattered until 2022.
- Do one-month options on gold, oil and Treasury ETFs or futures pay after real bid and ask prices, 2012-2026? This is the most useful next test, and needs option quotes (R03, R16).
- Would three-month options do better? The gross gap is larger (5.1 points, 2010-2026, Own ~), but no tradable record was found.
