# SQ3: futures spreads, rolls, commissions (as of 2026-12-30)

## Answer
Fees are established; spreads mostly are not. Per unit of exposure, micro fees at IBKR are about 2.5 to 3.8 times full-size fees, so "micros cost the same" is false on fees. No current measured spread was verified for any micro, any grain, or VX/VXM. 0.03 VIX points a side is plausible only if VX is one tick (0.05) wide, which is not verified by a current measurement.

## Findings
- [E] IBKR exchange pass-throughs by product (SQ3-1 to 9).
- [E] VX tick 0.05 points; exchange spread trades in 0.01 (SQ3-10, 11). VXM moved to 0.01 ticks (SQ3-12).
- [O/C] Nearest VXM usually 1 tick (then 0.05) wide, March 2013, with disappearing quotes; the same page says about 3 ticks in August 2013 (SQ3-13). Old.
- [E] Pre-2016 average futures spreads in ticks: WTI 2.26, gold 1.32, cotton 3.63, heating oil 4.95, RBOB 6.05 (SQ3-14 to 17). Coffee 2.07 (SQ3-17 context only). Quoted averages; data period and exchange of each series not checked; do not treat as current top-of-book.
- [E] tastytrade: USD 1.00 standard / 0.75 micro commission per side plus 0.30 clearing, exchange, NFA (SQ3-18); index fees SPX 0.60, XSP 0.00/0.07, NDX 0.25 (SQ3-19, 20). Its page also shows ORF 0.02 and options clearing 0.10 per contract (cached, not itemised). XND not listed.
- IBKR commission 0.25 micro / 0.85 standard comes from the brief.

Derived (mine): IBKR all-in per side = commission + exchange + 0.01 regulatory.
- VX 2.37 = 0.0024 points; plus half of a 0.05 spread = 0.027 points.
- VXM 0.46 = 0.0046 points; plus half spread: 0.030 if 0.05 wide, 0.010 if 0.01 wide.
- Per unit of exposure (micro x10 vs full): MCL 8.60 vs 2.36 (3.6x); MGC 9.60 vs 2.51 (3.8x); MZC 7.60 vs 3.01 (2.5x); MES 6.10 vs 2.24 (2.7x). Assumes micro = 1/10 size.

## Table
Spreads are average quoted, ticks. Fees USD per contract per side. All fees IBKR, seen 2026-12-30; commission as in brief. "nf" = not found. Tick sizes not listed were not verified.

| product | contract | tick size and value | typical spread in ticks | exchange + regulatory | commission, broker | date of data | measured or assumed | ids |
|---|---|---|---|---|---|---|---|---|
| Crude | CL / MCL | nf | 2.26 (CL) / nf | 1.51 / 0.61 | 0.85 / 0.25 | pre-2016 | measured / - | 1,2,15 |
| Nat gas | NG / MNG (MHNG) | nf | nf | 1.61 / 0.71 | 0.85 / 0.25 | - | - | (cached NYMEX page) |
| Gold | GC / MGC | nf | 1.32 (GC, series "GOLD") / nf | 1.66 / 0.71 | 0.85 / 0.25 | pre-2016 | measured / - | 3,4,16 |
| Silver | SI / SIL | nf | nf | 1.66 / nf | 0.85 / 0.25 | - | - | 3 |
| Copper | HG / MHG | nf | nf | 1.66 / 0.71 | 0.85 / 0.25 | - | - | 3 |
| Platinum | PL | nf | nf | 1.66 | 0.85 | - | - | NYMEX page |
| Heating oil, gasoline | HO, RB | nf | 4.95, 6.05 | 1.51 | 0.85 | pre-2016 | measured | 1,17 |
| Grains, soy complex | ZC ZW ZS ZL ZM / MZC MZW MZS | nf | nf | 2.16 / 0.51 | 0.85 / 0.25 | - | - | 5,6 |
| Cattle, hogs | LE, HE | nf | nf | 2.11 | 0.85 | - | - | 7 |
| Sugar, coffee, cocoa, cotton | ICE | nf | coffee 2.07, cotton 3.63; sugar, cocoa nf | nf | 0.85 | pre-2016 | measured | 17 |
| Equity index | ES / MES | nf | nf | 1.39 / 0.36 | 0.85 / 0.25 | - | - | CME page |
| 10y note | ZN | nf | nf | 0.81 | 0.85 | - | - | CBOT page |
| VIX | VX / VXM | VX 0.05 = $50; VXM 0.01 | 1 assumed / 1 (2013) | 1.52 / 0.21 | 0.85 / 0.25 | fees 2026; spread 2013 | assumed | 8-13 |

tastytrade all-in per side = 1.30 (standard) or 1.05 (micro) + exchange + NFA; its exchange pass-throughs may differ from IBKR's.

## Conflicts
- VXM spread: 1 tick (March 2013) vs about 3 ticks (August 2013), same page.
- tastytrade futures commission: search snippets showed 0.85/1.25; the cached page dated 2026-12-17 shows 1.00/0.75. Use the cached page.

## Not found
- Current or effective spreads for any commodity micro, and MZC/MZW/MZS, MNG, MHG, SIL volumes (no average daily volume verified; usability of micros is open).
- Measured cost of a calendar-spread roll vs two outright trades. Only the VX spread tick (SQ3-11). CBOT/CFE spread fees not established; the CME page lists some non-member spread-order rates without a mapping I checked.
- Measured VX spread. A search summary attributes "0.05" to an AEA 2020 conference paper (unverified, units garbled).
- Schwab fees (page thin). Fourth broker not read. ICE softs exchange fees. XND fee. Cboe/Nasdaq exchange schedules not re-read.
- Challenge search: no study comparing micro and full-size spreads per notional.

## PDFs for the lead
- https://farmdoc.illinois.edu/assets/meetings/nccc134/conf_2012/pdf/confp04-12.pdf (corn bid-ask spreads)
- https://ageconsearch.umn.edu/record/285890/files/He_Serra_Garcia_NCCC-134_2018.pdf (corn spreads from depth data)
- https://aeaweb.org/conference/2020/preliminary/paper/BNtnQeRe (VX spread claim)
- https://cdn.cboe.com/resources/vix_options/VIX_fact_sheet.pdf (host may be blocked)

## Blocked
- cmegroup.com (micro agricultural article: connection closed).
- www.schwab.com (two pages returned thin text).
- 404, not blocks: investors.interactivebrokers.com CFE.php; a qoppac.blogspot.com URL that I guessed rather than found, so ignore it.

## Search log
| query | type | new useful sources |
|---|---|---|
| commodity futures bid-ask spread ticks study | search | 3 (PDFs, abstract) |
| micro futures wider spread than full-size | disconfirm | 0 |
| VIX futures bid-ask spread measured VXM | search | 1 (AEA, unverified) |
| tastytrade commissions and fees | search | 2 |
| CFTC staff paper bid-ask spreads | search | 0 |
| mini VIX VXM spread wider than VX | disconfirm | 2 |
| arxiv effective spread in ticks | search | 1 |
| MCL vs CL, micro grain spread and volume | disconfirm | 0 |
| VIX futures roll cost, CFE fee | search | 2 |

Budget: 16 counted calls against 15 (one over), plus the quote check (20/20 ok).
