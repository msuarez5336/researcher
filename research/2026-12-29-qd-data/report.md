# Data for options and futures research (set run R03)

*Research run `research/2026-12-29-qd-data/` · as of 2026-12-29 · tier: STANDARD*

**For:** a US individual trading their own money through a retail broker, able to code, open to options
and futures. **Decides:** which datasets to buy, which to collect free, and in what order.

Tags: [E] measured result or documented fact · [O] opinion or judgement · ✓ checked by an independent
claim-verifier · • quote matched to the source page, not independently verified · ~ unverified.
All vendor facts are the vendor's own description (self-reported) and all prices were seen on 2026-12-29.
Nobody has tested the quality of these datasets for this run. Codes in braces are evidence ids.

## Answer
Collect the free official data first, then buy two things, each only when the run that needs it starts:
**ORATS end-of-day option history (USD 599 once)** for the option runs, and **Norgate futures (USD 270 a
year)** for the futures runs. Together they cost USD 869, inside the USD 2,000 tier. Intraday data and
options on futures can wait: both can be bought later in small pieces. [O]

| Order | Get | Cost | Buy when | Why this one |
|---|---|---|---|---|
| 1 | Treasury yields, CFTC positioning, Cboe volatility indexes, Cboe VIX futures by contract | Free | Now | Official, long, and needed by almost every run |
| 2 | DoltHub option chains; Databento's USD 125 new-user credit | Free | Now, to build and test code | Real quotes, but too thin for conclusions (see below) |
| 3 | ORATS history | USD 599 once | Option selling (R08) starts | Cheapest full-market bid/ask history found that covers 2008 and states that it keeps delisted names |
| 4 | Norgate futures | USD 270 for 12 months | Systematic futures (R10) starts | Individual contracts back to about 1980, so the roll is under your control |
| 5 | ThetaData Options Standard | USD 80 a month | A strategy needs intraday quotes, or ORATS needs a cross-check | 10 years, monthly billing |
| 6 | Databento CME history | Per GB | Options on futures are in scope | Only priced source found for them |

**By budget**
- **Free:** rows 1 and 2. Enough for volatility-index, VIX-futures, rates and positioning work. Not enough
  to test option selling or a diversified futures program.
- **Under USD 100 a month:** Norgate (about USD 23 a month, paid yearly) plus one or two months of ThetaData
  at USD 80 when needed. ThetaData's 10 years miss 2008.
- **Up to USD 2,000 once:** rows 3 and 4 (USD 869). Keep the rest for Databento files or a second option
  source.

**By account size:** USD 869 is 3.5% of USD 25,000, 0.9% of USD 100,000 and 0.2% of USD 500,000. Adding
ORATS updates (USD 99 a month) brings the first year to USD 2,057: 8.2%, 2.1% and 0.4%. At USD 25,000, buy
only the one dataset for the strategy you test first, and skip the updates until something survives testing. [O]

