# SQ1: trend following (as of 2026-12-29)

## Answer
Trend following shows a long simulated record (net Sharpe 0.77, 1880-2013, self-reported) but a much weaker live one: SG Trend Index Sharpe 0.31 against 0.46 for the S&P 500 over 2000-2025, with correlation -0.11. Its strength fell after 2009, mainly at short horizons, while 2026 was positive (+12.3% YTD to 18 Dec). "Robust and persistent" holds as a diversifier with long weak spells, not as a reliable stand-alone return source.

## Findings
- [E] 12-month own-return sign predicts across 58 futures and forwards (SQ1-1). Sample about 1985-2009, in-sample, authors tied to AQR.
- [E] Simulation 1880-2013: 14.9% gross, 11.2% net of 2/20 and simulated costs, Sharpe 0.77, equity correlation 0.00 (SQ1-2). Weakest decade 1910s: 5.7% net, Sharpe 0.13 (SQ1-3). Max drawdown -26.3% (SQ1-4). Hypothetical, about 10% vol, not replicated by an independent party in what I read. Roll treatment and unadjusted-price risk: not checked. The 2017 JPM version (to 2016) says roll costs are not in the simulated costs (read in cache, not recorded as evidence; two-column text).
- [E] Critique: little asset-by-asset predictability, in and out of sample; TSM profits match a historical-mean strategy (SQ1-5). Without volatility scaling, TSM is not significantly better than buy-and-hold (SQ1-6). So the result depends heavily on volatility scaling.
- [E] Live CTAs (not only trend), 1994-2012: net excess return about zero, gross 6.1% (SQ1-7). Old for the field; fees have since changed.
- [E] SG Trend, live, net of fees, 2000-2025: 4.2% excess a year, Sharpe 0.31; 80/20 with S&P 500 raised Sharpe from 0.46 to 0.53 (SQ1-8, -9). Correlation -0.11, -0.31 in down months (SQ1-10). No help in 2020 or around 2018 (SQ1-11). Index of the 10 largest managers, so selection and survivorship of large funds apply (my inference).
- [E] Fading: 12-month multi-asset simulation 6.4% a year 1990-2022 but 0.3% in 2009-2019 (SQ1-12); SG Sharpe 0.41 to 0.21 between decades (SQ1-13).
- [E] Lookback: short-term trend has not worked since about 2009 (SQ1-14); Sharpe 0.84 to 0.12 (fastest) and 0.70 to 0.40 (slowest) (SQ1-15). Costs basis of that table not checked. Preprint.
- [E] 2025-2026: about +2.4% in 2025 (SQ1-17, grade C); +12.26% YTD 18 Dec 2026 (SQ1-16); over 4% loss in first week of November 2026 (SQ1-18). The brief's May 2024-May 2025 drawdown was not re-researched.
- [O] Breaking Bad Trends authors attribute weakness to more turning points and propose blending speeds by state (in the cached paper; their dynamic rule is in-sample to their design).

## Conflicts
- Simulation (Sharpe 0.77 net, 1880-2013) vs live (0.31 SG Trend, 2000-2025; CTAs about zero excess 1994-2012). Different periods, universes and fees; simulation is hypothetical.
- MOP vs Huang et al. and Kim et al.: pooled, volatility-scaled tests support TSM; asset-by-asset or unscaled tests mostly do not.
- Speed: Kurth et al. find slow signals held up better after 2009; Wisdom Trading says faster programs held up better in 2025 and slower ones led in 2026. One year of fund data does not test the long-run claim.
- 2025: Wisdom about +2.4% vs Curvo's EUR listing of 2025 among the worst years (search summary showed -9.5%, not verified). Probably currency (inference).
- Crowding: Kurth et al. and a Gresham study (seen only in search summary, seller) reject it as the cause; no confirming source found.

## Not found
- USD annual SG Trend returns for 2008, 2020, 2022, 2024 from a page I could cache. Search summary of Curvo gave EUR 2008 +27.9%, 2022 +35.2% (unverified; the cached page text does not carry the values).
- Decade-by-decade table from the 2017 JPM version (exhibits are images).
- Trend by asset class after costs on recent data, beyond the preprint's sector remark (equity index and FX trend vanished at fast speeds; rates and commodities held up).
- Independent replication of the century simulation.
- Full text of Huang et al. and Kim et al. (abstracts only).

## Blocked
- core.ac.uk: 403. (Shared cache log also shows 403s from nber.org for other workers.)
- No instructions found in pages.

## For other workers
- SQ4: Fidelity and AQR figures are index or institutional scale; none address small-account lot rounding.

## Table
| strategy | evidence (period, universe) | return before / after costs | in/out of sample | replicated by | worst drawdown | access and minimum capital | confidence | ids |
|---|---|---|---|---|---|---|---|---|
| TSMOM 12m, vol-scaled | about 25+ years, 58 futures/forwards | not found / not found | in-sample | Huang et al. and Kim et al. reanalyses dispute | not found | DIY futures; capital not found | medium-low | 1, 5, 6 |
| TSMOM 1/3/12m simulation | 1880-2013, multi-asset | 14.9% gross of fee / 11.2% net of costs and 2/20; corr 0.00 | simulated; pre-1985 out of original sample | not found | -26.3% (1947-48) | not investable | medium-low (seller) | 2, 3, 4 |
| SG Trend Index (live) | 2000-2025, 10 large managers | not stated / 4.2% excess, Sharpe 0.31, corr -0.11 | live | not applicable | -20.4% May 2024-May 2025 (from brief); EUR -30.8% from Sep 2022 | index not investable; funds/ETFs, minimum not found | medium-high | 8-11, 13, 16-19 |
| CTA average (live) | 1994-2012 | 6.1% excess gross of fees / about 0 net | live, bias-adjusted | other studies disagree (search summary only) | not found | not found | medium | 7 |
| 12m multi-asset trend simulation | 1990-2022 | about 6.4% a year; 0.3% in 2009-2019; cost basis not checked | simulated | not found | not found | DIY | medium | 12 |
| Fast vs slow EWM trend | 1995-2025, about 100 futures | Sharpe 0.12 to 0.40 (2009-2025); cost basis not checked | historical simulation | not found (preprint) | not found | DIY | medium-low | 14, 15 |

2008: SG Trend strongly positive (EUR +27.9%, unverified). 2020: no help in the COVID drawdown (SQ1-11). 2022: trend added in the drawdown (Fidelity, qualitative). 2024: near flat (Wisdom, qualitative). 2025: about +2.4% (SQ1-17). 2026: +12.26% to 18 Dec (SQ1-16).

## Search log
| # | query | purpose | new useful sources |
|---|---|---|---|
| 1 | time series momentum evidence weak, volatility scaling critique Huang Kim Tse Wald | disconfirm | 2 |
| 2 | trend following performance decline since 2009 crowding paper | disconfirm | 2 |
| 3 | SG Trend Index performance November 2026 | search | 0 |
| 4 | trend following week in review December 2026 SG Trend year to date | search | 2 |
| 5 | Hurst Ooi Pedersen century of trend following net of fees Sharpe by decade pdf | search | 2 |
| 6 | Bhardwaj Gorton Rouwenhorst CTA returns after fees | disconfirm | 1 |
| 7 | SG Trend Index annualized return since 2000 Sharpe correlation | search | 2 |

Budget: 20 of 20 tool calls or fewer (searches, fetches, greps and the quote check).
