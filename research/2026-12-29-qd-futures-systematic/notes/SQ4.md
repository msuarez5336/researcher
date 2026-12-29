# SQ4: running a futures program in a small account (as of 2026-12-29)

## Answer
An individual can run a diversified-looking futures book with micros, but cannot match a full program's holdings at these sizes: one simulation holds on average 5, 12 and 30 instruments at USD 25,000, 100,000 and 500,000. At USD 25,000 it could not reach its volatility target; from about USD 100,000 tracking is fairly close in backtests, though the evidence is from two practitioners, not peer-reviewed. ETFs cost 0.85% to 0.90% a year and need no contract granularity.

## Findings
- [E] Breadth has diminishing returns in Carver's backtest: SR 0.61 with 8 instruments vs 0.70 with 37, fractional positions, in-sample (SQ4-1).
- [O] Carver's rule of at least 4 contracts at maximum forecast restricts small accounts to very few instruments (SQ4-2).
- [E] Rounding/size penalty, 45 instruments: about 0.1 SR at USD 100k, 0.3 SR at 50k; dynamic optimisation reduces it (SQ4-3, SQ4-4). In-sample, author-built.
- [E] Held instruments 5 / 8 / 12 / 30 at USD 25k / 50k / 100k / 500k (SQ4-7); 25k misses the vol target (SQ4-8); 50k and 100k correlate 0.86 and 0.90 with the 500k book (SQ4-9). Naive rounding differs a lot from optimisation (SQ4-10). The author also says the return levels of this backtest do not reconcile, so it gives no return evidence. It uses today's contract menu back to 2006, including contracts that did not exist then. The author runs a CTA (self-interest).
- [E] Live costs, one trader: commissions 0.33% + slippage 0.55% = 0.88% of capital, 2025/26 (SQ4-6). Account size, vol target and turnover were not captured.
- [E] Backtest costs 0.13 SR units (SQ4-5). Calculated: 0.13 x 22.4% realised vol = about 2.9% of capital a year. The post says holding (roll) costs are now in its calculations; it is not explicit that the 0.13 includes them.
- [E] IBKR commission USD 0.25 micro, 0.85 standard per contract, tier up to 1,000 a month, excluding exchange fees (SQ4-12, SQ4-13).
- [O] Man: more alternative markets raise long-run Sharpe, traditional markets give more crisis defensiveness (SQ4-11). Micro menus are mostly traditional markets (my inference).

## Notional and what fits (calculated)
Notional per contract as % of account = notional / account. Notionals from the brief (2026-12-28/29); ZN is face value, not market value.

| contract | notional USD | at 25k | at 100k | at 500k |
|---|---|---|---|---|
| MES | 37,000 | 148% | 37% | 7.4% |
| ES | 371,000 | 1484% | 371% | 74% |
| MCL | 8,700 | 35% | 8.7% | 1.7% |
| ZN | 100,000 face | 400% | 100% | 20% |

Minimum capital (calculated, ILLUSTRATIVE): N x notional x instrument vol / (IDM x instrument weight x vol target). Inputs are my assumptions, not sourced: MES vol 16%, IDM 2.5, weight 1/8 (8 instruments), target 20%, N = 4 contracts. Result: about USD 379,000 for MES alone to hold 4 contracts at average forecast. Carver states his 4-contract rule at MAXIMUM forecast (twice average, so 2 contracts on average), which gives about USD 189,000; 1 contract on average gives about USD 95,000. The formula is standard position-sizing algebra, not quoted from a source.

Other micro sizes (AMP page; prices not found, so no notional): M6E 12,500 EUR; MGC 10 oz (SQ4-14); MHG 2,500 lb; MNG 1,000 MMBtu; MZC 500 bushels; MTN USD 10k note; 10YY USD 10 DV01. AMP also lists micro equity indexes, FX, Treasury, yield, grain, metal and energy contracts.

## Table
| account size | markets that fit | contracts used | expected cost per year | result against a full-size program | main problem | evidence ids |
|---|---|---|---|---|---|---|
| USD 25,000 | about 5 held on an average day (simulation, from 224 candidates) | mix not found; micros implied | not found for this size | 0.79 monthly correlation with the 500k book (not a full program); realised vol 19% vs 25% target | cannot reach target risk; naive rounding realised 3% vol (not in evidence file; same page) | SQ4-7, 8 |
| USD 100,000 | about 12 held (Carver reports 7 for his, second-hand via Garcia) | mix not found | about 2.9% (calculated, Carver 45-instrument backtest, 22.4% vol) | 0.90 vs 500k book; Garcia cites Carver 0.91 vs a USD 50M book (second-hand) | SR penalty about 0.1 | SQ4-4, 5, 7, 9 |
| USD 500,000 | about 30 held | mix not found | Carver live 0.88% (his account size not captured) | reference book in that simulation; no comparison to a full program found | still far fewer holdings than the candidate list | SQ4-6, 7, 10 |

