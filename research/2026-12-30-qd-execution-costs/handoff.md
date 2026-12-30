# Handoff: R16 execution and transaction costs (2026-12-30)

## Decision answer
Cost model: 37% of the quoted spread per option trade plus about USD 0.70 a contract; stress test at 50%, and with spreads seven times normal in a crash. Futures: half a tick plus fees a side in liquid contracts.
Tactic: limit at the midpoint first, then trade at the market price; multi-leg trades as one order.
Buy no data yet. Verdict for both candidates: can't tell. The S&P 500 against Nasdaq-100 volatility pair waits for a free broker lookup of QQQ spreads. Commodity carry costs less than its break-even, but its return isn't significant and more data on the same years won't settle that.

## Findings
1. SPY options, delta 0.4 to 0.6, 25 to 40 days, end-of-day quoted spread: median 0.06 volatility points (5 cents), August 2023 to August 2026; 0.47 in early April 2025; 0.19 from 16 November to 28 December 2026 (unexplained, possibly poor closing quotes). Verified. LEAD-1, LEAD-2, LEAD-4
2. Nasdaq pair, monthly round trip: 0.11 to 0.16 points at normal spreads, 0.41 at recent ones, ASSUMING QQQ is as wide as SPY. Break-evens: 0.03 to match the mix, 0.23 for alpha to keep t = 2. Fees alone are 0.035. Verified. LEAD-5, LEAD-6
3. Commodity carry, one-month signal, twice capital: 3.0%, 2.6%, 1.2% of capital a year at USD 25,000, 100,000, 500,000, against 4.6% before costs. Only 7, 10 and 16 of 21 markets fit. Assumes rolls, micro grain spreads and published turnover; other spreads are estimates from one holiday week. Verified as arithmetic. LEAD-17 to LEAD-19
4. Midpoint order with a one-second fallback pays 21 to 28% of the quoted spread, against 50% at once (customers buying same-day SPXW calls, 2020 to 2023). Verified. SQ2-1 to SQ2-3
5. Micro grain futures traded in 9 to 17% of main-session minutes, 21 to 29 December 2026 (holiday week); micro crude and gold in every minute, about one tick wide. Verified. LEAD-12, LEAD-13, LEAD-15, LEAD-16

## Assumed from other runs
- The pair's 0.75 points a month of alpha and its t-value of 2.9 (R09). If the alpha is smaller on real straddles, every break-even falls.
- Commodity carry's 4.6% a year before costs since 2010 (R10). It comes from the full market set, not the 7 to 16 markets that fit smaller accounts.
- ORATS and Norgate prices (R03).
- Backtest design, including correction for picking the pair after the fact (R15).

## Earlier assumptions checked
- R08, 0.2% of notional a year for one-month selling: holds, cautious for SPY.
- R09, VIX futures 0.03 points a side: holds at a 0.05-point spread (0.027). Spread data end in 2018.
- R02, XSP over SPY for small orders: not supported on cost. XSP still avoids assignment and a closing trade.

## Open questions
- Spreads of 30-day at-the-money QQQ, XND and XSP options in trading hours (broker lookup; list in report.md).
- Cost of a calendar-spread roll against two outright trades.
- Effective spreads on 30-day options.

## Terms
- Quoted spread: ask minus bid. Effective spread: twice the gap between the trade price and the midpoint.
- Share of the spread paid: cost of one trade against the midpoint, divided by the full quoted spread. Trading at once pays 50%.
- Volatility points: spread in dollars divided by vega.
- Trading at once: a marketable order.
- Break-even cost: the cost at which a strategy loses the property named.
