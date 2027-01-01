# Research set: quant trading for derivatives

As of 2026-12-26. This is the index for a series of `/research` runs that build on each other.
Each row below is one run in its own `research/<date>-qd-<slug>/` folder. This file is the only
shared state between runs: the status table and the carry-forward ledger at the bottom.

## Assumptions (change these before run R01 if wrong)
- **Purpose:** build a working knowledge base that ends in a decision on which derivatives
  strategies to build and how. Not a textbook; each run must feed a decision.
- **Core focus:** listed options and futures (equity index, single stock, VIX, commodities).
  Rates/credit OTC and crypto are branch runs (R12, R13) that can be dropped.
- **Trader profile:** not fixed yet (retail account, prop, or fund). R01 asks for it, because
  it changes R02, R03, R16 and R17 (access, data budget, margin regime).
- **Evidence standard:** the repo's standing rules. Strategy-return claims need the number,
  period, costs assumed and whether the result is out-of-sample.

## How a run uses this file
Start each run in a fresh session with:

```
/research <topic from the table> (set run R<nn>, see plans/2026-12-26-quant-derivatives-research-set.md)
```

When writing that run's `brief.md`:
1. **§3 What we already know:** copy the ledger entries of every run in its "Builds on" column,
   with the path to that run's `report.md`. Workers must not re-find them.
2. **§5 Out of scope:** list the sibling runs named in its "Not here" column, so runs don't overlap.
3. **§1 Decision:** use the "Decides" column.
4. After delivery: set the status here, and add to the ledger at most 5 verified findings,
   the open questions, and any term definitions later runs should reuse. One writer: the
   orchestrator of that run.

A run may start only when the runs it builds on are `done`. Runs in the same layer with no
dependency on each other can go in parallel sessions.

## Parallel mode (owner's decision, 2026-12-26)
R01 to R18 run at the same time in separate sessions, using the prompts in
`plans/2026-12-26-qd-briefs/`. This replaces the "How a run uses this file" and "Order" sections.
Each run states its assumptions about the others and writes `handoff.md` in its run folder. Only
R19, run last, reads those files and edits this one.

## Runs

Tier: S = STANDARD, D = DEEP (money rests on it or the literature is contested).

### Layer 0: map and plumbing
| ID | Slug | Topic | Decides | Builds on | Not here | Tier | Status |
|---|---|---|---|---|---|---|---|
| R01 | `qd-landscape` | Map of the field: product types, participant types, strategy families, who makes money from what; confirm or edit this run list | Which later runs to keep, drop or add; the trader profile | none | Any depth on a single topic | S | done |
| R02 | `qd-market-structure` | Venues and mechanics: listed vs OTC, clearing, margin regimes (SPAN, portfolio margin), exercise/assignment, fees, options market structure, 0DTE growth | Which markets and account types are feasible | R01 | Execution tactics (R16), crypto venues (R13) | S | done |
| R03 | `qd-data` | Data sources for options and futures: vendors, coverage, cost, history depth, known quality problems, cleaning practices | Which datasets to buy or collect | R01, R02 | Backtest method (R15), software (R17) | S | done |

### Layer 1: models
| ID | Slug | Topic | Decides | Builds on | Not here | Tier | Status |
|---|---|---|---|---|---|---|---|
| R04 | `qd-pricing-models` | Pricing models and numerics: Black-Scholes family, local vol, stochastic vol (Heston, SABR), jumps, rough vol; PDE, Monte Carlo, Fourier; American exercise. What practitioners actually use and why | Which models to implement for which products | R01 | Surface fitting (R05), forecasting (R06), ML pricers (R14) | S | not run; not needed for now |
| R05 | `qd-vol-surface` | Implied volatility surface: construction, arbitrage-free parameterisations (e.g. SVI), calibration, surface dynamics (sticky strike/delta), dividends and rates inputs | How to build and maintain a surface | R03, R04 | Trading the surface (R09) | S | not run; not needed for now |
| R06 | `qd-vol-forecasting` | Forecasting realised volatility: GARCH family, HAR, realised measures, implied vs realised, ML forecasts; measured out-of-sample accuracy | Which forecast to use as the signal baseline | R03 | Risk premium returns (R08) | D | not run; not needed for now |
| R07 | `qd-greeks-hedging` | Greeks and hedging in practice: discrete hedging error, transaction costs, model choice for delta, vega/gamma management, hedging P&L attribution | Hedging policy and P&L explain method | R04, R05 | Portfolio-level risk limits (R18), deep hedging (R14) | S | not run; not needed for now |

