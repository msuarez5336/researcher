# SQ3: dispersion, implied correlation, correlation risk premium (as of 2026-12-29)

## Answer
The gross implied-minus-realised correlation gap existed historically but has thinned, and the one test found that charges quoted spreads (50 names, 1996-2024, a hobby-grade open-code repo) shows about zero net over the whole period and negative net in 2015-19 and 2020-24. A full version needs dozens of option legs and no source gave a minimum capital; no listed dispersion future or ETF was confirmed to exist. "Only for institutions" is not refuted: a few-stock version has one positive backtest, but with very low assumed costs.

## Findings
- [E] Historical gross gap: implied 39.5% vs realised 32.5% (S&P 500, 1996-2012). SQ3-1
- [E] JF 2009: not exploitable with realistic frictions. SQ3-2
- [E] Gap 0.169 (1990s) to 0.027 (since 2020). SQ3-3. Decade table in the same README: 2000s 0.057, 2010s 0.069.
- [E] 1996-2024 net: gross 1.385, cost 1.354, net 0.030 vol points, Sharpe 0.04. SQ3-4. Sub-periods net (README table): 1996-99 2.80, 2000-04 0.58, 2005-09 -1.02, 2010-14 0.05, 2015-19 -0.76, 2020-24 -0.94 (SQ3-5, SQ3-6). Cost is charged once (entry only). README also says the short index leg supplied 1.374 of the 1.385 gross and the single-name leg 0.010, i.e. the gross gain is the index volatility premium plus a hedge.
- [E] Drawdown and tail: max drawdown 169.3 vol points; correlation surprises, not market moves, drive P&L. SQ3-7, SQ3-9
- [E] Omitted costs and 51 legs a month (straddles; by my arithmetic about 102 option contracts at one per leg side). SQ3-8
- [E] Few-stock backtest, positive after assumed low costs, 2000-2017. SQ3-10, SQ3-11. The same paper reports a maximum drawdown of 70.53% for its delta-hedged PSD strategy and annual standard deviation of about 20% (cached page; not a separate evidence item).
- [E] Deng's post-2000 decline, the earlier run's second-hand claim: traced to Deng (2008), but only via a student-club summary. Not refuted; original not read. SQ3-12
- [E] Crowding and losses: March 2026 -4.9% (JPMorgan index) SQ3-14; COR1M 41.68 then 9.20 SQ3-13; strong November 2026 SQ3-15.
- [O] Bayes Group (cached) calls it the most crowded sell-side and buy-side vol strategy and says the multi-decade premium is real but thinner. It cites Hedgeweek (Sept 2025) on crowding, not read here.
- [E] DSPX construction (30-day, SPX plus constituent options) SQ3-16; COR indexes: ATM, top 50 SPX stocks SQ3-17. Level: a COR reading is the average expected correlation among those 50 stocks (Cboe page); DSPX is expected 30-day dispersion of constituents against the index. Number of constituents DSPX actually uses and its moneyness: not found (methodology PDF refused).
- [E] Dispersion futures: planned for Q2 2025 (SQ3-18); Cboe Labs said at launch it planned a CFE DSPX futures product, subject to regulatory review.

## Table
| strategy | evidence (period, universe) | return before and after costs | in- or out-of-sample | replicated by | worst drawdown | access and minimum capital | confidence | evidence ids |
|---|---|---|---|---|---|---|---|---|
| Full dispersion, 50 names, vega-neutral monthly straddles | 1996-2024, top 50 S&P 500 | 1.385 gross, 0.030 net vol pts per window; Sharpe 0.04; alpha, beta, annual vol not found | rules fixed in advance, historical backtest | not found | -169.3 vol pts | 51 straddle legs; minimum capital not found | medium-low (single unreviewed repo) | SQ3-3 to SQ3-9 |
| Same, academic version | S&P 100, JF 2009 | high alpha gross; not exploitable with frictions; figures not found (full text not read) | in-sample | consistent with SQ3-4 | not found | not found | medium-high for direction | SQ3-2 |
| Few-stock dispersion (PCA-selected) | 2000-2017, S&P 500 | before: not found here; after: 14.52% and 26.51% a year, Sharpe 0.40 / 0.34, assumed 10 bp per straddle | in-sample backtest | not found | 70.53% (delta-hedged PSD) | retail-feasible leg count; minimum capital not found | low | SQ3-10, SQ3-11 |
| Deng dispersion | 1996-2000 vs after 2000 | 24% a month then -0.03% a month; costs not found | historical | SQ3-4 agrees on direction | not found | not found | low (second-hand) | SQ3-12 |
| Sector ETF options vs SPX | not found (Bernard, Bondarenko, Vanduffel 2019 draft uses nine sectors to measure dependence only) | not found | not found | not found | not found | not found | none | none |
| Listed dispersion/correlation product (DSPX futures, ETF) | none confirmed | not found | not found | not found | not found | not confirmed listed | low | SQ3-18 |
| Bank QIS dispersion index (JPMorgan) | March 2026 | -4.9% for the month; costs not found | live/back-tested index | n/a | worst month since 2011 (back-tested) | institutional wrappers | medium | SQ3-14 |