Cost assumptions: turnover not found (no sourced figure). Commission per contract USD 0.25 micro / 0.85 standard (IBKR) plus exchange fees (amount not found). Vol target: 25% (Garcia), 22.4% realised (Carver backtest), Carver live target not captured. Spread: only Carver's aggregate slippage. Roll costs: no separate figure found. The 2.9% and 0.88% differ in method (backtest incl. costs model vs live) and are not directly comparable. Interest on idle cash and margin not analysed (Carver reports a "cost of margin" 2.9% line, seen only in a search summary).

## Managed-futures ETFs
| ticker | issuer | expense ratio | launch date | assets | what it replicates | evidence ids |
|---|---|---|---|---|---|---|
| DBMF | iM Global Partner (sub-adviser DBi) | 0.85% | 2019-05-07 | USD 5.67bn (2026-12-28) | pre-fee performance of leading managed futures hedge funds | SQ4-15, 16, 20 |
| KMLM | KraneShares (Mount Lucas) | 0.90% | 2020-12-01 | USD 448m (page net assets; date not captured) | KFA MLM Index, 22 futures: 11 commodities, 6 currencies, 5 bond markets, no equities listed | SQ4-18, 19 |
| CTA | Simplify | 0.91% gross, 0.86% net | 2022-03-07 | USD 765m (2026-12-28) | active long/short systematic strategy on commodity and interest-rate futures (not a replication) | SQ4-17 |

CTA assets, launch date and strategy, and KMLM assets, were read from the cached issuer pages but have no separate evidence item. CTA page also states a waiver of the management fee to 0.70% through at least 2027-10-31. Expense ratios exclude the fund's own trading costs (not found).

## Conflicts
- Challenge to "micros let an individual match a fund": opposed by SQ4-3, 4, 7, 8. Partly supported in correlation terms at 100k and above (SQ4-9; Carver 0.91, second-hand).
- Carver's 2016 result (breadth adds little past 8: 0.61 to 0.70) vs Man's emphasis on broad and alternative markets (SQ4-1, 11). Different settings: simulated small set of liquid futures vs institutional universe.
- Carver 7 vs Garcia 12 instruments held at 100k: different universe and vol target (20% vs 25%).
- A 25% vol target implies high gross leverage (Garcia: about 26x on one hypothetical day); ETF vol not collected, so fee-vs-cost per unit of risk is not comparable.

## Not found
Turnover figure; roll cost as a separate number; exchange fees per micro; DBMF/CTA holdings count and fund trading costs; micro notionals for gold, copper, gas, FX, grains (gold price sources conflicted); peer-reviewed or independent comparison of small portfolios with full programs; live small-account records.

## For other workers
SQ1/SQ2: Man "Optimal Market Mix" (alternative vs traditional markets) is at www.man.com/insights/trend-following-optimal-market-mix.

## Blocked
github.com (403), us.etrade.com (disconnect), ninjatrader.com PDF (404). The IBKR micro comparison page cached without contract specs. No instructions found in page content.

## Search log
| # | query | purpose | useful new sources |
|---|---|---|---|
| 1 | Carver minimum capital trend following small account number of instruments | search | 2 |
| 2 | managed futures replication versus micro futures small account fails diversification tracking error | disconfirm | 1 (not used) |
| 3 | DBMF KMLM CTA expense ratio prospectus 2026 net assets | search | 3 |
| 4 | Carver 2026 annual review futures trading costs slippage commissions percent of capital | search | 1 |
| 5 | micro futures contract specifications multiplier list ... AMP 2026 | search | 1 |
| 6 | Carver minimum capital formula ... micro futures blog | search | 1 (Garcia) |
| 7 | micro futures notional value December 2026 ... | search | 0 |
| 8 | how many markets does trend following need ... Man AHL | search/disconfirm | 1 |
| 9 | gold futures price December 28 2026 | search | 0 |

Tool calls: 20 of 20.
