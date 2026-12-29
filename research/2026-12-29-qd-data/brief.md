# Research brief: data for options and futures research (set run R03)

| Field | Value |
|---|---|
| Date (as-of) | 2026-12-29 |
| Requested by / for | Repo owner; run R03 of `plans/2026-12-26-quant-derivatives-research-set.md` |
| Run folder | `research/2026-12-29-qd-data/` |
| Tier | STANDARD |
| Budget | 3 workers × 15 tool calls, up to 3 verification batches of ≤5 claims |

## 1. Decision
Which datasets to buy, which to collect for free, and in what order. Tiers: free, under USD 100 a
month, up to USD 2,000 one-time.

## 2. Query type
Breadth-first: option quotes, other market data, and data errors are independent questions with
different sources.

## 3. Known
R01 handoff (`research/2026-12-26-qd-landscape/handoff.md`), plus three earlier reports on unmerged
branches, listed in `plans/2026-12-26-qd-briefs/R03.md`. Their vendor facts are in the worker briefs.

## 4. Sub-questions
- **SQ1:** Which vendors sell historical option quotes, at what coverage, depth and price? → `briefs/SQ1.md`
- **SQ2:** Which sources cover futures, volatility indexes, rates, dividends and positioning? → `briefs/SQ2.md`
- **SQ3:** What errors are documented, how are they cleaned, and what does cleaning do to results? → `briefs/SQ3.md`

**Completeness test:** yes. What exists at what price, plus what is wrong with it, decides the buying order.
**Overlap test:** no. Option vendors belong to SQ1, everything else sold as data to SQ2, papers on
errors to SQ3. Continuous-contract effects belong to SQ2.

## 5. Out of scope
Backtest method (R15), software and storage (R17), surface fitting (R05).

## 6 to 9. Sources, stopping, verification, deliverables
As in `plans/2026-12-26-qd-briefs/R03.md`. The exact text sent to each worker is in `briefs/`.

## Approval
- [x] Approved 2026-12-29: the user asked to run R03 with the prompt that carries the plan's approval.
- Reading chosen: options on futures were covered through futures vendors, since no option vendor offered them.
- Added by the lead: a small check on free VIX futures files (`notes/vx_roll_check.py`) to test the "free continuous series" claim.