### Layer 2: strategies and evidence
| ID | Slug | Topic | Decides | Builds on | Not here | Tier | Status |
|---|---|---|---|---|---|---|---|
| R08 | `qd-vol-risk-premium` | Volatility risk premium and option-selling: variance premium, put-write, covered call, straddle selling, tail hedging; returns after costs, drawdowns, decay over time | Whether and how to harvest VRP | R02, R06, R07 | Relative value (R09), futures premia (R10) | D | done |
| R09 | `qd-vol-relative-value` | Volatility relative value: skew and term-structure trades, calendar spreads, dispersion/correlation, VIX futures and ETPs, cross-asset vol | Which RV trades have evidence and capacity | R05, R08 | Outright premium selling (R08) | D | done |
| R10 | `qd-futures-systematic` | Systematic futures: trend, carry, roll yield, basis, calendar spreads, term-structure signals across asset classes | Which futures strategies to include | R02, R03 | Options (R08, R09), crypto perps (R13) | D | done |
| R11 | `qd-flow-and-market-making` | Option market making and flow effects: quoting and inventory models, dealer gamma positioning, 0DTE impact, order-flow and open-interest signals | Whether flow signals are usable; what the counterparty is doing | R02, R05, R07 | Own-order execution (R16) | D | not run; not needed for now |
| R12 | `qd-rates-credit` (branch) | Rates and credit derivatives: swaps, swaptions, futures on rates, CDS and indices; systematic strategies and access constraints | Whether to extend beyond listed equity/commodity products | R02, R04 | Everything listed-equity | S | not run; not needed for now |
| R13 | `qd-crypto-derivatives` (branch) | Crypto derivatives: perpetual funding, cash-and-carry basis, listed options, venue and counterparty risk | Whether crypto is in the tradable universe | R02, R08, R10 | Spot crypto | S | not run; not needed for now |
| R14 | `qd-machine-learning` | ML in derivatives: deep hedging, neural calibration and pricing, option-return prediction, reinforcement learning; what has replicated results vs paper-only claims | Where ML is worth the build cost | R04, R06, R07 | Classical baselines already covered | D | not run; not needed for now |

### Layer 3: building and running it
| ID | Slug | Topic | Decides | Builds on | Not here | Tier | Status |
|---|---|---|---|---|---|---|---|
| R15 | `qd-backtesting` | Backtesting derivatives strategies: bid-ask and fill assumptions, early exercise, expiry and roll handling, stale quotes, look-ahead in IV, overfitting controls | Backtest standard every strategy must pass | R03, R05, one of R08–R10 | Live execution (R16) | D | done |
| R16 | `qd-execution-costs` | Execution and transaction costs: option spreads by moneyness and tenor, complex orders, auctions, futures impact, measured slippage | Cost model and order tactics | R02, R11 | Backtest design (R15) | S | done |
| R17 | `qd-tech-stack` | Tooling: open-source pricing and backtest libraries, broker and exchange APIs, storage for options data, build vs buy | The stack to build on | R03, R04, R15 | Data vendors (R03) | S | not run; only if a strategy passes |
| R18 | `qd-risk-and-capital` | Portfolio risk and capital: sizing, margin and leverage, stress and tail scenarios, short-vol blow-up case studies, regulation and tax for the chosen profile | Risk limits and capital plan | R02, R07, R08 | Single-trade hedging (R07) | D | not run; only if a strategy passes |
| R19 | `qd-synthesis` | Capstone: rank strategy candidates from R08–R14 against costs (R16), backtest standard (R15), stack (R17) and risk (R18); list contradictions between runs | What to build first. Then `/delegate` turns it into a build plan | all kept runs | New web research beyond gap-filling | S | done |

## Order
1. R01 alone (it can change the list).
2. R02, R03, R04 in parallel.
3. R05, R06, R10, R12 in parallel; then R07.
4. R08, R11; then R09, R13, R14.
5. R15, R16; then R17, R18.
6. R19.

Shortest useful path if time is limited: R01 → R02 → R03 → R04 → R05 → R07 → R08 → R15 → R18 → R19.

## Set-wide rules for every brief
- Source guidance: prefer peer-reviewed and working papers (SSRN, arXiv q-fin, journals),
  exchange and clearing-house documents, regulator publications, index methodology documents,
  practitioner books and first-hand write-ups. Treat with care: broker and vendor marketing,
  backtests without costs, strategy returns from the seller of the strategy. Avoid content farms.
- For every return claim record: period, universe, cost assumption, in- or out-of-sample,
  and whether it was replicated by someone else.
- Recency: market-structure facts (fees, margin rules, product volumes) must be dated and
  from the last two years. Foundational papers may be old; flag when later work revised them.
- Nothing in the set is investment advice; reports state evidence, not recommendations to trade.

## Carry-forward ledger
<!-- After each run: ≤5 verified findings with report path, open questions, reusable definitions. -->

