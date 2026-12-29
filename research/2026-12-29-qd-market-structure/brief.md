# Research brief: market structure and mechanics of listed derivatives (set run R02)

| Field | Value |
|---|---|
| Date (as-of) | 2026-12-29 |
| Requested by / for | Repo owner; run R02 of `plans/2026-12-26-quant-derivatives-research-set.md` |
| Run folder | `research/2026-12-29-qd-market-structure/` |
| Tier | STANDARD |
| Budget | 3 workers × 15 tool calls, up to 3 verification batches of ≤5 claims |

## 1. Decision
Which markets, contracts and account types are feasible for this trader.

## 2. Query type
Breadth-first: contract mechanics, margin and market organisation are independent questions with
different sources.

## 3. Known
R01 (`research/2026-12-26-qd-landscape/handoff.md`) and FINRA Notice 26-10 (branch
`claude/intraday-algo-options-research-hrbks2`). Trader profile as in the R02 prompt.

## 4. Sub-questions
- **SQ1:** Which listed contracts give the same exposure, and how do their mechanics differ? → `briefs/SQ1.md`
- **SQ2:** How do the margin regimes work, and how much capital do standard positions need under each? → `briefs/SQ2.md`
- **SQ3:** How is the US options market organised today, and what changed in 2024 to 2026? → `briefs/SQ3.md`

**Completeness test:** yes. Mechanics, capital and market rules together decide feasibility.
**Overlap test:** no. Margin belongs to SQ2 only; settlement and hours to SQ1; hour changes, fees and volumes to SQ3.

## 5. Out of scope
Order tactics (R16), crypto (R13), rates and credit (R12), tax and risk limits (R18), data vendors (R03).

## 6 to 9. Sources, stopping, verification, deliverables
As in `plans/2026-12-26-qd-briefs/R02.md`. The exact text sent to each worker is in `briefs/`.

## Approval
- [x] Approved 2026-12-29: the user asked to run R02, using the prompt that carries the plan's approval.
