# Brief: simulate commodity carry with free public data

*Written 2027-01-01. Not built yet. Everything runs here in the repo: no purchase, account, trial or Windows PC. It replaces the earlier plan that used paid data.*

**To start it later, say:** "Build and run `plans/2027-01-01-carry-simulation-brief.md`."

## Question
Would a long-short commodity carry program have made money after costs since 2010? Carry means holding the futures that pay you to hold them, and shorting the ones that cost most to hold.

Background: R19 (`research/2027-01-01-qd-synthesis/report.md`) expects a fail. Before costs, AQR's record since 2010 is 4.6% a year and not significant (t 1.1). A December 2026 draft found 6.0% for 2005-2025.

## Free data
I checked coverage and dates only. No returns were calculated.

| Data | Source | Covers | Use |
|---|---|---|---|
| Daily prices of the held contract, a second month and the next contract | [pysystemtrade](https://github.com/robcarver17/pysystemtrade), folder `data/futures/multiple_prices_csv` (commit bbf5cf8) | All 21 commodity markets in R16's list, to 28 March 2024 | Main test |
| The same, newer | [pst-csv-data](https://github.com/bug-or-feature/pst-csv-data), folder `data/multiple_prices_csv` (commit ef27b05) | 12 commodity markets, to 23 September 2025 | Later check |
| Energy futures, contracts 1 to 4 | US Energy Information Administration, for example [natural gas](https://www.eia.gov/dnav/ng/hist/rngc1d.htm) | To 5 April 2024 | Checking prices |
| Commodity carry factor | [AQR](https://www.aqr.com/Insights/Datasets/Century-of-Factor-Premia-Monthly) | To February 2026 | Sanity check |
| S&P 500 and T-bill rate | Yahoo (`^SP500TR`, `^IRX`) | To date | Alpha |
| Contract sizes | `data/futures/csvconfig/instrumentconfig.csv` in pysystemtrade | - | Dollar profit |
| Trading costs | `research/2026-12-30-qd-execution-costs/calc/contract_costs.csv` | - | Costs |

Download at run time and don't commit the price files. Commit only the code and results. Both repos are free to download. The first is open source (GPL-3); the second states no licence.

## The rule (one version only)
1. **Markets (16):** CORN, WHEAT, REDWHEAT, SOYBEAN, SOYOIL, SOYMEAL, GAS_US, CRUDE_W, GOLD, SILVER, COPPER, PLAT, SUGAR11, COTTON2, COCOA, LEANHOG. These fitted USD 500,000 in R16.
2. **Contract held:** the file's `PRICE_CONTRACT`. Use its roll dates and don't design new ones.
3. **Carry:** log of the nearer contract's price over the farther one's, divided by the years between them. Use `PRICE` and `CARRY`. The `CARRY` contract is sometimes nearer and sometimes farther, so read the contract dates to get the sign right.
4. **Each month-end:** rank the markets. Long the top half, short the bottom half. Skip a market that month if either price is missing.
5. **Trade at the next day's price,** never the price used for the ranking.
6. **Size:** USD 500,000 of capital and USD 1,000,000 of positions, split equally, in whole contracts. Use micros where they exist today.
7. **Profit:** daily price change of the contract held, divided by capital. On a roll day, use the new contract's previous price from `FORWARD`. Never count the jump between contracts as profit.
8. **Costs:** R16's half-spread and fee for every trade, with two trades per roll.

## Steps
1. **Test the code on made-up prices.** It must find a planted edge, find nothing in noise, and ignore roll jumps.
2. **Check the real prices** before looking at any profit:
   - Compare energy prices with the US agency's figures.
   - Compare the two repos on shared dates. Most markets agree within 1% on 88% to 99% of days, but heating oil on only 68%. Find out why; a difference in time stamps is likely.
   - List missing prices and every roll without a `FORWARD` price.
3. **Sanity check on all 21 markets, before costs.** The monthly correlation with AQR's carry factor should be at least 0.5 [O]. If not, look for bugs, but don't change the rule.
4. **Run the rule once** for January 2010 to March 2024 and compare it with the pass marks.
5. **Report, but don't judge on:**
   - 2005-2009.
   - The 12 markets from April 2024 to September 2025.
   - USD 25,000 and USD 100,000, with the markets that fit in R16.
   - The result without the best market.
6. **Have a fresh `claim-verifier` recompute** the main figures from the saved monthly returns.

## Pass marks
All four must hold, after costs, for January 2010 to March 2024:
1. Alpha to the S&P 500 has a t-value of at least 2 (Newey-West, 3 lags).
2. Alpha stays positive with spreads doubled.
3. Alpha is positive in the last third, July 2019 to March 2024.
4. The worst fall is no more than 35% of capital. [O] Change this before running if your limit differs.

**If any mark is missed, drop carry.** Don't try other signals, markets or dates. **If all pass,** it earns a closer look at sizing and a small live trial, not real money yet.

**Chance of a pass,** own estimate: 2% with no edge, 11% if carry is as weak as AQR's record after costs, 46% if it is as strong as the draft's.

## Limits to state in the report
- **Volunteer data, with no warranty.** The prices come from hobby projects, and their exact origin isn't documented for each market.
- **It stops in March 2024** for the full set of markets.
- **Some held contracts are far out.** Corn, wheat, soybeans and crude oil hold one contract month a year, so results may differ from studies that use the nearest contract.
- **Kansas wheat and silver have gaps.** Both prices exist at only 69% and 87% of month-ends.
- **Costs are today's estimates,** and the market list was chosen with hindsight.

## Output
`research/<date>-carry-simulation/` with `calc/` (code, monthly returns as CSV), `report.md` (pass or fail first, one page) and `verdicts/`. No researchers are needed.
