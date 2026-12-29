# Research brief: systematic futures strategies (set run R10)

| Field | Value |
|---|---|
| Date (as-of) | 2026-12-29 |
| Requested by / for | Repo owner; run R10 of `plans/2026-12-26-quant-derivatives-research-set.md` |
| Run folder | `research/2026-12-29-qd-futures-systematic/` |
| Tier | DEEP |
| Budget | 4 workers × 20 tool calls, one brief review, up to 2 follow-up workers, up to 5 verification batches of ≤5 claims |

## 1. Decision
Which futures strategies to include and the smallest account that can run them.

## 2. Query type
Breadth-first: trend, carry, commodity signals and small-account feasibility rest on separate literatures.

## 3. Known
Handoffs of R01 (landscape), R02 (market structure), R03 (data) and R08 (volatility premium). The facts the workers need are in their briefs.

## 4. Sub-questions
- **SQ1:** What has trend following earned over long samples and in live funds, and is it fading? → `briefs/SQ1.md`
- **SQ2:** What has carry earned across futures markets, and what are its crash risks? → `briefs/SQ2.md`
- **SQ3:** Which commodity term-structure, basis and calendar-spread strategies have evidence? → `briefs/SQ3.md`
- **SQ4:** What does it take to run a diversified futures program in a small account? → `briefs/SQ4.md`
- **Lead:** own calculation of live trend funds and AQR's trend series against an S&P 500 and T-bill mix of the same
  volatility, with the added value next to a stock portfolio → `calc/`, `evidence/LEAD.jsonl`

**Completeness test:** yes. Evidence per strategy, a common yardstick and small-account limits together answer the decision.
**Overlap test:** trend belongs to SQ1, carry to SQ2 (commodity carry as one asset class only), commodity-specific signals to SQ3,
costs and sizing to SQ4. Fund returns against the benchmark mix belong to the lead.

## 5. Out of scope
Options (R08, R09), VIX futures (R09), crypto (R13), rates and credit relative value (R12), backtest standards (R15), data vendors (R03).

## 6 to 9. Sources, stopping, verification, deliverables
As in `plans/2026-12-26-qd-briefs/R10.md`. The exact text sent to each worker is in `briefs/`. Every number and ranking in Top
findings and in the main table's kept rows goes to a claim-verifier.

## Brief review
brief-reviewer, 2026-12-29: "fix first". Applied: recent-period and stock-correlation columns for SQ2 and SQ3, crash-risk scope for SQ2,
momentum boundary for SQ3, sizing basis, cost basis and spec sources for SQ4. The lead also covers ETF returns and any downloadable carry or commodity series.

## Approval
- [x] Approved 2026-12-29: the user asked to run R10, using the prompt that carries the plan's approval.
