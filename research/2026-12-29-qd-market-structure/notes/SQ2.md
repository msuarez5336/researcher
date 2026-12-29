# SQ2: margin regimes and capital (as of 2026-12-29)

## Answer
Cash accounts require full cover (strike for a short put); strategy-based (Reg T/FINRA 4210) margin uses fixed formulas; portfolio margin (PM) charges the worst modelled loss over a price and volatility stress and needs about USD 100,000-125,000 or more; futures are margined per contract (ES about USD 28,000 overnight, about USD 1,000-1,400 intraday at two brokers). "PM always lowers capital and is safe to use fully" is false: a broker says it can exceed Reg T, it rises without new trades, and rule floors can be raised by the broker.

## Findings
- [E] Short option: premium + 20% equity (15% broad index) less OTM amount, 10% floor (SQ2-1, -2). Strangle: greater side + other premium (SQ2-3).
- [E] Cash: short put = full strike (SQ2-4). Cash spreads only for European cash-settled index options (SQ2-5).
- [E] Spread margin = lesser of naked requirement or maximum loss (SQ2-6).
- [E] PM stress: IBKR +6/-8% broad index, +/-15% equities, IV shocks (SQ2-8). IBKR also states a USD 0.375 x multiplier per contract minimum, 30% on large concentrations, and initial = 110% of maintenance (same page).
- [E] PM entry: IBKR USD 110,000, restricted below 100,000 (SQ2-10); tastytrade 125,000 to activate, 100,000 to keep (https://tastytrade.com/learn/accounts/account-resources/portfolio-margin-risks/).
- [E] House add-ons: FINRA 4210(d)(1) requires firms to set own and consider higher requirements (SQ2-7); futures brokers can change without notice (SQ2-17).
- [E] Intraday after 26-10: deficit calculation excludes PM accounts; PM under USD 5M margins intraday like end of day (SQ2-13); single end-of-day calculation allowed (SQ2-14). Deficits to be met promptly; 90-day freeze for a practice of not meeting them by the fifth business day (notice text, not recorded as an item).
- [E] Stress: PM rises with price, IV, concentration (SQ2-12, [O]); cleared-market initial margin rose significantly in March 2020 (SQ2-18, old).
- [O] PM can be higher than Reg T for risky or concentrated books (SQ2-9).

## Capital table
Underlying for calculated examples (hypothetical, not market data): stock at USD 100, multiplier 100. Short 95 put for 2.00. Put spread 95/90 for 1.00 credit. Iron condor 95/90 and 105/110 for 2.00 total credit. Strangle short 95 put and 105 call, 2.00 each. Figures are gross requirement including premium received (subtract the credit for own cash tied up). PM "floor" = intrinsic-only loss versus current premium at the +/-15% endpoints; it ignores time value and IV shocks, so real PM margin will be higher. It is not an estimate.

| position | cash or Regulation T | portfolio margin | futures (SPAN-type) | source and date | evidence ids |
|---|---|---|---|---|---|
| Short put | Cash: 9,500. Margin: 2.00+20-5 = 17.00 x100 = 1,700 (15% index rate: 1,200). Calculated | floor 800 (calculated); broker figure not found | not found (futures options not covered) | Cboe page 2025; IBKR PM, seen 2026-12-29 | SQ2-1,-2,-4,-8 |
| Vertical (put credit spread, 5 wide) | Margin: 500 (own cash 400 after 100 credit). Cash account: only qualifying index options, max risk less credit = 400. Calculated | not found; loss at expiry cannot exceed 400 (calculated) | not found | FINRA 4210; Cboe 2025 | SQ2-5,-6 |
| Iron condor (5 wide each side) | Margin: 500 if treated as one spread (only one side can lose at expiry), own cash 300; 1,000 if broker margins two spreads separately. Calculated | not found; loss at expiry cannot exceed 300 (calculated) | not found | FINRA 4210 | SQ2-6 |
| Short strangle | Cash: not found (naked call not covered by the sources). Margin: max side 17.00 + other premium 2.00 = 1,900 (15% index: 1,400). Calculated | floor 600 (calculated). Separate broker example: 1,766 vs about 3,000 Reg T on a 161.82 underlying | not found | Cboe 2025; tastytrade, seen 2026-12-29 | SQ2-3,-11 |
| One ES future | not applicable | not applicable (IBKR: PM not available for commodity futures) | Overnight initial 28,359 long (25,449 short at TradeStation), maintenance 25,781; intraday 992.57 (Webull), 1,417.95 (TradeStation). MES overnight 2,836 (TradeStation, Webull) | Webull, TradeStation, seen 2026-12-29 | SQ2-15,-16 |

Account size (calculated from the figures above):
- 25,000: cannot hold one ES overnight at these brokers; MES (2,836) fits; no PM.
- 100,000: one ES takes about 28% of the account; below IBKR's 110,000 upgrade and tastytrade's 125,000 activation.
- 500,000: PM available subject to approval; still under the USD 5M threshold, so intraday PM rule applies.

## Conflicts
- PM lower (tastytrade example, SQ2-11) vs can be higher (IBKR, SQ2-9): lower for hedged or diversified books, higher for concentrated or high-risk ones.
- TradeStation and Webull agree on overnight long ES and differ on intraday (1,417.95 vs 992.57): intraday margin is a house figure.
- PM stress ranges differ: FINRA/IBKR use +/-15% for equities; tastytrade's example uses +/-20% (house setting).

## Not found
- Regulation T rule text (12 CFR 220): eCFR blocked. The 50% stock figure comes only from broker pages.
- SPAN / SPAN 2 methodology and official CME ES margin: cmegroup.com refuses requests (not fetched; search summaries only say CME sets margins to cover 99% of potential moves and is moving in-scope products to SPAN 2; unverified).
- SPAN-type figures for futures options positions; broker PM figures for spread or condor; any dated 2025 stress episode with retail margin increase percentages.
- ES contract notional (SQ1).

## Blocked
- ecfr.gov section page: bot-check page returned (fetch script reports "ok" but content is a CAPTCHA).
- cdn.cboe.com margin_manual.pdf: 403. stonex.com: 403. schwab.com pages: thin (no content). tastytrade.com/margin-requirements and IBKR margin-futures.php: 404. IBKR margin-futures-fops.php: cached but no ES figures. cmegroup.com: not attempted (known refusal).

## For other questions
- SQ3: FINRA Notice 26-10 effective 2026-06-04, phase-in to 2027-10-20.

## Search log
| # | query / call | purpose | new sources |
|---|---|---|---|
| 1 | fetch FINRA 4210, Cboe, eCFR, IBKR options | search | 3 |
| 2 | "portfolio margin risk losses margin call increase stress criticism 2025" | disconfirm | 1 |
| 3 | "SPAN 2 margin futures broker E-mini S&P initial margin 2026" | search | 0 usable |
| 4 | fetch tastytrade PM risks, IBKR futures, Notice 26-10, Schwab, FINRA FAQ | search | 2 |
| 5 | "portfolio margin vs Reg T short strangle example ... volatility spike expansion" | search/disconfirm | 3 |
| 6 | fetch tastytrade, Schwab, IBKR PM, Cboe manual; grep | search | 2 |
| 7-8 | greps of cache | quotes | 0 |
| 9 | "tastytrade futures margin requirements /ES /MES 2026" | search | 2 (TradeStation, Webull) |
| 10 | "CME margins raised ... SPAN 2 procyclicality" | disconfirm (stress) | 0 usable |
| 11 | fetch TradeStation, Webull, StoneX, tastytrade PM, BIS d537 | search | 4 |
| 12-15 | greps of cache | quotes | 0 |

Budget used: 15 of 15.