## Top findings
1. **Usable option quote history is not expensive.** ORATS sells individuals its history from 2007 for USD 599
   once and says it keeps delisted tickers. HistoricalOptionData.com sells 2002 to today for USD 1,150 with bid
   and ask. [E] ✓ ([ORATS](https://orats.com/near-eod-data), [HistoricalOptionData](https://historicaloptiondata.com/)) {SQ1-1, SQ1-2, SQ1-5, LEAD-34}
2. **ORATS's snapshot time is not constant.** The "14 minutes before the close" timing holds only from 2019. From
   October 2014 through 2018 the time varied, and earlier files use closing data. This corrects two earlier runs
   of this repo. Test the periods separately. [E] ✓ ([ORATS](https://orats.com/near-eod-data)) {LEAD-8}
3. **An unadjusted continuous futures series can turn a near-total loss into a gain.** On Cboe's own VIX futures
   files, 26 March 2007 to 28 December 2026, splicing front months without adjustment shows +33.5%. A position
   held and rolled lost 54.4% a year, more than 99.99% in total. Changing the roll day moves that to between
   -51.7% and -54.6%. No costs. VIX futures are an extreme case. [E] own calculation, not independently checked
   ([files](https://www.cboe.com/us/futures/market_statistics/historical_data/), `notes/vx_roll_check.py`) {LEAD-20, LEAD-21}
4. **Filtering options on their later prices inflates results.** A later paper reports that such filters raised
   Sharpe ratios in published option strategies about tenfold, from 0.5 to above 5. We could not read the original
   study. [E] ✓ narrowed ([arXiv 2604.07880](https://arxiv.org/pdf/2604.07880)) {SQ3-7}
5. **Good free data exists for everything except broad option quotes and multi-market futures.** VIX daily from
   1990, VIX futures by contract from 2004, Treasury yields from 1990, CFTC positioning from 1986. [E] ✓ for VIX futures, • for the rest
   {SQ2-4, LEAD-18, LEAD-29, SQ2-2}

## Option quotes

| Dataset | Coverage and history | Granularity | Bid and ask | Greeks | Price (seen 2026-12-29) | Known problems |
|---|---|---|---|---|---|---|
| [ORATS near end-of-day](https://orats.com/near-eod-data) | About 6,000 US symbols including indexes and delisted names, 2007– | One snapshot a day | Yes | Yes, with IV | USD 599 once; USD 99 a month for updates | Snapshot time changed (finding 2). Underlying price is implied from options, so get stock prices elsewhere {LEAD-9}. Files downloadable for 14 days only {LEAD-10} |
| [HistoricalOptionData.com](https://historicaloptiondata.com/) | About 5,900 underlyings, 2002– | End of day | Yes | From level 2 | USD 1,150 / 1,495 / 2,035 by level; last 5 years USD 615 / 945 / 1,415 | Quote time and delisted names: not found |
| [DiscountOptionData](https://discountoptiondata.com/) | US stocks and indexes, 2005– | End of day | Yes | In one file version | "a few hundred dollars"; exact price not found | Claims about 6,000 symbols but lists 3,100 to 4,700 a year. Delisted names: not found |
| [ThetaData](https://www.thetadata.net/pricing) | US stock and index options; 6, 10 or 14 years by tier | 1 minute (USD 40 tier), tick from USD 80 | Yes, stated for USD 80 and up | Endpoints exist (earlier run) | USD 40 / 80 / 160 a month | Personal use only. Whether files may be kept after cancelling: not found |
| [Databento OPRA](https://databento.com/datasets/OPRA.PILLAR) | All US listed options; 1-minute quotes from 2013-04 | 1 minute; finer from 2023-03 | Yes | No (earlier run) | USD 2 per GB for 1-minute quotes; USD 125 credit | Full-market size is large: ask its cost tool first |
| [Cboe DataShop](https://datashop.cboe.com/option-eod-summary) | US stock, ETF and index options, 2012– | 15:45 ET and close | Yes | Paid add-on | Not found; index quotes need a licence from USD 1,000 a month (earlier run) | No options on futures |
| [FirstRate Data](https://firstratedata.com/b/49/historical-options-data) | 5,800 active and 4,000 delisted names, 2010– | Daily | Yes | Yes | Bundle not found; updates about USD 79 a month | Page says both "10 years" and "starting 2010" |
| [Alpha Vantage](https://www.alphavantage.co/documentation/) | Per symbol and date, 2008– | Daily chain | Not found | Yes | From USD 49.99 a month | Delisted names: not found |
| [Massive](https://massive.com/options) | All US options; 2, 4 or 5+ years by tier | Minute bars from trades (earlier run) | Quotes only on the USD 199 tier | Current only on USD 29 and 79; history back to 2022 on USD 199 {LEAD-42} | USD 29 / 79 / 199 a month | Gaps in quiet contracts (earlier run) |
| [EODHD](https://eodhd.com/lp/us-stock-options-api) | US stocks, since Q4 2023 | Daily | Yes | Yes | USD 29.99 a month | Too short to test on |
| [iVolatility](https://www.ivolatility.com/data-cloud-api/) | 2005– (earlier run) | Not found | Not found | Yes | From USD 63 a month, billed yearly | Which plan includes history: not found |
| [OptionsDX](https://www.optionsdx.com/product/spx-option-chain/) | SPX, SPY and a few others; SPX 2010 to 2023 | End of day to 1 minute | Yes | Yes | USD 0 to 50 per product | Stops in 2023. Which files are free: not found |
| [DoltHub](https://www.dolthub.com/repositories/post-no-preference/options) | Selected stocks and ETFs, early 2019 to now | Daily, weekly in older data ~ | Yes | Yes, with IV | Free | See below |
| QuantConnect (AlgoSeek) | 4,000 stock symbols, SPX, VIX, NDX, 2012– (earlier run) | Minute (earlier run) | Not found | Not found | Not found | Not re-checked |
| [OptionMetrics IvyDB US](https://optionmetrics.com/united-states/) | All US stock and index options, 1996– | End of day | Yes | Yes | Not found; sold to institutions | Most papers use it; see the errors table. University access only, realistically [O] |

**Is there usable free data?** Partly. DoltHub's option table has real bid and ask, IV and Greeks from early 2019 (first date seen 2019-02-09, nothing before 2019) to yesterday. But we
queried it directly and it has no volume or open interest columns, no SPX rows on 2026-12-28, and only four SPY expirations with 27 strikes
each that day. That is enough to build a pipeline, not to judge a strategy. [E] ✓ narrowed {LEAD-14 to LEAD-17}
No free source was found that is current, broad and deep.

**Options on futures** are missing from every option vendor above whose scope we could confirm; Cboe rules them
out explicitly {SQ1-3}. Databento covers all CME futures and options on futures from June 2010, with settlement
prices and open interest at USD 1 per GB. The per-GB prices come from data embedded in its pages, not the visible
text, so confirm them with its cost tool. [E] ✓ {LEAD-4, LEAD-5, LEAD-35}

## Futures, volatility, rates, dividends, positioning

| Dataset | Coverage and history | Granularity | Contracts or continuous | Price (seen 2026-12-29) | Known problems |
|---|---|---|---|---|---|
| [Cboe VIX futures](https://www.cboe.com/us/futures/market_statistics/historical_data/) ([archive example](https://cdn.cboe.com/resources/futures/archive/volume-and-price/CFE_K04_VX.csv)) | VIX futures, 2004– | Daily, with open interest | Individual | Free ✓ | Prices were quoted at 10 times today's scale until 2007-03-23 ([circular](https://cdn.cboe.com/resources/regulation/circulars/general/CFE-IC-2007-003.pdf)) ✓. 842 traded rows in 2013 show a settlement of 0 {LEAD-22} |
| [Cboe volatility indexes](https://www.cboe.com/tradable_products/vix/vix_historical_data/) | VIX and SKEW 1990–, VVIX 2006–, VIX3M 2009–, VIX9D 2011– | Daily | Index | Free • | Not found |
| [Norgate futures](https://norgatedata.com/futurespackage.php) | About 100 markets, back to about 1980 with exceptions | Daily, settlement | Both; continuous is unadjusted or arithmetic back-adjusted | USD 148.50 for 6 months, USD 270 for 12 ✓ | No ratio-adjusted series: build your own from contracts |
| [Databento CME](https://databento.com/datasets/GLBX.MDP3) | All CME futures and options on futures, 2010-06– | Tick to daily | Individual | From USD 1 per GB; Standard plan USD 199 a month since June 2026 ✓ | No settlement where a contract has no open interest or volume |
| [FirstRate futures](https://firstratedata.com/b/29/futures-most-active) | 130 markets, 2008– | 1 minute to daily | Both; unadjusted, absolute and ratio | Bundle not found; updates USD 59.95 a month • | Misses the start of the 2000s |
| [Massive futures](https://massive.com/futures) | CME group markets; 2, 5 or 7+ years by tier | Minute bars | Not found | USD 29 / 79 / 199 a month • | Short |
| [QuantConnect futures](https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/algoseek/us-futures) | 157 contracts, May 2009– | Tick to daily | Both | Not found | Sugar is the only ICE market |
| [Portara](https://portaracqg.com/), CSI, Tick Data | Portara daily from 1899 | Daily to tick | Both (Portara) | Not found | — |
| [Treasury par yields](https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics) | 1990– | Daily | Curve | Free • | Par yields from indicative quotes, not zero rates |
| [Fed H.15](https://www.federalreserve.gov/releases/h15/) | Start not found | Daily, 4:15 pm | Series | Free • | FRED carries it (earlier run); FRED did not answer here |
| [CFTC positioning](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalCompressed/index.htm) | Legacy report 1986–, detailed reports June 2006– | Weekly | — | Free • | Tuesday data, published Friday 3:30 pm ET. Date signals by release, not by Tuesday |
| [EODHD](https://eodhd.com/financial-apis//api-splits-dividends/) dividends and splits | Longest US payers to 1970 | Per event | — | Free plan: 1 year. Paid from USD 19.99 a month; which plan has full dividends: not found | Not found |
| [Databento corporate actions](https://databento.com/blog/corporate-actions) | Dividends, splits, other events | Per event | — | From USD 299 a month (launch post) | Too expensive here |

**Are free continuous series good enough?** Only for charts and rough checks. [O]
- *Against:* finding 3, and a December 2026 preprint on 17 commodity markets (2016 to 2023, out of sample, not
  replicated). Roll-aware forecasts scored Sharpe ratios of about 2.6 to 3.1 on unadjusted front-month prices at
  5- and 22-day horizons. The same positions made 0.00 to 0.36, before costs, on returns without roll jumps.
  [E] ✓ narrowed ([arXiv 2612.04031](https://arxiv.org/pdf/2612.04031)) {SQ3-16}
- *For:* for stock-index futures, five different roll-date rules gave no significant difference in returns.
  [E] • abstract only ([Carchano and Pardo 2009](https://ideas.repec.org/a/wly/jfutmk/v29y2009i7p684-694.html)) {SQ2-15}
- So *when* you roll may matter little, at least for stock indexes. Whether you *remove the roll jump* matters a lot.
- No study was found that measures difference-adjusted against ratio-adjusted series on strategy returns.
  Difference adjustment can produce negative prices {SQ2-17}. Compute percentage returns from the contract held.

## Errors in the data and what cleaning does

| Error | Where documented | Usual fix | Measured effect |
|---|---|---|---|
| Later-information filters | Duarte, Jones, Khorram, Mo and Wang; [O'Donovan and Yu 2024](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2024-Lisbon/papers/OptionTC_Names.pdf) | Filter only on what was known at entry | Sharpe about 0.5 to above 5 in re-examined strategies ✓ narrowed, secondhand. Gross monthly returns fell from 2.27% to 0.10% (2012 to 2020) and 1.52% to 0.19% (1996 to 2016) ~ search summary only {SQ3-10} |
| Noisy quotes (bid-ask bounce) | [Duarte, Jones and Wang, 2019 version](https://optionmetrics.com/?p=308) | Bias correction; signal and entry price from different times | Over 50 basis points a day in some cases ✓. A later paper says the correction flips the sign of the single-stock volatility premium • secondhand {SQ3-4} |
| Option and stock prices at different times | [Wallmeier 2024](https://folia.unifr.ch/documents/328590/files/jfutm_2024_qualityissuesofimpliedvolatilities.pdf) | Underlying implied from put-call parity | OptionMetrics records US options at 3:59 pm against 4:00 pm stock closes • {SQ3-1}. Size on returns: not found |
| Wrong implied volatility | Wallmeier 2024 | Recompute with implied dividends | Traced to wrong dividends in European stock options • {SQ3-2}. Size: not found |
| Zero bids, crossed quotes | [Index-option filter list, JFQA 2022](https://static.cambridge.org/content/id/urn:cambridge.org:id:article:S0022109022000333/resource/name/S0022109022000333sup001.pdf) | Require bid above 0 and below ask | Not found on its own |
| Wide spreads | [Heston et al.](https://www.acem.sjtu.edu.cn/sffs/2021w/pdfs/3.pdf) | Drop straddles with a spread over 50% of value | Not found. Spreads averaged 24% at entry and 57% at exit in O'Donovan and Yu • {LEAD-27} |
| Open-interest filter | Heston et al. | Apply only in the holding period | Dropping it before entry adds up to 50% more data • {SQ3-12} |
| Delisted and merged names | O'Donovan and Yu 2024 | Fill in the final price | At most 7 basis points a month ✓. Only for names already in the data; a vendor that omits dead names entirely is a different, unmeasured problem |
| Corporate actions | Heston et al. | Split-adjust the contract | Not found |
| Futures roll jumps | See the section above | Returns from the contract held | See the section above |
| Open-interest lag | Earlier run; ORATS says "updated by OCC the night before" {LEAD-36} | Use the prior day's figure | Not found |

**Do standard filters bias results?** They can. Dropping bad quotes *at entry* is normal practice. Applying the same
rule *at exit* removes options that moved a long way, which are losses for a hedged option
seller. [E] • {LEAD-24, LEAD-40}
That matters directly here, because option selling is the strategy R01 ranks first.

**Working rules for later runs** [O]
1. Filter at entry only. At exit, a zero bid is a price: buy back at the ask, or sell at zero.
2. Keep every rejected row with the reason, and report results with and without the filters.
3. Take the signal and the entry price from different snapshots.
4. Use the date a figure was published (open interest, CFTC data), not the date it describes.
5. Split ORATS tests at October 2014 and January 2019.
6. Before paying, ask the vendor for one delisted name and one split, and compare a day with a second source.

Costs decide more than cleaning: of 24 option long-short strategies (delta-hedged US stock options, September 2003 to
December 2021, in-sample working paper, no replication found), 17 had significant gross returns and none had a significantly
positive return after trading costs, before cost-saving methods. With those methods 7 recovered.
[E] ✓ narrowed ([O'Donovan and Yu](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2024-Lisbon/papers/OptionTC_Names.pdf)) {LEAD-23}

## Where sources disagree
| Question | Position A | Position B | When each holds |
|---|---|---|---|
| Does roll method matter? | No (Carchano and Pardo) | Yes (2612.04031; our VIX check) | A: roll *date*, stock indexes. B: *unadjusted* jumps, commodities and VIX |
| Does noise in the hedge ratio matter? | Small (Duarte et al., as cited) | Grows with hedging frequency ([Molnar 2025](https://fmai.memberclicks.net/assets/docs/Derivatives2025/Molnar.pdf), simulation) • | A: no re-hedging. B: frequent re-hedging |
| Do missing names bias results? | At most 7 basis points a month | General warnings, no measurement found | A: names in the data at entry |

## Outdated or superseded
- "ORATS snapshots are taken 14 minutes before the close": true only from 2019 (earlier runs of this repo).
- "Massive has no historical Greeks on any plan" (earlier run): its USD 199 plan now lists them, back to 2022. •
- Databento CME Standard at USD 179 a month: USD 199 for new customers since 2026-06-22.
- CFTC page text saying the detailed reports start in September 2009: its own FAQ and files go back to June 2006.
- Third-party price lists for Massive (formerly Polygon.io) differ from its own page; use its page.

## Method and limitations
- Three `researcher` agents (14 or 15 calls each by their own count), lead follow-up on gaps, three `claim-verifier` batches (15 claims: 11 supported,
  4 partial and narrowed).
- **Refused or failed today:** cmegroup.com, theocc.com, sec.gov, papers.ssrn.com, onlinelibrary.wiley.com,
  academic.oup.com, sciencedirect.com, deltaneutral.com, core.ac.uk, nd.edu, uni-konstanz.de and ouci.dntb.gov.ua (403);
  fred.stlouisfed.org, stooq.com and nasdaq.com (no answer); barchart.com (empty).
- So these were not read: Duarte et al. on later-information filters, the published version of "Very Noisy Option
  Prices", Battalio and Schultz beyond the abstract, and the filter appendix of Constantinides, Jackwerth and
  Savov. Goyal and Saretto's filter list was not found. CME's own data prices are unknown.
- Prices not shown on the vendor's page: Cboe DataShop, FirstRate bundles, DiscountOptionData, Portara, CSI, Tick
  Data, OptionMetrics.
- The VIX futures check is this run's own calculation, without a second implementation.
- One late addition (Massive historical Greeks) was quote-checked but not sent to a verifier.
- "Cheapest" means cheapest with a visible price. DiscountOptionData may be cheaper.

## Open questions
- Does ORATS history really contain dead names and correct splits? Test on the sample before relying on it.
- May ThetaData files be kept and used after cancelling? Ask support.
- What would settlement prices for one CME options-on-futures product cost at Databento? Its cost tool answers this free.
- How much do difference- and ratio-adjusted futures series differ on a real trend rule? R10 or R15 can measure it.