Downloadable daily or monthly return series: none found for any strategy (the repo's underlying data are WRDS, licensed; I did not check whether it ships result files).

## Conflicts
- Positive after-cost (SQ3-10) vs zero or negative (SQ3-2, SQ3-4): the positive one assumes 10 bp per straddle, selects a few names and ends 2017; the zero one charges quoted half-spreads on 50 names.
- Premium gone vs thinner: the repo (SQ3-3) finds the 2020s gap not distinguishable from zero; Bayes Group says the premium is real but thin. Unverified search snippet only: Bawa, SSRN 7361499 (2026, host blocked), reportedly finds 10.70 correlation points in 2010-2014 and -1.86 in 2022-2026. Not recorded as evidence.
- 2024-2026 industry results (strong 2026, SQ3-15; March 2026 loss, SQ3-14) are from funds and bank indices with institutional costs; they do not show what a retail trader nets.
- The repo's index-leg result (gross gain from the short index straddle) should be read against the brief's finding of no alpha in index option selling since 2010.

## Not found
- Any source for minimum capital; retail bid-ask per leg beyond the repo's aggregate 1.354 vol points; number of stocks needed to track the index; effect of hedging frequency; contract sizes.
- Alpha or market beta for any dispersion strategy.
- Gross or net returns for 2025-2026 with a stated method.
- Launch or trading data for DSPX futures or options, or a US dispersion or correlation ETF. Absence from searches is not proof none exists.
- Sector-ETF or few-stock versions tested at quoted spreads.
- Faria, Kosowski and Wang: not searched (budget).
- A BIS or Federal Reserve text on dispersion crowding: the cached BIS Quarterly Review December 2025 returned no line matching "dispersion" or "implied correlation" that concerns the trade, so Bayes Group's attribution to it is unconfirmed.

## Blocked
- cdn.cboe.com methodology PDFs (403); press.spglobal.com and spglobal.com PDFs (403); bloomberg.com (403); repec.cepr.org (403); github.com HTML (403, raw.githubusercontent.com worked); thewealthadvisor.com (404); papers.ssrn.com (known refusal, not tried).
- repositorio.ucp.pt thesis cached but returned no usable text.
- No instructions found in page content.

## For other sub-questions
- SQ2: single-stock options were priced about fairly and index options rich in the repo's decomposition (1996-2024).

## Search log
| query | purpose | new sources used |
|---|---|---|
| dispersion trading returns after transaction costs | search | 2 (MDPI, Marshall) |
| dispersion trade crowding losses 2024 2025 implied correlation warning | disconfirm/search | 1 |
| Cboe S&P 500 Dispersion futures DSPX listed 2025 2026 | search | 1 |
| correlation risk premium declined disappeared ... no longer profitable | disconfirm | 3 (repo, Bayes, Bawa) |
| dispersion ETF 2025 2026 launch prospectus | search | 2 (Resonanz, Cboe IR) |
| Driessen Maenhout Vilkov price of correlation risk pdf | search | 2 |
| Deng Volatility Dispersion Trading 2008 | search | 1 (BSIC) |
| BIS OR Federal Reserve 2024 dispersion crowding report | disconfirm | 1 |
| Cboe dispersion futures launch 2026 CFE | search | 1 (risk.net) |

Budget used: 20 of 20 tool calls.
