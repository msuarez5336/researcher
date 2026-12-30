# Sources: backtesting standard

*As of 2026-12-30. Ranked by usefulness to the question.*
Status: ✓ a claim resting on it was checked by a claim-verifier (some were narrowed) · ~ quote matched to the cached page, not independently checked · ✗ not read in the original.

## Primary sources
| # | Source | Type | Date | Status | Evidence | Verdict |
|---|---|---|---|---|---|---|
| 1 | [Own calculations in `calc/` (Cboe index and VIX futures files, Yahoo prices)](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv) | Data and simulation | to 2026-12-28 | ✓ key numbers | LEAD-1 to LEAD-75 | Main source of measured effects; relies on VIX futures and Cboe indexes |
| 2 | [Santa-Clara and Saretto, Good Deals and Margin Calls](https://escholarship.org/content/qt0499w44p/qt0499w44p_noSplash_a53c67820225e4ebff79454eb60c5447.pdf) | Working paper | 2004 | ✓ | SQ1-1, SQ2-5, SQ2-6 | Best evidence on costs and margin calls; old data, in-sample weights |
| 3 | [Bryzgalova, Pavlova and Sikorskaya](https://lbsresearch.london.edu/id/eprint/2827/1/The%20Journal%20of%20Finance%20-%202023%20-%20BRYZGALOVA%20-%20Retail%20Trading%20in%20Options%20and%20the%20Rise%20of%20the%20Big%20Three%20Wholesalers.pdf) | Journal paper | 2023 | ~ | SQ1-8, LEAD-76 | Basis for the 75% fill; single-leg retail orders only |
| 4 | [Muravyev and Pearson](https://c.mql5.com/forextsd/forum/209/Option%20Trading%20Costs%20Are%20Lower%20than%20You%20Think.pdf) | Working paper copy | data to 2006 | ✓ | SQ1-6, LEAD-77 | Easily misread; its 53% is not a fill level |
| 5 | [Bailey and Lopez de Prado, Deflated Sharpe Ratio](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf) | Paper with code | 2014 | ~ | SQ4-4, SQ4-5, LEAD-68 | Formula source; very strict in practice |
| 6 | [Bailey, Borwein, Lopez de Prado and Zhu, minimum backtest length](https://carmamaths.org/jon/backtest.pdf) | Paper | 2014 | ✓ | SQ4-6 | 45 trials in 5 years |
| 7 | [Bailey et al., Probability of Backtest Overfitting](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf) | Paper | 2015 | ~ | SQ4-7, SQ4-8, SQ4-18 | Useful score; blind to regime change |
| 8 | [O'Donovan and Yu](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2024-Lisbon/papers/OptionTC_Names.pdf) | Conference paper | 2024 | ✓ | SQ5-4 to SQ5-9 | Exit spreads and exit filters |
| 9 | [Goyenko and Zhang](https://ruslangoyenko.com/wp-content/uploads/2020/05/Option-Returns-MAY-24-2020.pdf) | Working paper | 2020-05 | ✓ | SQ3-4 to SQ3-6 | Closing quotes distort daily returns |
| 10 | [Shang, Serra and Garcia](https://ideas.repec.org/a/bla/jageco/v74y2023i1p24-47.html) | Journal abstract | 2023-01 | ✓ | SQ2-7 | Roll yield that nobody can earn |
| 11 | [Wiecki et al., 888 algorithms](https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf) | Working paper copy | 2016 | ✓ | SQ4-14, SQ4-15 | Backtest scores predict little |
| 12 | [Broadie, Chernov and Johannes](https://ideas.repec.org/a/oup/rfinst/v22y2009i11p4493-4529.html) | Journal abstract | 2009 | ~ | SQ4-11, SQ4-12 | Put-selling returns are weak evidence |
| 13 | [Preprint citing Duarte et al. on look-ahead bias](https://arxiv.org/pdf/2604.07880) | Preprint | 2026-04 | ✓ | SQ5-3 | Second-hand source for 0.5 to above 5 |
| 14 | [Cboe PutWrite methodology](https://cdn.cboe.com/resources/indices/governance/Cboe_SP_500_PutWrite_Indices_Methodology.pdf) | Index rules | unknown | ~ | SQ1-14, SQ2-9, SQ2-10 | Settlement and collateral rules |
| 15 | [QuantConnect LEAN assignment model](https://www.quantconnect.com/docs/v2/writing-algorithms/reality-modeling/options-models/assignment) | Documentation | unknown | ~ | SQ2-15, SQ2-16 | Its default misses most dividend assignments |
| 16 | [Leakage simulation](https://arxiv.org/pdf/2609.29530) | Preprint | 2026-09 | ~ | SQ6-7 to SQ6-9 | Never shuffle dates |

## Repositories
Stars and last commits were not checked, because github.com pages were blocked.

| # | Repo | Status | What it contains | Verdict |
|---|---|---|---|---|
| 1 | [mal0ware/procrustes](https://raw.githubusercontent.com/mal0ware/procrustes/main/README.md) | ~ | Simulated power of the deflated Sharpe ratio | Self-reported; own simulation agrees in direction |
| 2 | [mlubbad/holdout](https://raw.githubusercontent.com/mlubbad/holdout/main/README.md) | ~ | Validation toolkit | Self-reported |

## Secondary and practitioner sources
| # | Source | Author/org | Date | Status | Verdict |
|---|---|---|---|---|---|
| 1 | [What fills do to an options backtest](https://flashalpha.com/articles/what-fills-do-to-an-options-backtest-mid-halfway-bid-ask-study) | FlashAlpha | 2026-11 | ✓ | Best recent fill comparison; vendor, not replicated |
| 2 | [Backtester fill rules](https://orats.com/docs/intraday-backtester-api.md) | ORATS | unknown | ✓ | Defaults by number of legs |
| 3 | [Magical backtests](https://alphaarchitect.com/looking-at-alternatives-avoid-complexity-and-magical-backtests/) | Alpha Architect | 2018-08 | ✓ | Summary of Suhonen et al.; original not read |
| 4 | [When research promises the impossible](https://www.business.rice.edu/wisdom/when-research-promises-impossible-investors-pay-price) | Rice Business | unknown | ~ | Plain account of the look-ahead paper |
| 5 | [Failure to exercise](https://news.vanderbilt.edu/retail) | Vanderbilt | 2008 | ~ | $491 million of unexercised calls |

## Screened and excluded
- Duarte, Jones, Khorram, Mo and Wang: ✗, blocked. Its monthly figures appeared only in a search summary (SQ5-2) and are not used.
- Gorton and Rouwenhorst follow-up (SQ3-15): ✗, seen only in a search summary, not used.
- Arian, Norouzi and Seco on cross-validation: read only through a third-party summary, no figures, not used.
