# Research brief: Volatility risk premium and option selling (R08)

| Field | Value |
|---|---|
| Date (as-of) | 2026-12-29 |
| Requested by / for | US-based individual trading own money at a retail broker, able to code |
| Run folder | `research/2026-12-29-qd-vol-risk-premium/` |
| Tier | DEEP |
| Budget | 4 workers × 20 tool calls; one follow-up wave of ≤2 agents; ≤5 verification batches; one brief review |

Full request: `plans/2026-12-26-qd-briefs/R08.md`.

## 1. The decision this research feeds
Whether to harvest the volatility risk premium, in which markets, and with which structure.

## 2. Question and query type
- **Main question:** After costs and at equal risk, is selling options worth doing for this trader, where, and how?
- **Query type:** breadth-first. The four sub-questions (size, implementable return, location, losses) use different
  literatures and can be answered independently.

## 3. What we already know / assume
- From R01 (`research/2026-12-26-qd-landscape/handoff.md`): PUT index 2007 to 2026 trails the S&P 500 in return and
  Sharpe; option alphas about zero from 2010 to 2022 (Dew-Becker and Giglio); most sellers in an Indian sample won, but the
  average seller lost more than the average buyer.
- From the 2026-11-07 runs on unmerged branches: buying 10-day straddles at Cboe implied-volatility levels lost 7% to 23% of
  premium on seven tickers (daily data, modelled prices, no costs).
- Hypotheses to test: H1 the premium is stable; H2 selling beats equities per unit of risk; H3 it is
  strongest in the shortest expiries; H4 cheap wings make it safe.
- Lead's own measurement: daily Cboe index files and Yahoo fund prices to 2026-12-28 (`calc/`).

## 4. Sub-questions
| ID | Sub-question | Depends on | Worker | Group |
|---|---|---|---|---|
| SQ1 | Size, change and beta share of the index variance premium | none | researcher | A |
| SQ2 | After-cost results of implementable strategies and live funds | none | researcher | A |
| SQ3 | Where else the premium exists and where it is absent | none | researcher | A |
| SQ4 | Losses, wings and tail hedges | none | researcher | A |

**Completeness test:** yes, with the lead's calculations. SQ1 and SQ3 say where there is something to harvest, SQ2 what is
left after costs, SQ4 what it can cost. Capital needs by account size come only from contract multipliers and cash
collateral; R02 owns margin rules, R18 owns sizing.

**Overlap test:** separated by literature. Closest pair: SQ1 (index premium, 30 days and longer) and SQ3 (other markets and
expiries under a month). SQ2 covers condors as return strategies, SQ4 covers what the wings cost.

## 5. Scope
- In scope: 1986 to 2026-12; US listed options first.
- Out of scope: skew, term-structure and dispersion trades, VIX products (R09); sizing and blow-up case studies (R18);
  fill models (R15, R16); margin and access rules (R02).
- Recency: fees, rules, volumes and prices dated 2024-12 or later.

## 6. Source guidance
Papers, exchanges, regulators, index methodology and fund documents first. Vendors and strategy sellers are self-reported. AQR and
Universa are both self-interested. SSRN, SEC, CME, OCC and Wiley refuse automated requests.

## 7. Stopping rules
Worker: 20 calls, or two empty searches in a row. Run: one follow-up wave of at most 2 agents.

## 8. Verification plan
`check_quotes.py` on every quote; at most 5 `claim-verifier` batches of ≤5 claims on the numbers the answer rests on; own
calculations are in `calc/` as a rerunnable script.

## 9. Deliverables
`report.md`, `sources.md`, `handoff.md`, plus notes, evidence, claims, verdicts and calc.

## 10. Worker briefs (exact text sent)
- [SQ1](briefs/SQ1.md)
- [SQ2](briefs/SQ2.md)
- [SQ3](briefs/SQ3.md)
- [SQ4](briefs/SQ4.md)

## Approval
- [x] Approved in advance by the user in the R08 prompt ("This message is my approval of the plan"), 2026-12-29.

## Changes after brief-reviewer (2026-12-29)
Applied: priority order inside SQ2 to SQ4, explicit SQ1/SQ3 and SQ2/SQ4 boundaries, margin and leverage scope, contract multipliers
for minimum capital (SQ2), equal-risk column, corrected known result, time scope. Budgets stay at 20 calls, as the user set them.
