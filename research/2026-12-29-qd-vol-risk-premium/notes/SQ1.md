# SQ1: size, history, beta share and decay of the S&P 500 variance premium (as of 2026-12-29)

## Answer
Historically the premium was large: VIX exceeded subsequent realised volatility by about 4.2 volatility points over 1990-2018, and S&P variance swaps returned strongly negative amounts to buyers (SQ1-1, SQ1-4). The best recent test (Dew-Becker and Giglio, data to Dec 2022) finds the CAPM alpha shrank to about zero after roughly 2010, leaving a premium no larger than equity beta implies (SQ1-7, SQ1-8, SQ1-9). "Stable and will persist" is not supported for the alpha; a positive implied-minus-realised gap is a different quantity and is not shown to have vanished. I found no test on 2023-2026 data.

## Findings
- [E] 1996-2003 SPX variance swaps: mean RV minus swap rate -228 variance points, log ratio -0.594, t about -7 and -9 (SQ1-1). Raw information ratio of a short position above 3, lower after autocorrelation adjustment (SQ1-2).
- [E] 1990-2005: VIX^2 36.30 against intraday realised 14.90, gap 21.40 in monthly percent squared (SQ1-3).
- [E] 1990-2018: 19.3 - 15.1 = 4.2 vol points, ex-post (SQ1-4). 1990-2017: 5.36 vol points against a model forecast (SQ1-5). The two differ in both sample and method, so the gap between them is not attributable to method alone.
- [E] About 2006-2020: VIX mean 22.2, median 17.6, mean realised volatility 17.3 (SQ1-16). Mean minus realised is 4.9 (my subtraction); median VIX sits about at mean realised. This is not a median of the premium.
- [E] Beta: PUT index beta 0.56, monthly alpha 0.20%, 1986-2018 (SQ1-6). Dew-Becker and Giglio: by end-2022 the variance premium is what beta implies (SQ1-9). Heston, Jacobs and Kim cannot separate variance from equity risk prices (SQ1-13).
- [E] Decay: break around 2010 (SQ1-7); information ratio -0.6 before May 2012, 0.09 after, difference significant (SQ1-8).
- [E] Crash-month sensitivity: hedged VIX^2 return -22.9% (Sharpe -0.86) pre-Covid, -11.9% (-0.23, not significant) including it (SQ1-14, SQ1-15).
- [E] Reasons: lower dealer gamma and hedging frictions, tested only by correlation and a stylised model (SQ1-10). Jump and higher-moment risk did not decline (SQ1-12).
- [O] Reason: more option supply from hedge funds and structured products, not tested by the authors (SQ1-11).

## Table
| measure and unit | horizon | period | magnitude | adjusted for beta? | source | evidence ids |
|---|---|---|---|---|---|---|
| RV - swap rate, x100 annualised variance | 30d | 1996-01 to 2003-02 | -2.279 | no | Carr-Wu WP | SQ1-1 |
| ln(RV/swap rate) | 30d | 1996-01 to 2003-02 | -0.594 | no | Carr-Wu WP | SQ1-1 |
| Short variance swap information ratio, annualised | 30d | 1996-2003 | above 3 raw; adjusted: not found (figure only) | not found | Carr-Wu WP | SQ1-2 |
| VIX^2 - realised variance, monthly %^2 | 30d | 1990-01 to 2005-01 | 21.40 | no | BTZ | SQ1-3 |
| VIX - realised vol, vol points | 30d | 1990-2018 | 4.2 | no | Bondarenko | SQ1-4 |
| VIX - forecast vol, vol points | 30d | 1990-2017 | 5.36 | no | Bekaert et al. | SQ1-5 |
| PUT beta; monthly alpha | monthly puts | 1986-06 to 2018-12 | 0.56; 0.20% | yes | Bondarenko | SQ1-6 |
| Traded-option information ratio | about 1 month | before/after 2012-05, end 2022-12 | -0.6 / 0.09 | yes (CAPM) | Dew-Becker, Giglio | SQ1-8 |
| Hedged VIX^2 period return (Sharpe) | 30d (assumed) | about 2006-2020 / pre-Covid | -11.9% (-0.23) / -22.9% (-0.86) | no | Heston, Todorov | SQ1-14, SQ1-15 |
| ATM implied - realised, vol points | 30d+ | - | not found | - | - | - |
| Share due to downside or jump risk | 30d | - | not found | - | - | - |

## Conflicts
- Carr-Wu (1996-2003) say CAPM and Fama-French factors do not explain the premium (seen only in a search summary, not quoted here). Dew-Becker and Giglio say alpha has since gone and beta explains what remains. Both can hold: different samples.
- Bondarenko's PUT alpha of 0.20% a month (1986-2018, full sample) sits against zero alpha after 2010 (Dew-Becker and Giglio). Full-sample averaging can hide a late-sample decline. PUT is also an unhedged collateralised strategy, not delta-hedged.
- The Covid month drives Heston-Todorov's full-sample estimate; Dew-Becker and Giglio say most of the convergence happened before March 2020.
- Dew-Becker and Giglio's zero alpha is not a zero premium (SQ1-9).

## Caveats on evidence
- Carr-Wu is the 2004 working paper, not the published RFS 2009 version (not retrieved); numbers may differ.
- Dew-Becker and Giglio is an unrefereed working paper; synthetic and traded samples end Dec 2022.
- Heston-Todorov are conference slides. The 2006-01 to 2020-06 range is from their CME futures table; I did not confirm that it applies to the VIX-return and VIX summary tables. The return period (presumably monthly) is not stated in the quoted row.
- BTZ and HJK publication months not verified (year only).

## Not found
- Any test of the decline using 2023-2026 data, or a paper disputing the 2025 Dew-Becker-Giglio result (two searches).
- Published ATM-implied against realised magnitude; median premium; a comparison isolating intraday with/without overnight; arithmetic against log on a common sample.
- Downside/jump share (Bollerslev and Todorov 2011 "Tails, fears and risk premia": download failed).
- Peso-problem explanation tested for the decline.
- A 1990-2025 figure of +4.02 points appeared in a search summary from an obscure source; not used.
- For SQ3: Heston-Todorov slides give variance premia for currencies, Treasuries, oil, gas, gold and grains (same cached page).

## Blocked
- https://engineering.nyu.edu/sites/default/files/2019-01/CarrReviewofFinStudiesMarch2009-a.pdf (404)
- https://www.nber.org/system/files/working_papers/w31878/w31878.pdf (403)
- https://public.econ.duke.edu/~boller/Published_Papers/jf_11.pdf (connection reset)
- No instructions aimed at the agent were seen in any content.

## Search log
| query | purpose | new useful sources |
|---|---|---|
| variance risk premium decline since 2010 S&P 500 paper | search | 2 |
| Dew-Becker Giglio decline of option alphas Chicago Fed 2025-17 | search | 1 |
| variance risk premium has not disappeared, persistent 2023 2024 | disconfirm | 1 |
| Bondarenko variance premium S&P alpha CAPM beta downside put writing | search | 2 |
| Carr Wu "Variance Risk Premiums" pdf | search | 1 |
| VRP 2024 2025 implied minus realized still positive after 2020 | disconfirm | 1 |
| Heston Jacobs Kim; Heston Todorov | search | 2 |
| VRP not declined, dispute Dew-Becker Giglio 2025 | disconfirm | 0 |
| VRP 2023-2025 VIX exceeded realized, option income ETF supply | disconfirm | 0 |

Budget used: 20 of 20 calls (quote check afterwards: 16/16 ok).
