# Sources: data for options and futures research (R03)

*As of 2026-12-29. Ranked by usefulness to the question. ✓ claim independently verified · • quote matched to the original · ~ unverified · ✗ unreachable. Vendor pages carry no publication date; all were seen on 2026-12-29.*

## Official and academic sources
| # | Source | Type | Date | Status | Verdict |
|---|---|---|---|---|---|
| 1 | [Cboe VIX futures files](https://www.cboe.com/us/futures/market_statistics/historical_data/) | Exchange | current | ✓ | Free individual contracts from 2004; fix the 2007 scale change |
| 2 | [CFE circular IC07-03](https://cdn.cboe.com/resources/regulation/circulars/general/CFE-IC-2007-003.pdf) | Exchange | 2007-03-07 | ✓ | Explains the tenfold price change |
| 3 | [CFTC Commitments of Traders](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm) | Regulator | current | • | Free; its FAQ, not the file list, gives the right start dates |
| 4 | [Treasury par yields](https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics) | Government | current | • | Free, 1990 on |
| 5 | [O'Donovan and Yu](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2024-Lisbon/papers/OptionTC_Names.pdf) | Working paper | 2024-04 | ✓ | Best source here: full filter list, delisting fix and costs. Use in R08, R15, R16 |
| 6 | [Roll effects in commodity forecasts, arXiv 2612.04031](https://arxiv.org/pdf/2612.04031) | Preprint | 2026-12 | ✓ narrowed | Use Table 6, not the abstract; not replicated |
| 7 | [Corporate bond replication paper, arXiv 2604.07880](https://arxiv.org/pdf/2604.07880) | Preprint | 2026-04 | ✓ narrowed | Secondhand on option filters |
| 8 | [Very Noisy Option Prices, 2019 version](https://optionmetrics.com/?p=308) | Working-paper abstract | 2019-12 | ✓ | Don't credit the 50 basis points to the 2024 published version |
| 9 | [Wallmeier](https://folia.unifr.ch/documents/328590/files/jfutm_2024_qualityissuesofimpliedvolatilities.pdf) | Journal article | 2024 | • | Errors in OptionMetrics implied volatility |
| 10 | [Heston et al.](https://www.acem.sjtu.edu.cn/sffs/2021w/pdfs/3.pdf) | Working paper | 2021 | • | Clear entry and holding filters |
| 11 | [Index-option filter list, JFQA supplement](https://static.cambridge.org/content/id/urn:cambridge.org:id:article:S0022109022000333/resource/name/S0022109022000333sup001.pdf) | Journal appendix | 2022 | • | Copyable filter list for SPX |
| 12 | [Carchano and Pardo](https://ideas.repec.org/a/wly/jfutmk/v29y2009i7p684-694.html) | Journal abstract | 2009 | • | Roll date, stock indexes only |
| 13 | [Molnar](https://fmai.memberclicks.net/assets/docs/Derivatives2025/Molnar.pdf) | Working paper | 2025 | • | Bias grows with hedging frequency; for R07 |
| 14 | [Masteika et al.](https://x-trader.net/foro/download/file.php?id=37254) | Conference paper | 2012 | • | Negative prices under difference adjustment |
| 15 | [Battalio and Schultz](https://ideas.repec.org/a/bla/jfinan/v61y2006i5p2071-2102.html) | Journal abstract | 2006 | • | Intraday data removes apparent mispricing; full text ✗ |

## Vendors (self-reported)
| # | Source | Status | Verdict |
|---|---|---|---|
| 1 | [ORATS](https://orats.com/near-eod-data) | ✓ | Buy first for options; note the snapshot change |
| 2 | [Norgate futures](https://norgatedata.com/futurespackage.php) | ✓ | Buy first for futures |
| 3 | [Databento CME](https://databento.com/datasets/GLBX.MDP3), [docs](https://databento.com/docs/venues-and-datasets/glbx-mdp3), [price change](https://databento.com/blog/updates-to-subscription-pricing) | ✓ | Pay per GB for options on futures; skip the subscription |
| 4 | [HistoricalOptionData.com](https://historicaloptiondata.com/) | ✓ | Alternative if 2002 to 2006 matters |
| 5 | [ThetaData](https://www.thetadata.net/pricing) | ✓ | Intraday, one month at a time |
| 6 | [DoltHub options](https://www.dolthub.com/repositories/post-no-preference/options) | ✓ narrowed | Free, for building code only |
| 7 | [Databento OPRA](https://databento.com/datasets/OPRA.PILLAR) | ✓ | Targeted minute quotes from 2013 |
| 8 | [Cboe DataShop](https://datashop.cboe.com/option-eod-summary), [FirstRate options](https://firstratedata.com/b/49/historical-options-data) and [futures](https://firstratedata.com/b/29/futures-most-active), [DiscountOptionData](https://discountoptiondata.com/) | • | Ask for prices before ruling out |
| 9 | [OptionsDX](https://www.optionsdx.com/product/spx-option-chain/), [Alpha Vantage](https://www.alphavantage.co/documentation/), [EODHD](https://eodhd.com/lp/us-stock-options-api), [Massive](https://massive.com/options), [iVolatility](https://www.ivolatility.com/data-cloud-api/) | • | Narrower, shorter or unclear on quotes |
| 10 | [OptionMetrics](https://optionmetrics.com/united-states/) | • | Institutions; no public price |

## Secondary
| # | Source | Date | Status | Verdict |
|---|---|---|---|---|
| 1 | [Rice Business on later-information filters](https://www.business.rice.edu/wisdom/when-research-promises-impossible-investors-pay-price) | 2025 | • | Plain account by an author's school |
| 2 | [CXO Advisory summary](https://www.cxoadvisory.com/equity-options/look-ahead-bias-in-option-trading-backtests/) | 2023-10 | ~ | Return figures sit behind a paywall; seen only in search text |
| 3 | [Quantpedia on continuous futures](https://quantpedia.com/continuous-futures-contracts-methodology-for-backtesting/) | unknown | • | Methods overview, opinion |

## Screened and excluded
- apis.io price lists: third-party, replaced by vendor pages.
- FlashAlpha on point-in-time data: a vendor's marketing article; useful questions, no measurements.
