# Handoff: R02 market structure (2026-12-29)

## Decision answer
All mainstream US-listed index options and futures are open to this trader; contract size is the main limit.
Default to XSP for options and micro contracts for futures, in a margin account.

## Findings
1. Notional at S&P 500 7,418.97 (2026-12-28): SPX 742,000; ES 371,000; XSP 74,000; MES 37,000. Verified. LEAD-1 to LEAD-3, SQ1-2
2. SPX, SPXW and XSP are European and cash-settled; SPY is American and delivers shares. AM-settled SPX stops trading the
   day before settlement; Cboe's FAQ changes that from 2027-01-25. Verified. SQ1-1, SQ1-3, LEAD-29
3. Short uncovered index option: premium + 15% of index value less the out-of-the-money amount (20% equity), with a 10% floor. Spreads: at
   most the maximum loss. Cash-secured put: full strike. Verified. SQ2-1, SQ2-2, SQ2-4, SQ2-6
4. Long ES: about 28,359 overnight, 993 to 1,418 intraday; long MES 2,836. Portfolio margin from 110,000 (IBKR) or 125,000
   (tastytrade), and it can exceed Regulation T. Verified. SQ2-9, SQ2-10, SQ2-15, SQ2-16, LEAD-11, LEAD-13
5. SPXW same-day at-the-money spread at its one-tick minimum 0.5% of the time in July 2020, 64.7% in July 2023; cause not shown. Verified. LEAD-18, LEAD-19

## Assumed from other runs
- XSP costs are acceptable for small orders (R16). If not, SPY becomes the default despite assignment.
- Capital held is well above the margin requirement (R18). If margin itself is the budget, the account table is too generous.

## Open questions
- XSP against SPY cost; CME margin method; broker portfolio-margin figure for a spread; same-day option costs after 2023.

## Terms
- Notional: the full value a contract controls.
- AM or PM settlement: the final value is set from opening or closing prices.
- Regulation T margin: fixed formulas per position. Portfolio margin: worst modelled loss for the whole portfolio.
- Overnight and intraday margin: the deposit to hold a future past the close, and the lower one while the session is open.
- One tick: the smallest price step, 0.05 for SPXW options priced under 3.
