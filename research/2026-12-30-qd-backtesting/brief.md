# Research brief: Backtesting standard for derivatives strategies (R15)

| Field | Value |
|---|---|
| Date (as-of) | 2026-12-30 |
| Requested by / for | US-based individual trading own money at a retail broker, able to code |
| Run folder | `research/2026-12-30-qd-backtesting/` |
| Tier | DEEP |
| Budget | 4 workers × 20 tool calls; one follow-up wave of ≤2 agents; ≤5 verification batches; one brief review |

Full request: `plans/2026-12-26-qd-briefs/R15.md`. That brief says not to use other runs' results; R01, R02, R03, R08, R09 and R10 have finished since,
so this run builds on their handoffs, a deliberate departure that the report states. R16 (costs) may run at the same time and owns measured spreads.

## 1. The decision this research feeds
The standard every strategy must pass before real money is used. First users: commodity carry (R10), short S&P 500 against long Nasdaq-100 volatility (R09), and
commodity and Treasury option selling (R08).

## 2. Question and query type
- **Main question:** Which rules must a backtest of option selling, multi-leg volatility trades or futures follow, and how much does breaking each one change the result?
- **Query type:** breadth-first. Fills, mechanics, data errors and statistics have separate literatures.

## 3. What we already know / assume
- `research/2026-11-06-options-swing-backtest-spec/report.md` (branch claude/inspiring-cerf-epxwvd): spec for bought options, held up to 10 days. Fill k = 0.70 base, 1.0 stress; pre-close snapshots;
  prior-day open interest; PBO or deflated Sharpe ratio. This run extends it.
- `research/2026-11-12-long-dated-option-setups/report.md` (branch claude/fervent-hopper-1ajvym), "Rules for the test": 50% and 75% of the spread; t above 3; overlap correction.
- R01 (`research/2026-12-26-qd-landscape/handoff.md`): results flip with cost and margin assumptions, so this run is weighted heavily.
- R03: error table for option data; splits in ORATS snapshot times; unadjusted VIX futures splice. R08, R09, R10: the equal-volatility S&P 500 and T-bill mix as benchmark.
- Hypotheses to test: H1 mid fills are acceptable for liquid options; H2 early assignment barely matters; H3 published option strategies replicate; H4 a good walk-forward result is enough.
- Lead's own measurement (`calc/`): effect of crash-free samples, entry delay, roll splicing, return denominators and trial counts, from data already held.

## 4. Sub-questions
| ID | Sub-question | Depends on | Worker | Group |
|---|---|---|---|---|
| SQ1 | Fill and cost assumptions | none | researcher | A |
| SQ2 | Option and futures mechanics | none | researcher | A |
| SQ3 | Data and timing errors | none | researcher | A |
| SQ4 | Overfitting, rare losses, short samples | none | researcher | A |

**Completeness test:** yes. Each worker fills rows of one rule table; the lead turns them into a pass/fail checklist and adds measured effects from own data.

**Overlap test:** closest pairs are SQ1 and SQ3 on bad quotes (SQ1 owns the price paid, SQ3 owns whether the quote was valid or known) and SQ3 and SQ4 on failed results (SQ3 owns named
cases, SQ4 owns decay across many strategies).

## 5. Scope
- In scope: US-listed options and futures, end-of-day data first, 1996 to 2026-12.
- Out of scope: order tactics and measured spreads (R16), vendors (R03), software (R17), sizing (R18).
- Recency: fees, rules, volumes and prices dated 2024-12 or later.

## 6. Source guidance
Papers, exchanges, regulators, index methodology and official documentation first. Vendors are self-reported.

## 7. Stopping rules
Worker: 20 calls, or two empty searches in a row. Run: one follow-up wave of at most 2 agents.

## 8. Verification plan
`check_quotes.py` on every quote; at most 5 `claim-verifier` batches of ≤5 claims; own calculations in `calc/` as rerunnable scripts.

## 9. Deliverables
`report.md`, `sources.md`, `handoff.md`, plus notes, evidence, claims, verdicts and calc. The report states what it extends in the two earlier specs. `handoff.md` uses the R15 headings. Finish: commit and push to this session's branch, no pull request.

## 10. Worker briefs (exact text sent)
- [SQ1](briefs/SQ1.md)
- [SQ2](briefs/SQ2.md)
- [SQ3](briefs/SQ3.md)
- [SQ4](briefs/SQ4.md)

## Approval
- [x] Approved in advance by the user in the R15 brief ("This message is my approval of the plan") and started in this session on 2026-12-30.

## Changes after brief-reviewer (2026-12-30)
Applied: account sizes (SQ2), choice of period (SQ3), purging and trial definition (SQ4), margin scope (SQ2), bad-quote split (SQ1, SQ3), known commissions (SQ1), handoff and finish steps. Budgets unchanged.

## Second wave (2026-12-30)
Two agents, the most allowed: [SQ5](briefs/SQ5.md), the original look-ahead paper and exit quotes; [SQ6](briefs/SQ6.md), formulas, purging, critiques, paper trading, futures costs.

## Finished (2026-12-30)
Six researchers, one brief review and five verification batches used, the most allowed. The check overturned the lead's first reading of Muravyev and Pearson; the 75% fill now rests on Bryzgalova et al.
