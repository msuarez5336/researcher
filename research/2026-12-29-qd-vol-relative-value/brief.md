# Research brief: Volatility relative value (R09)

| Field | Value |
|---|---|
| Date (as-of) | 2026-12-29 |
| Requested by / for | US-based individual trading own money at a retail broker, able to code |
| Run folder | `research/2026-12-29-qd-vol-relative-value/` |
| Tier | DEEP |
| Budget | 4 workers × 20 tool calls; one follow-up wave of ≤2 agents; ≤5 verification batches; one brief review |

Full request: `plans/2026-12-26-qd-briefs/R09.md`, with the user's update of 2026-12-29: build on R01, R02, R03 and R08,
and test each trade against an S&P 500 and T-bill mix of the same volatility.

## 1. The decision this research feeds
Which relative-value volatility trades have evidence after costs and fit a small account.

## 2. Question and query type
- **Main question:** After costs, and against an equal-volatility S&P 500 and T-bill mix, which volatility relative-value trades are worth this trader's time?
- **Query type:** breadth-first. VIX futures, skew and term structure, dispersion, and cross-sectional signals have separate
  literatures and can be answered independently.

## 3. What we already know / assume
- R08: S&P 500 option selling shows no alpha since 2010; weekly selling is worse; one crash can remove years of income.
- R03: held and rolled front VIX futures lost 54.4% a year, 2007-2026, no costs. An unadjusted splice hides it. Published option Sharpe
  ratios can be inflated by filters that use later prices. 24 stock-option strategies: none significantly positive after costs.
- R02: listed products are open to this trader; XSP is about $74,000 notional, SPX $742,000; portfolio margin from $110,000 to $125,000.
- Earlier runs on unmerged branches: Goyal and Saretto 16.1% a month before costs, 5.5% after; Cao and Han about zero at the full spread.
- Hypotheses to test: H1 shorting VIX futures in contango is a durable edge; H2 expensive index skew is a tradable premium;
  H3 dispersion is only for institutions; H4 most published option anomalies survive costs.
- Lead's own measurement (`calc/`): daily Cboe index files, VIX futures by contract and Yahoo prices to 2026-12-28.

## 4. Sub-questions
| ID | Sub-question | Depends on | Worker | Group |
|---|---|---|---|---|
| SQ1 | VIX futures, term structure and volatility products | none | researcher | A |
| SQ2 | Skew and option term-structure trades after costs | none | researcher | A |
| SQ3 | Dispersion and correlation, and whether an individual can do it | none | researcher | A |
| SQ4 | Cross-sectional and cross-asset signals, replication and costs | none | researcher | A |

**Completeness test:** yes, with the lead's calculations. Each worker fills rows of the same main table; the lead supplies the
equal-volatility comparison wherever a daily index, future or fund record exists. Studies without a daily series cannot be put through that test; the
report says so instead of guessing.

**Overlap test:** separated by instrument. Closest pair: SQ2 and SQ4, both on stock options. SQ2 owns skew and term
structure, SQ4 all other predictors and the replication papers.

## 5. Scope
- In scope: 1996 to 2026-12; US listed instruments first.
- Out of scope: outright option selling (R08), order-flow signals (R11), surface fitting (R05), sizing (R18), forecasting (R06), fill models (R16).
- Recency: fees, rules, volumes and prices dated 2024-12 or later.

## 6. Source guidance
Papers, exchanges, regulators, index methodology and fund documents first. Vendors and strategy sellers are self-reported. SSRN, SEC, CME, OCC and
Wiley refused automated requests on 2026-12-26.

## 7. Stopping rules
Worker: 20 calls, or two empty searches in a row. Run: one follow-up wave of at most 2 agents.

## 8. Verification plan
`check_quotes.py` on every quote; at most 5 `claim-verifier` batches of ≤5 claims on the numbers the answer rests on; own
calculations are in `calc/` as rerunnable scripts.

## 9. Deliverables
`report.md`, `sources.md`, `handoff.md`, plus notes, evidence, claims, verdicts and calc.

## 10. Worker briefs (exact text sent)
- [SQ1](briefs/SQ1.md)
- [SQ2](briefs/SQ2.md)
- [SQ3](briefs/SQ3.md)
- [SQ4](briefs/SQ4.md)

## Approval
- [x] Approved in advance by the user in the R09 brief ("This message is my approval of the plan") and in the request of 2026-12-29.

## Changes after brief-reviewer (2026-12-29)
Applied: filter-bias warning (SQ2, SQ4), splice warning (SQ1), risk statistics and data addresses for every return, minimum-size facts (SQ1, SQ2,
SQ4), known cheap-volatility result, user's named papers and a clearer cross-asset boundary (SQ4). Budgets unchanged.

## Second wave (2026-12-29)
Two agents, the most allowed: [SQ5](briefs/SQ5.md), later tests of the VIX futures basis rule plus product and cost facts; [SQ6](briefs/SQ6.md), calendars after costs,
earnings calendars, listed dispersion products, recent dispersion results.

## Paused by the user 2026-12-29, restarted 2026-12-30. State at the pause:
- Done: first wave (SQ1 to SQ4: evidence and notes) and the lead's calculations (`calc/rv_calc.py` and its CSV files).
- Stopped part-way: second wave (SQ5, SQ6). Any SQ5 or SQ6 files are incomplete. Restart these two agents; don't add a third.
- Completed after the restart: both second-wave agents, `calc/basis_rule.py`, five verification batches, report, sources and handoff.
- Not started: exact test of Simon and Campasano's rule (10 or more business days to settlement, 5-day hold, 2007-2011 against 2012-2026), claim
  verification, `report.md`, `sources.md`, `handoff.md`.
- `pages/` and the downloaded price data are not in git. Rebuild them with `fetch_page.py` and `calc/fetch_data.py`.
