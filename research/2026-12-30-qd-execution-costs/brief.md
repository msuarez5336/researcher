# Brief: execution and transaction costs (R16)

- **Date:** 2026-12-30. **Tier:** STANDARD, breadth-first (three independent questions, one researcher each, 15 calls each).
- **Decision:** the cost model for backtests, the order tactics to use, and whether to buy data to test two candidates.
- **Approval:** given by the user in the run request of 2026-12-30 (R16 brief: "This message is my approval of the plan").
- **Sub-questions:** SQ1 option spreads; SQ2 order tactics; SQ3 futures spreads, rolls, commissions and fees. Worker briefs are in `briefs/`.
- **Added by the user:** price candidate 1 (short S&P 500, long Nasdaq-100 30-day straddles) and candidate 2 (commodity carry); check the R08, R09 and R02 cost assumptions; one verdict per candidate with the break-even cost.
- **Lead's own work:** measured SPY and QQQ end-of-day spreads from DoltHub, and both candidate cost calculations. Scripts in `calc/`.
- **Known already:** handoffs of R01, R02, R03, R08, R09, R10. R15 owns backtest design; R02 margin; R17 broker software; R11 market-maker models.
- **Completeness test:** spreads, tactics and fees together with the lead's quotes give every column of the main table and both verdicts. XSP and XND spreads are the likely gap.
- **Overlap test:** split by instrument and by topic; each brief names the others' scope.
- **Verification:** quote check, then at most three claim-verifier batches of five.
- **Stop:** no second wave unless a sub-question is unanswered. No data purchases, no accounts, no working around blocks.
- **Deliverables:** `report.md`, `sources.md`, `handoff.md`.

## Readings chosen where the request was open
- "Round trip" means entry and exit both cross the spread. Holding to expiry is shown separately, because cash-settled options need no closing trade.
- The commodity carry cost uses a monthly sort with long and short legs. The contract list and turnover are assumptions and are shown as such.
