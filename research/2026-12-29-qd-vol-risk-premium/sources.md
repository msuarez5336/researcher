# Sources: volatility risk premium and option selling (R08)

*As of 2026-12-29. Ranked by usefulness to the question. ✓ = at least one claim checked against the original by a claim-verifier · ~ = quoted from the cached page, not
independently checked · ✗ = unreachable. "Unknown" dates were not stated on the cached copy.*

## Data
| # | Source | Type | Date | Status | Verdict |
|---|---|---|---|---|---|
| 1 | [Cboe daily index files](https://cdn.cboe.com/api/global/us_indices/daily_prices/PUT_History.csv) (VIX family, PUT, BXM, WPUT, CNDR, BFLY, PPUT and others) | Exchange data | to 2026-12-28 | ✓ | Best free record; theoretical, before costs |
| 2 | [Yahoo Finance prices](https://finance.yahoo.com/quote/WTPI/history/) (S&P 500 total return, T-bill yield, funds, ETFs, stocks) | Data aggregator | to 2026-12-28 | ✓ | Good enough for monthly fund results; adjusted closes |

## Primary sources
| # | Source | Type | Date | Status | Evidence | Verdict |
|---|---|---|---|---|---|---|
| 1 | [Dew-Becker and Giglio, Chicago Fed WP 2025-17](https://www.chicagofed.org/-/media/publications/working-papers/2025/wp2025-17.pdf?sc_lang=en) | Working paper | 2025-09 | ✓ | SQ1-7 to 12 | Key paper on the decline; ends Dec 2022, not refereed |
| 2 | [Li and Miller](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2025-Greece/papers/LiandMillerTheta2025.pdf) | Conference paper | 2025 | ✓ | SQ2-4, 5; LEAD-30 to 37 | Best after-cost comparison of expiries and wings found; no replication |
| 3 | [Santa-Clara and Saretto](https://www.anderson.ucla.edu/documents/areas/fac/finance/santa_clara_option.pdf) | Working paper | unknown | ✓ | SQ2-1 to 3, SQ6-2 to 4 | Margin result still matters; cost levels are old |
| 4 | [Almeida et al., same-day options](https://fmai.memberclicks.net/assets/docs/Derivatives2025/Almeida.pdf) | Working paper | 2025 | ✓ | SQ3-14 to 16, SQ5-3, 4 | Best same-day seller test with costs |
| 5 | [Dim, Eraker and Vilkov](https://westernfinance-portal.org/viewpaper?n=950096) | Working paper | 2024-05 | ✓ | SQ5-1, 2 | Shows why "five times larger" misleads |
| 6 | [Bondarenko, put-writing study](https://cdn.cboe.com/resources/education/research_publications/PutWriteCBOE19_v14_by_Prof_Oleg_Bondarenko_as_of_June_14.pdf) | Exchange-published study | 2019-06 | ~ | SQ1-4, 6; SQ5-5 | Useful history; published by the index owner |
| 7 | [Driessen et al.](https://www.netspar.nl/wp-content/uploads/061_Driessen.pdf) | Working paper | unknown | ✓ | SQ3-1, 2 | Single stocks: weak on average |
| 8 | [Prokopczuk et al.](https://centaur.reading.ac.uk/70494/1/Variance%20risk%20in%20Commodity%20Markets%20MArch%202017.pdf) | Accepted paper | 2017-03 | ✓ | SQ3-5 to 10 | Broad commodity evidence; synthetic, mostly to 2011 |
| 9 | [Choi, Mueller and Vedolin](https://econpapers.repec.org/RePEc:oup:revfin:v:21:y:2017:i:3:p:987-1022.) | Abstract, peer-reviewed | 2017 | ✓ | SQ3-11, 12 | Strong claim, abstract only |
| 10 | [Muravyev and Ni](https://econpapers.repec.org/RePEc:eee:jfinec:v:136:y:2020:i:1:p:219-238) | Abstract, peer-reviewed | 2020 | ✓ | SQ3-17 | Overnight effect; data end 2013 |
| 11 | [Harvey et al.](https://people.duke.edu/~charvey/Research/Published_Papers/P140_The_best_of.pdf) | Paper, Man Group co-authors | 2019-07 | ✓ | SQ4-5 | Cost of standing put hedges; self-interested |
| 12 | [Israelov, Pathetic Protection](https://www.aqr.com/Insights/Research/White-Papers/Pathetic-Protection-The-Elusive-Benefits-of-Protective-Puts?aqrPDF=1) and [AQR tail-risk paper](https://www.Aqr.Com/-/media/AQR/Documents/Journal-Articles/Journal-of-Systematic-Investing-Vol-1-Issue-1--Tail-Risk-Hedging-AQR.pdf?sc_lang=en) | Asset manager papers | 2018, 2021 | ✓ | SQ4-1 to 4 | Careful, but AQR sells trend following |
| 13 | [AQR, Rebuffed](https://www.aqr.com/Insights/Perspectives/Rebuffed-A-Closer-Look-at-Options-Based-Strategies?aqrPDF=1) | Asset manager study | 2025-03 | ✓ | SQ2-13, 14 | Agrees with this run's own fund figures; self-interested |
| 14 | [Israelov and Nielsen, Covered Calls Uncovered](https://abramofranchetti.github.io/FireSWR/covered_call/Covered%20Calls%20Uncovered.pdf) | Journal article, third-party copy | 2015 | ~ | SQ2-11, 12 | Good decomposition; ends 2014, no costs |
| 15 | [arXiv 2509.08096](https://arxiv.org/pdf/2509.08096) | Preprint | 2025-09 | ~ | SQ5-9, 10 | Quoted spreads by expiry |
| 16 | [Broadie, Chernov and Johannes](https://econpapers.repec.org/RePEc:oup:rfinst:v:22:y:2009:i:11:p:4493-4529) | Abstract, peer-reviewed | 2009 | ~ | SQ6-1 | Caution on small samples |
| 17 | [Carr and Wu, 2004 version](https://econwpa.ub.uni-muenchen.de/econ-wp/fin/papers/0409/0409015.pdf) | Working paper | 2004-09 | ~ | SQ1-1, 2 | Classic; the 2009 version was not reachable |
| 18 | [Bollerslev, Tauchen and Zhou](https://www.federalreserve.gov/pubs/feds/2007/200711/200711pap.pdf) | Working paper | 2007 | ~ | SQ1-3 | Classic; different unit |
| 19 | [Heston and Todorov slides](https://benny.aeaweb.org/conference/2024/program/powerpoint/r5t36dhA) | Conference slides | 2024-01 | ~ | SQ1-14 to 16 | Shows how much one crash month matters |
| 20 | [Della Corte et al.](https://spiral.imperial.ac.uk/server/api/core/bitstreams/c988ac14-6658-4c33-aa07-b4a8d70e94a1/content) | Accepted paper | unknown | ~ | SQ3-13 | Currency gap only, not seller returns |
| 21 | Cboe methodology: [PUT](https://cdn.cboe.com/resources/indices/governance/Cboe_SP_500_PutWrite_Indices_Methodology.pdf), [CNDR](https://cdn.cboe.com/resources/indices/governance/CNDR_Methodology.pdf), [PPUT](https://cdn.cboe.com/api/global/us_indices/governance/PPUT_Methodology.pdf), [VIX1D](https://cdn.cboe.com/api/global/us_indices/governance/Volatility_Index_Methodology_Cboe_1-Day_Volatility_Index.pdf) | Index rules | unknown | ✓ | SQ2-6 to 10 | Needed to read the index records correctly |
| 22 | [CFTC on LJM](https://www.cftc.gov/PressRoom/PressReleases/8392-21), [CFTC complaint on Catalyst](https://cftc.gov/media/3356/enfedwardswalczak012720/download) | Regulator | 2021, 2020 | ✓, ~ | SQ4-9, SQ6-11 | Allegations; loss sizes |
| 23 | [Brady report](https://pages.nes.ru/aobizhaeva/BradyReport_1988_on_market_crash.pdf), [GAO 1988](https://www.gao.gov/assets/ggd-88-38.pdf), [Federal Reserve 2007](https://www.federalreserve.gov/pubs/feds/2007/200713/200713pap.pdf) | Official | 1988, 2007 | ~ | SQ4-12 to 15 | Margin and market conditions in 1987 |
| 24 | [BIS, Feb 2018](https://www.bis.org/publ/qtrpdf/r_qt1803t.htm), [BIS Bulletin 90](https://www.bis.org/publ/bisbull90.pdf) | Official | 2018, 2024 | ~ | SQ4-10, 11 | Context for two volatility spikes |

## Secondary and self-interested sources
| # | Source | Author or organisation | Date | Status | Verdict |
|---|---|---|---|---|---|
| 1 | [Institutional Investor on CalPERS and Universa](https://www.institutionalinvestor.com/article/2bsxbe3qsygknlfwk81z4/culture/calpers-cio-called-out-by-ex-head-of-tail-risk-program) | Trade press | 2020-05 | ~ | Universa's figures are self-reported |
| 2 | [MSCI on tail hedges](https://www.msci.com/research-and-insights/blog-post/did-hedging-tail-risk-pay-off) | Vendor | unknown | ~ | Simulated; costs not stated |
| 3 | [FAJ 2016 summary](https://rpc.cfainstitute.org/research/financial-analysts-journal/2016/the-disaster-risk-equation) | CFA Institute | 2016 | ~ | Pro-hedging figure; strike not established |
| 4 | [OCCRP on Allianz](https://www.occrp.org/en/news/german-allianz-pays-6b-to-settle-fraud-scandal-in-the-us) | Press | 2022-05 | ~ | Quotes the indictment |
| 5 | [OptionMetrics, single-name same-day options](https://optionmetrics.com/?p=3155) | Data vendor | 2026-02 | ~ | Forecast gap, not a return; not used in the report |
| 6 | [Aalto master's thesis](https://aaltodoc.aalto.fi/server/api/core/bitstreams/c58d299a-4e6a-4d63-8fe5-f33195678a78/content) | Student thesis | 2025 | ~ | Weak; only sector ETF evidence found |
| 7 | [Hull Tactical on Vilkov](https://hulltactical.com/2026/07/08/0dte-options-tiny-edge-huge-distribution/) | Fund manager blog | 2026-07 | ~ | Second-hand; not used in the report |

## Screened and excluded
- Vilkov, "0DTE Trading Rules": SSRN and OSF refused ✗. Only second-hand summaries were read.
- WisdomTree and Global X fund pages: refused ✗. Fund fees from aggregators were left out of the report.
- Two items from the first wave (Allianz via justice.gov, Broadie et al. via a search summary) failed the quote check and were replaced.
- OptionSellers.com (Nov 2018): only a paywalled newsletter headline was found, so the loss is not reported.