### Glossary (terms fixed for the whole set)
- **The mix:** S&P 500 total return plus T-bills, weighted to the strategy's volatility. Beating it means a higher Sharpe ratio.
- **Sharpe ratio:** yearly return above T-bills divided by yearly volatility.
- **Alpha:** return beyond what exposure to the S&P 500 explains, unless another asset is named.
- **Quoted spread:** ask minus bid. **Effective spread:** twice the gap between the trade price and the midpoint.
- **Fill level:** how far across the spread a trade executes. 50% is mid, 100% is the full spread.
- **Volatility point:** one point of implied volatility. Profits of volatility trades are quoted in points per unit of vega.
- **Volatility risk premium:** implied volatility minus the volatility that follows.
- **Carry:** the return a position earns if prices don't change.
- **Held-and-rolled return:** the return of the futures contract actually owned each day.
- **Trial:** any variant whose result was looked at. **Luck test:** a bootstrap of all trials together; at most 5% may beat the chosen one.

### Findings by run
Figures are verified in the run named, unless marked ~.

**R01** (`research/2026-12-26-qd-landscape/`)
- India, year to March 2026: 87.7% of individual derivatives traders lost money after costs.
- Cboe put-writing, 2007 to November 2026: 7.0% a year, Sharpe 0.5, against 10.6% and 0.59 for the S&P 500.

**R02** (`research/2026-12-29-qd-market-structure/`)
- US-listed index options and futures are open to this trader. Contract size is the main limit: XSP about USD 74,000, MES about USD 37,000.
- Portfolio margin starts at USD 110,000 to 125,000.

**R03** (`research/2026-12-29-qd-data/`)
- ORATS option history costs USD 599 once; Norgate futures about USD 270 a year. Neither is needed: the carry test uses free public data.
- An unadjusted VIX futures splice gains 33.5% in total over 2007-2026, where the contract actually held loses 54.4% a year ~.

**R08** (`research/2026-12-29-qd-vol-risk-premium/`)
- Cboe PUT, 2010-2026, before costs: 8.1% a year against 9.8% for the mix; alpha -0.4% (t -0.3).
- Weekly put selling: alpha -3.2% a year (t -2.4).
- Short strangles lost 81% to 92% of about nine years' profit in February to May 2020.

**R09** (`research/2026-12-29-qd-vol-relative-value/`)
- No volatility relative-value trade beat the mix after costs on recent data. The hedged VIX futures rule lost USD 8 a trade in 2018-2026.
- Short S&P 500 against long Nasdaq-100 volatility: Sharpe 0.96 against 0.92 before costs, picked after the fact.

**R10** (`research/2026-12-29-qd-futures-systematic/`)
- Trend factor before costs: Sharpe 1.41 in 1985-2009, 0.40 since 2010, correlation with stocks -0.17.
- Seven trend funds, 2015-2026, after fees: 3.3% a year against 8.4% for the mix. As 20% of a portfolio they cut the 2022 fall from 20% to 15%.
- Multi-asset carry since 2010: Sharpe 0.14.

**R15** (`research/2026-12-30-qd-backtesting/`)
- Six gates: written first, real prices, costs, beats the mix, not luck and not calm, small live trial.
- 360 option-selling designs: average Sharpe 0.10 at mid, -0.25 at 75% of the spread plus a cent (vendor study).
- Eight walk-forward versions were all positive in 2013-2017 and all negative in 2018-2026.

**R16** (`research/2026-12-30-qd-execution-costs/`)
- SPY one-month options: median quoted spread 5 cents, August 2023 to August 2026.
- Commodity carry costs 3.0%, 2.6% and 1.2% of capital a year at USD 25,000, 100,000 and 500,000 (estimates).
- A midpoint order with a fallback pays 21% to 28% of the spread, against 50% for trading at once (same-day SPXW calls).

**R19** (`research/2027-01-01-qd-synthesis/`)
- Build no trading system yet: no candidate passes R15 after costs. Hold the mix; a 10-20% trend ETF is optional.
- Seven trend funds, 2015-2026, after fees: alpha 2.0% a year (t 0.7); a 20% holding raised the Sharpe ratio by 0.02, with a 35% chance of no gain.
- Products that sell calls on gold, silver and oil had alpha of -1.3% to -3.8% a year after fees.
- Nasdaq pair: 4% chance of luck before costs, 8% to 11% after, counting all 13 trades.
- Commodity carry after costs since 2010: 1.5%, 2.0% and 3.3% a year at USD 25,000, 100,000 and 500,000 (t 0.4 to 0.8).

### Open questions passed forward
- Does commodity carry clear R15 on real contracts since 2010, near USD 500,000? One simulation with free public data: `plans/2027-01-01-carry-simulation-brief.md`.
- Could a volatility forecast (R06) make option selling pay some of the time? Untested.
- What do retail multi-leg and 30-day option orders really pay?
- Sizing, leverage, tax (R18) and software (R17) are unanswered. Run them only if a strategy passes.

### Changes to this plan
- 2026-12-26: created.
- 2026-12-26: switched to parallel mode; prompts added in `plans/2026-12-26-qd-briefs/`.
- 2027-01-01: R19 finished. Statuses, glossary, findings and open questions filled in. R04 to R07, R11 to R14, R17 and R18 were not run.
- 2027-01-01: the carry test moved from paid to free public data, at the owner's request.
