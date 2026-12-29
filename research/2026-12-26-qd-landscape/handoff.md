# Handoff: R01 map of the field (2026-12-29)

## Decision answer
Concentrate on option selling (R08), systematic futures (R10) and the runs that decide whether they
survive: costs (R16), testing (R15), risk (R18) and access (R02). Drop R12 and R13 for now; discount R11 and R14.

## Findings
1. India FY26: 87.7% of individual derivatives traders lost net of costs (options 87.7%, futures 66.0%). Verified. LEAD-1
2. SEBI FY26 sample: 43.8% of 105 mainly-selling option traders lost against 89.9% of 4,634 buyers, but
   sellers averaged about -Rs 51.7 lakh net each against -Rs 1.28 lakh. Small group. Verified. LEAD-3
3. Cboe PutWrite, Jan 2007 to Nov 2026: 7.0% a year, Sharpe 0.5, drawdown -32.7%; S&P 500: 10.6%, 0.59,
   -50.9%. Index level, theoretical. Verified. LEAD-9, LEAD-10
4. Index option alphas indistinguishable from zero from about 2010 to Dec 2022; a premium remains but no
   larger than its market beta implies. Working paper. Verified after narrowing. SQ3-1, LEAD-23
5. SG Trend Index: -20.4% from May 2024 through May 2025, then +24.37% over the 12 months to April 2026. Verified. SQ3-5, LEAD-13

## Assumed from other runs
- US-listed futures and options are open to this trader with ordinary broker approval (R02). If not, R10 or R08 shrinks.
- Small futures contracts make a diversified program feasible (R10). If not, managed-futures funds are the alternative.
- Retail costs are high enough to erase thin edges (R16). If much lower, R14 and R09 deserve more weight.

## Open questions
- After-cost, worst-case-sized return of option selling. Smallest workable futures account. Account-level results of US option sellers.

## Terms
- Alpha: return beyond what exposure to the stock market explains.
- Eligible contract participant (ECP): an individual with more than USD 10 million in discretionary investments, or USD 5 million when managing a risk.
- Carry: the return earned if prices do not change.
- Rs 1 lakh = 100,000 rupees; Rs 1 crore = 10 million rupees.

## Run list verdict
| Run | Verdict | Reason |
|---|---|---|
| R02 market structure | Weight heavily | Access, margin and assignment decide what is possible; not answered here |
| R03 data | Normal | Needed before any test |
| R04 pricing models | Normal, keep it short | Nothing here suggests model choice is the constraint |
| R05 surface | Normal | Needed only if R09 proceeds |
| R06 volatility forecasting | Normal | Matters if selling is made conditional on a forecast |
| R07 hedging | Normal | Same condition as R05 |
| R08 option selling | **Weight heavily** | Most reachable and most contested (findings 2 to 4) |
| R09 relative value | Normal | Evidence gap here is large |
| R10 systematic futures | **Weight heavily** | Reachable; long record; live index data exist |
| R11 flow and market making | Discount | Explains the counterparty; not a strategy for this trader |
| R12 rates and credit | **Drop for now** | OTC closed; listed rate futures fit in R10 |
| R13 crypto | **Drop for now** | Carry near Treasury-bill levels; revisit if it widens |
| R14 machine learning | Discount | After-cost results are thin; do it after R08 to R10 |
| R15 backtesting | **Weight heavily** | Results flip with cost and margin assumptions |
| R16 execution costs | **Weight heavily** | About 60% of retail same-day option losses were costs |
| R17 tech stack | Normal, last | Depends on what survives |
| R18 risk and capital | **Weight heavily** | Seller losses are rare and large (finding 2) |
