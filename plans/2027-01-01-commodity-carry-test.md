# Plan: one test of commodity carry

*Written 2027-01-01. Follows R19 (`research/2027-01-01-qd-synthesis/report.md`). Nothing has been bought or run. Choices marked [O] are mine and can be changed until step 2 freezes them.*

## The decision
Should any real money go into a long-short commodity carry program? Carry means holding the contracts that pay you to hold them (long) and shorting the ones that cost most to hold.

**Go ahead only if all three are true:**
1. **About USD 500,000 would be capital for this strategy alone.** If carry were a 20% slice of a USD 500,000 account, it would have the costs of a USD 100,000 program: 2.6% a year instead of 1.2%.
2. **You have a Windows PC.** The data program runs only on Windows ([Norgate](https://pypi.org/project/norgatedata/)).
3. **The likely prize is worth it.** If it passes, plan on half the backtest: about USD 8,000 to 12,000 a year before tax. AQR's version has had a 51% fall since 2010.

## Odds of passing
Chance of reaching t = 2 over the 17 years 2010-2026, own calculation with normal returns:

| If the true Sharpe ratio after costs is | Which matches | Chance of a pass |
|---|---|---|
| 0 | No edge | 2% |
| 0.20 | AQR's record since 2010, less costs | 12% |
| 0.50 | The December 2026 draft's 2005-2025 record, less costs | 52% |

A fail would not prove that carry is dead. It would show that the evidence is too weak to trade on.

## What the data licence means
- **I may not see the prices.** Norgate bars personal AI accounts from using its data, but allows AI to write the code and read the results ([terms](https://norgatedata.com/faq.php)).
- **So the work is split.** I write and test the code on made-up prices. You run it on your PC and share only the results file.
- **Never upload or commit the price files.** They must also be deleted when the subscription ends. Results may be kept if they count as derived data under the licence.

## Steps
| # | Who | Step | Cost | Stop if |
|---|---|---|---|---|
| 1 | Claude | Write the code and made-up price data. Check that it finds a planted edge, finds nothing in noise, and handles rolls, missing days and negative prices | Free | A check fails and can't be fixed |
| 2 | You | Read the rules below and approve them. Claude commits them before any real data is used | Free | You disagree with a pass mark |
| 3 | You | Start Norgate's free trial (3 weeks, 2 years of history) and run the script, only to confirm that it works. It prints no profit figures | Free | A market or field is missing |
| 4 | You | Buy the 6-month futures package | USD 148.50 | - |
| 5 | You | Run the data check. Share the results file | - | The check fails. Fix bugs only, never the rule |
| 6 | You | Run the real test once. Share the results file | - | - |
| 7 | Claude | Judge it against the pass marks. A fresh checker recomputes the statistics from the monthly returns | - | Any mark is missed: drop carry for good |
| 8 | You | Delete the price files before the subscription ends | - | - |

If it passes, next come R18 (sizing, margin, tax) and a small live trial. Real money is not the next step.

## The rule, to be frozen in step 2
| Item | Choice |
|---|---|
| Markets (16) | Corn, wheat, Kansas wheat, soybeans, soybean oil, soybean meal, natural gas, crude oil, gold, silver, copper, platinum, sugar, cotton, cocoa, lean hogs |
| Why these | They fitted USD 500,000 in R16. Norgate's list shows all of them starting by 1990 |
| Contract held | The nearest regularly traded month that neither expires nor reaches first notice day in the coming month |
| Carry | Log price of the held contract minus that of the next regular month, divided by the years between their expiries |
| Ranking | At each month-end settlement. Long the top 8, short the bottom 8 |
| Trade time | Settlement on the next trading day, so the signal and trade never share a price |
| Size | Capital fixed at USD 500,000. Total positions of USD 1,000,000, so USD 62,500 a market, in whole contracts |
| Contracts | Micros where they exist today, full-size otherwise. Prices before the micros existed come from the full-size contract |
| Returns | Daily change of the contract actually held, divided by USD 500,000. No spliced prices. Interest on cash is left out |
| Costs | R16's cost per contract for every trade, with two trades per roll (`calc/contract_costs.csv`) |
| Periods | Judged on January 2010 to December 2026. January 2005 to December 2009 is reported but can't rescue a fail |
| Variants | None. No other signal, market list or dates |

Carry isn't adjusted for interest rates as in the draft, because subtracting the same rate from every market doesn't change the ranking.

## Data check (step 5)
Run the same ranking on all 21 markets in R16's list, equally weighted and before costs, for 2005-2025. Both must hold [O]:
- The return is between 3% and 9% a year. The draft found 6.0% on a wider set of markets ([draft](https://www.aeaweb.org/conference/2027/preliminary/paper/id5kdeZK)).
- The monthly correlation with AQR's free commodity carry series is at least 0.5.

This step must not show the real test's results.

## Pass marks (step 7)
All five must hold, on 2010-2026 after costs:

| # | Mark | Source |
|---|---|---|
| 1 | Alpha to the S&P 500 has a t-value of at least 2 (Newey-West, 3 lags) | R19 |
| 2 | Alpha is still positive with spreads doubled | R19 |
| 3 | Alpha is positive in the last third, May 2021 to December 2026 | R15, gate 4 |
| 4 | Worst fall is no more than 35% of capital, measured daily | My choice [O]; set your own limit before step 2 |
| 5 | Required margin never exceeds half the account, using today's margin rates and again at double those rates | My choice [O] |

The script also reports results for March 2020, each market's share of the profit, and the result without the best market. These are for information only.

## What could still mislead
- **Hindsight in the market list.** These 16 markets are liquid today. Ones that faded are missing.
- **Costs are today's estimates,** from one holiday week. Spreads in 2010 may have been wider.
- **Limited, known data.** AQR's record since 2010 is already known, so 2010-2026 isn't truly unseen.

## Changes from R19
- Six months of data is enough, so the cost is USD 148.50, not about USD 270.
- USD 500,000 means capital for this strategy, not the size of the whole account.
- Marks 3 to 5 are new.

## Files
Code goes in `research/<date>-carry-test/calc/`, results in `results/`. Price files stay on your PC, outside the repo.
