# Sources: volatility relative value

*As of 2026-12-30. Ranked by usefulness to the question.*
Status: ✓ claim checked by a claim-verifier · ~ quote matched to the cached page, not independently checked · ✗ not read in the original.

## Primary sources
| # | Source | Type | Date | Status | Evidence | Verdict |
|---|---|---|---|---|---|---|
| 1 | Own calculations in `calc/` ([Cboe index files](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv), [Cboe VX futures](https://www.cboe.com/us/futures/market_statistics/historical_data/), Yahoo prices) | Data | to 2026-12-28 | ✓ key numbers | LEAD-1 to LEAD-55 | The only results tested against the mix; option rows ignore spreads |
| 2 | [Simon and Campasano, The VIX Futures Basis](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2013-Reading/papers/EFMA2013_0164_fullpaper.pdf) | Paper, conference version | 2013 | ✓ | SQ1-1 to SQ1-3 | Replicated here; stopped working in 2018 |
| 3 | [Correlation risk premium, petersifter](https://raw.githubusercontent.com/petersifter/correlation-risk-premium/main/README.md) | Open code on licensed data | data to 2024 | ✓ | SQ3-3 to SQ3-9 | Best cost-aware dispersion test found; one author, not peer-reviewed |
| 4 | [Driessen, Maenhout and Vilkov, The Price of Correlation Risk](https://econpapers.repec.org/RePEc:bla:jfinan:v:64:y:2009:i:3:p:1377-1406) | Journal abstract | 2009 | ✓ | SQ3-2 | Premium not exploitable with real frictions |
| 5 | [Kozhan, Neuberger and Schneider, The Skew Risk Premium](https://openaccess.city.ac.uk/id/eprint/15209/1/RFS%20Skew%20Risk%20Premium%20with%20Kozhan%20and%20Schneider.pdf) | Journal paper | 2013 | ✓ | SQ2-1 to SQ2-4 | Skew is mostly the variance premium |
| 6 | [Heston et al., Option Momentum](https://www.acem.sjtu.edu.cn/sffs/2021w/pdfs/3.pdf) | Working paper | 2021-09 | ✓ | SQ4-8 to SQ4-10 | Fails at the full spread |
| 7 | [Van Tassel, NY Fed Staff Report 953](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr953.pdf), [2019 draft](https://aeaweb.org/conference/2020/preliminary/paper/BNtnQeRe) | Working paper | 2020-12 | ✓ | LEAD-56, SQ5-2 to SQ5-6 | Good result to 2018, untested since |
| 8 | [Garcia-Ares and Muravyev](https://fmai.memberclicks.net/assets/docs/Derivatives2025/GarciaAres.pdf) | Conference paper | 2025 | ✓ | SQ4-1, SQ4-2 | Anomalies nearly vanish in S&P 500 names |
| 9 | [Bryzgalova, Pavlova and Sikorskaya](https://lbsresearch.london.edu/id/eprint/2827/1/The%20Journal%20of%20Finance%20-%202023%20-%20BRYZGALOVA%20-%20Retail%20Trading%20in%20Options%20and%20the%20Rise%20of%20the%20Big%20Three%20Wholesalers.pdf) | Journal paper | 2023 | ✓ | SQ4-11 | Retail spreads, 2019-2021 |
| 10 | [Schneider and Stubinger](https://www.mdpi.com/2227-7390/8/9/1627) | Journal paper | 2020-09 | ✓ | SQ3-10, SQ3-11 | Positive only on very low assumed costs |
| 11 | [Cboe margin schedule](https://cdn.cboe.com/resources/margin_updates/2026/CFEMargins20260415.pdf) | Exchange | 2026-04 | ✓ | SQ1-18, SQ1-19 | Exchange minimum; brokers may ask more |
| 12 | [ProShares SVXY](https://www.proshares.com/our-etfs/strategic/svxy), [2025 annual report](https://www.proshares.com/globalassets/proshares/documents/10k/pstii_10k_123125.pdf) | Issuer | 2025-12, 2026-12 | ✓ | SQ1-12, SQ5-14, SQ5-15, LEAD-57 | Leverage and full cost |
| 13 | [BIS on 5 February 2018](https://www.bis.org/publ/qtrpdf/r_qt1803t.htm) | Central bank body | 2018-03 | ~ | SQ1-8, SQ1-9 | Rebalancing mechanism |
| 14 | [Augustin, Cheng and Van den Bergen, summary](https://rpc.cfainstitute.org/research/financial-analysts-journal/2021/volmageddon-failure-short-volatility-products) | Journal summary | 2021 | ✓ | SQ1-10 | Size of the loss in XIV and SVXY |
| 15 | [Cheng, The VIX Premium](https://econpapers.repec.org/RePEc:oup:rfinst:v:32:y:2019:i:1:p:180-227.) | Journal abstract | 2019 | ~ | SQ1-4 | Premium does not rise with risk |
| 16 | [Eraker and Wu](https://econpapers.repec.org/RePEc:eee:jfinec:v:125:y:2017:i:1:p:72-98) | Journal abstract | 2017 | ~ | SQ1-16 | Cost of holding long VIX futures |
| 17 | [Aragon, Mehra and Wahal](https://ideas.repec.org/p/nbr/nberwo/24575.html) | Working paper abstract | 2018 | ~ | SQ5-1 | Opposes predictability; full text blocked |
| 18 | [Dew-Becker et al., The Price of Variance Risk](https://conference.nber.org/conf_papers/f82447/f82447.pdf) | Draft | unknown | ~ | SQ2-13 to SQ2-15 | Little premium beyond the front of the curve |
| 19 | [Santa-Clara and Saretto](https://escholarship.org/content/qt0499w44p/qt0499w44p_noSplash_a53c67820225e4ebff79454eb60c5447.pdf) | Working paper | unknown | ~ | SQ6-1 to SQ6-3 | Calendars before costs only |
| 20 | [Cboe RXM methodology](https://cdn.cboe.com/api/global/us_indices/governance/RXM_Methodology.pdf) | Index rules | unknown | ~ | SQ2-8 | What the skew index trades |

## Repositories
Stars and last commits were not checked, because github.com pages were blocked.

| # | Repo | Status | What it contains | Verdict |
|---|---|---|---|---|
| 1 | petersifter/correlation-risk-premium | ✓ | Dispersion test, needs WRDS data | See source 3 |
| 2 | [ridders77/earnings-move-checker](https://raw.githubusercontent.com/ridders77/earnings-move-checker/main/README.md) | ✓ | 2,290 earnings announcements, 36 large caps | Useful check on earnings trades; self-published |

## Secondary and practitioner sources
| # | Source | Author/org | Date | Status | Verdict |
|---|---|---|---|---|---|
| 1 | [Equity term structure and option returns](https://alphaarchitect.com/2014/01/equity-term-structure-and-option-returns/) | Alpha Architect | 2014-01 | ✓ | Summary of Vasquez; the original was not read |
| 2 | [One premium in four disguises, abstract](https://mail.scholarbro.com/p/338120-one-premium-in-four-disguises-volatility-arbitrage-implied-correlati) | Aggregator copy of a preprint | 2026 | ✓ | Decline in the correlation premium not significant |
| 3 | [Dispersion trade capacity](https://www.bayes-group.com/insights/dispersion-trade-capacity-2026) | Bayes Group | 2026-12 | ~ | Crowding view; self-reported |
| 4 | [CBS thesis on VIX futures](https://research-api.cbs.dk/ws/portalfiles/portal/59794995/612561_Actively_Managed_Volatility_Strategies.pdf) | Master's thesis | 2019-05 | ~ | Positive to 2018; volatility scaled after the fact |
| 5 | [When research promises the impossible](https://www.business.rice.edu/wisdom/when-research-promises-impossible-investors-pay-price) | Rice Business | 2025 | ~ | Look-ahead bias in option studies |
| 6 | [The power of the risk reversal](https://www.cboe.com/insights/posts/the-power-of-the-risk-reversal/) | Cboe guest article | 2026-01 | ~ | Seller's view; no alpha test |

## Screened and excluded
- Bawa 2026 and Zhan et al. 2022: read only in search summaries, so shown in the report as ✗.
- CXO Advisory on look-ahead bias (SQ4-4): paywalled, quote not found; not used.
