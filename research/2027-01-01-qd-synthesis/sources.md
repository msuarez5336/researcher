# Sources: synthesis of the quant derivatives set

*As of 2027-01-01. Status: ✓ a claim resting on it was checked by a claim-verifier in this run · ~ read, not independently checked · ✗ unreachable.*

## Finished runs (original sources are in each run's own sources.md)
| Run | Used for |
|---|---|
| [R01 landscape](../../research/2026-12-26-qd-landscape/report.md) | Field map |
| [R02 market structure](../../research/2026-12-29-qd-market-structure/report.md) | Access, margin, contract size |
| [R03 data](../../research/2026-12-29-qd-data/report.md) | Data prices and quality |
| [R08 volatility risk premium](../../research/2026-12-29-qd-vol-risk-premium/report.md) | Option-selling results |
| [R09 volatility relative value](../../research/2026-12-29-qd-vol-relative-value/report.md) | VIX trades, dispersion, the Nasdaq pair |
| [R10 systematic futures](../../research/2026-12-29-qd-futures-systematic/report.md) | Trend and carry |
| [R15 backtesting](../../research/2026-12-30-qd-backtesting/report.md) | The six gates |
| [R16 execution costs](../../research/2026-12-30-qd-execution-costs/report.md) | Cost model |

## New sources in this run
| # | Source | Type | Date | Status | Evidence | Verdict |
|---|---|---|---|---|---|---|
| 1 | [Yahoo daily prices](https://query1.finance.yahoo.com/v8/finance/chart/GLDI?range=5d&interval=1d) for trend funds and option-income products | Data | to 2026-12-31 | ✓ | LEAD-1 to LEAD-9 | Live, after fees; surviving products only |
| 2 | [AQR Century of Factor Premia](https://www.aqr.com/Insights/Datasets/Century-of-Factor-Premia-Monthly) | Data | to 2026-02 | ✓ | LEAD-14 to LEAD-19, LEAD-34 | Before costs |
| 3 | [Qiao and Rouwenhorst draft](https://www.aeaweb.org/conference/2027/preliminary/paper/id5kdeZK) | Conference draft | 2026-12 | ✓ | LEAD-20 to LEAD-22, LEAD-32 | Before costs; no split after 2010 |
| 4 | [Cboe volatility indexes](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv) | Data | to 2026-12 | ✓ | LEAD-10 to LEAD-13, LEAD-23 to LEAD-31 | Index levels, not option quotes |
| 5 | [ETRACS note pages](https://etracs.ubs.com/product/detail/index/ussymbol/GLDI) | Issuer | unknown | ✓ | LEAD-33 | Fees of 0.65% to 0.85% plus formula-based costs |
| 6 | [IGLD fund page](https://www.ftportfolios.com/retail/etf/etfsummary.aspx?Ticker=IGLD) | Issuer | 2026-12-31 | ~ | - | Fee 0.85%; sells calls through FLEX options |

## Screened and excluded
- [WisdomTree commodity factors](https://www.interactivebrokers.com/campus/?p=237506): issuer blog, more than 5% a year before costs, no split by period.
- [Janardanan, Qiao and Rouwenhorst, January 2026](https://summerhavenim.com/wp-content/uploads/2026/03/JQR_Chapter_SSRN.pdf): covers a long-only index, not carry.
- blackrock.com (TLTW fund page): ✗, blocked with a 403 error.
