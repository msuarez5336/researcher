# SQ1: contract mechanics (as of 2026-12-29)

## Answer
The same S&P 500 exposure is listed as cash-settled European index options (SPX AM, SPXW PM, XSP PM), American share-delivering SPY options, and options on ES futures that deliver a future (quarterlies American, weeklies European). "Index options are always better" holds for early-assignment and delivery risk, but not without qualification: AM-settled SPX and VIX options stop trading before their settlement value is set, and size differs about 1000x (Nanos to SPX). Spreads and liquidity (not measured here) are the other counter-argument.

## Findings
- [E] Exercise style and notional by S&P contract (SQ1-1, SQ1-2; Cboe, self-reported).
- [E] SPX AM stops trading the prior day; SPXW and XSP expiring series trade into expiry day (SQ1-3, SQ1-4).
- [E] XSP against SPY: assignment, delivery, hours (SQ1-5, SQ1-7); [O] contra-exercise risk (SQ1-6).
- [E] Dividend-driven early assignment (SQ1-8); OCC 0.01 exercise threshold (SQ1-9); broker may act before expiry (SQ1-10).
- [E] ES options: American quarterlies, European weeklies (SQ1-11, SQ1-12). The same filing gives a 4:00 p.m. ET fixing for Tue/Thu weeklies and 3:00 p.m. CT termination for Friday weeklies.
- [E] VXM USD 100, cash (SQ1-13, SQ1-14); VIX option last trading day (SQ1-15); VIX option style, unverified (SQ1-16).
- [E, unverified] Crude and gold (SQ1-17, SQ1-18).

## Table
| contract | exercise style | settlement | multiplier / approx. notional | trading hours | early assignment or expiry risk | evidence ids |
|---|---|---|---|---|---|---|
| SPX | European | cash, AM | USD 100; 650,000 at index 6,500 | RTH 9:30-4:15 ET, curb to 5:00, GTH 8:15 pm-9:25 am ET | no early assignment; no trading between last session and AM print | 1,2,3 |
| SPXW | European | cash, PM | USD 100; 650,000 | as SPX; expiring series stop 4:00 pm ET | no early assignment; settlement-price risk | 1,2,3 |
| XSP | European | cash, PM | USD 100 on 1/10 index; 65,000 | 8:30-3:15 CT, curb to 4:00, GTH 7:15 pm-8:25 am; expiring weeklys/EOM stop 3:00 CT | no early assignment | 1,2,4,5,7 |
| SPY | American | shares, PM | 65,000 (multiplier: not found) | regular hours only (exact times: not found) | early assignment, dividend and contra-exercise risk | 1,2,5,6,7,8 |
| Options on ES | quarterlies American; weeklies European | into an ES future; cash-fixing time varies by series | USD 50 per point (unverified, taken from the ES future) | not found | American series can be assigned early; ITM at expiry auto-exercised into a future | 11,12 |
| ES | n/a | cash (unverified, search summary) | USD 50 per point (unverified) | Sun 6 pm-Fri 5 pm ET (unverified) | expiry/roll | none |
| MES | n/a | cash (unverified) | USD 5 per point ($5.00 x S&P 500 seen in the cached 2020 CME webinar on IBKR) | same as ES (unverified) | expiry/roll | none |
| VIX options | European (unverified) | cash, AM (unverified) | USD 100 | 8:30-3:15 CT, curb to 4:00, GTH 7:15 pm-8:25 am | last trade is the day before settlement | 15,16 |
| VX / VXM futures | n/a | cash, special opening quotation on Wednesday (VX SOQ from search summary) | VX USD 1,000; VXM USD 100 per point | ext. 5 pm-8:30 am, reg. 8:30-3:00, ext. 3:00-4:00 CT; expiring VXM ends 8:00 am | AM print | 13,14 |
| CL / MCL | n/a | CL physical; MCL cash (both unverified) | 1,000 / 100 barrels | Sun 6 pm-Fri 5 pm ET (unverified) | Schwab permits no delivery: close or roll | 17 |
| GC / MGC | n/a | physical (unverified) | 100 / 10 troy oz | Sun 6 pm-Fri 5 pm ET (unverified) | close or roll; IBKR says some delivery possible (search summary) | 18 |
| Treasury future (ZN) | n/a | physical (unverified, E*Trade via search summary) | not found (tick USD 15.63, unverified) | not found | close or roll | none |

Notional at USD 25,000 / 100,000 / 500,000 accounts: one SPX/SPXW contract (about 650,000 at 6,500) exceeds all three; XSP or SPY (65,000) is 2.6x, 0.65x and 0.13x of equity. Whether margin permits it is SQ2's question. The 6,500 level is Cboe's illustration, not a current quote.

## Conflicts
- Cboe's XSP article argues XSP over SPY (self-reported, Cboe has a commercial interest). Broker/educational pages found in search say SPY has tighter absolute spreads (one snapshot about 0.02 vs 0.12-0.13 XSP and 0.20 SPXW; unverified, date and method unknown, out of scope for this question).
- Gold delivery: IBKR says IBLLC clients can take COMEX metals delivery; Schwab says it permits none (both from search summaries). Depends on broker. The cached IBKR page says to close futures options and futures before the last trading day to avoid delivery.
- Micro 10-Year: IBKR/Schwab's /10Y is a cash-settled yield future, not the physically delivered ZN price future. They are different instruments.

## Not found
- CME contract specs from an accessible origin: Schwab spec pages came back thin, tastytrade and ninjatrader URLs 404, E*Trade dropped the connection. ES/MES/CL/MCL/GC/MGC/ZN figures are mostly unverified.
- ZN multiplier and notional; current notional for commodity and Treasury contracts; SPY multiplier, exact hours; options on ES trading hours; micro ES options mechanics.
- Spec pages' collapsed sections (exercise style, settlement) were not captured by the fetcher.
- Staleness: SPX and VIX spec snapshots dated 2024-03, CFTC filing 2023, CME webinar 2020 (predates Micro WTI: says none exists), SPX and VIX fact sheets and XSP article undated.

## Blocked
- international.schwab.com (403), us.etrade.com (disconnect), www.tastytrade.com and ninjatrader.com guessed/listed URLs (404), www.schwab.com futures pages (thin). cmegroup.com not attempted (brief).
- No prompt-injection content. One search-tool summary ended with an odd remark about having run extra searches; ignored.

## Other sub-questions
- SQ2: IBKR runs expiration margin simulations and may liquidate (SQ1-10).

## Search log
| query | purpose | new sources |
|---|---|---|
| index options vs ETF options disadvantages SPX wider spreads AM settlement risk SPY better | disconfirm | about 8 useful |
| Schwab futures contract specs ES MES CL MCL GC MGC 10-year note... | search | about 8 |
| E-mini S&P 500 options exercise style European American... | search | about 5 (CFTC filing) |
| 10-year Treasury note, gold GC, micro gold futures... (broker domains) | search | 3 |
| Cboe VIX futures Mini VIX VXM multiplier... | search | 4 |

Budget used: 15 of 15.
