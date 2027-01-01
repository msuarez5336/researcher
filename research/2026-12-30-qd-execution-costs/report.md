# Execution and transaction costs: what trading really costs at this size

*Research run `research/2026-12-30-qd-execution-costs/` · as of 2026-12-30 · tier: STANDARD · run R16 of the quant derivatives set. Evidence, not advice to trade.*

**Tags:** [E] measured, [O] opinion. ✓ checked by an independent verifier · • quote matched to the source only · ~ not verified. **Own calculation** means computed here; the scripts are in `calc/`.
**Terms:** *Quoted spread* is the full gap between bid and ask. *Trading at once* pays half of it on each trade. A *volatility point* is one point of implied volatility. *Vega* is what one contract gains or loses for one such point.

## Answer
**Don't buy data for either candidate yet.**

| Candidate | Verdict | Estimated cost | Break-even cost |
|---|---|---|---|
| 1. Short S&P 500, long Nasdaq-100 volatility | **Can't tell.** It can no longer match the stock and T-bill mix, but it may still add something to a portfolio. The missing piece is the QQQ or XND spread, which you can look up for free. | 0.11–0.16 points a month in normal conditions; 0.24–0.41 at the spreads seen since mid-November 2026 | 0.03 points a month to match the mix; 0.23 for its alpha to stay statistically significant; 0.75 for any alpha at all |
| 2. Commodity carry | **Can't tell.** Costs stay below the break-even at every size, but take about two-thirds of the return at USD 25,000. The return itself isn't statistically significant, and more data on the same years won't settle that. | 3.0%, 2.6% and 1.2% of capital a year at USD 25,000, 100,000 and 500,000 | 4.6% a year |

**The cost model to use:** charge 37% of the quoted spread on every option trade, plus fees. Test every strategy again at 50%, and with spreads seven times normal in a crash. For futures, charge half a tick plus fees in liquid contracts.

**The order tactic to use:** start with a limit order at the midpoint, then move to the market price if it doesn't fill. Enter multi-leg trades as one order.

## Top findings
1. **SPY options are cheap to trade in calm markets and several times dearer in stress.** Near-the-money options about a month out were quoted a median 5 cents wide (0.06 volatility points) from August 2023 to August 2026. That rose to 0.47 points in early April 2025, and to about 0.19 points since mid-November 2026. [E] (own calculation, [DoltHub quotes](https://www.dolthub.com/repositories/post-no-preference/options)) ✓
2. **Fees alone end candidate 1's tie with the mix.** Commissions of about USD 0.70 a contract cost 0.035 points for a monthly round trip, more than the 0.03 that ends the tie. [E] (own calculation) ✓
3. **A midpoint order saves money, but it isn't free.** Customers buying same-day S&P 500 calls who tried the midpoint for one second, then traded at once, paid 21–28% of the quoted spread, against 50% for trading at once. The midpoint order filled 50–62% of the time. [E] ([SEC working paper](https://www.sec.gov/files/dera-hope-reasonable-prc-2503.pdf)) ✓
4. **Micro grain futures barely trade.** In the holiday week of 21–29 December 2026 they changed hands in only 9–17% of the minutes of the main session, about 70–280 contracts a session. Micro crude oil and micro gold traded every minute, with spreads of about one tick. [E] (own calculation, Yahoo one-minute prices) ✓
5. **Micros cost more per unit of exposure.** At Interactive Brokers, fees on micro crude oil are about 3.6 times those on the full-size contract per barrel. [E] ([commissions](https://www.interactivebrokers.com/en/pricing/commissions-futures.php), [NYMEX fees](https://investors.interactivebrokers.com/en/accounts/fees/NYMEX.php)) ✓

## Main table
Round trip means buying and selling one contract at once: one full quoted spread plus two fees. "Fee" is commission plus exchange and regulatory fees for one trade.

| Product | Moneyness and maturity | Quoted spread | Effective spread | Fee per contract | Round-trip cost per contract | Date of data |
|---|---|---|---|---|---|---|
| **SPY options** | Near the money, 25–40 days | 5 cents, 0.06 points, 0.5% of price (measured, end of day) ✓ | not found | about 0.70 (0.65 plus an assumed 0.05) | about USD 6 | Aug 2023 to Aug 2026 |
| SPY options, recent | Same | 15 cents, 0.19 points (measured, end of day) ✓ | not found | same | about USD 16 | 16 Nov to 28 Dec 2026 |
| SPY options, stress | Same | 27 cents, 0.47 points (measured, end of day) ✓ | not found | same | about USD 28 | 2–11 Apr 2025 |
| SPY options, short | Near the money, 1–14 days | 4 cents, 0.08 points (measured, end of day) • | not found | same | about USD 5 | Aug 2023 to Aug 2026 |
| QQQ options | Delta 0.10–0.30, same day to a month | 1–4 cents for SPY, QQQ and IWM together ([vendor](https://flashalpha.com/articles/what-fills-do-to-an-options-backtest-mid-halfway-bid-ask-study), self-reported) ✓ | not found | same | about USD 2 to 5 | 2018–2026 |
| QQQ options | Near the money, 30 days | **not found** | not found | same | not found | |
| XSP options | Unknown | 12–13 cents (one broker snapshot) ~ | not found | 0.65 plus 0.00 to 0.07 • | about USD 14 ~ | May 2025 |
| XND options | Near the money, 30 days | **not found** | not found | 0.65 plus 0.00 customer exchange fee • | not found | |
| SPX options | At the money, 10–30 days | 0.28–0.30 points (measured, end of day) • | not found | 0.65 plus 0.45 • | about USD 250 | 1996 to Aug 2025, all years pooled |
| SPXW same-day calls | Under USD 3, quoted 10 cents wide | 10 cents (measured) ✓ | 4–6 cents with a midpoint order first ✓ | same as SPX | not calculated | Jul 2020 to Sep 2023 |
| Apple options | Near the money, 25–40 days | 20 cents, 0.66 points (measured, end of day) ✓ | not found | about 0.70 | about USD 21 | Aug 2023 to Aug 2026 |
| S&P 500 futures (ES / MES) | Front month | not found | 1.0 / 0.9 ticks (estimated) ✓ for ES | 2.24 / 0.61 • | USD 17 / 2.5 | 21–29 Dec 2026 |
| 10-year Treasury futures (ZN) | Front month | not found | 1.2 ticks (estimated) ✓ | not found | not found | same |
| Crude oil (CL / MCL) | Front month | 2.3 ticks, before 2016 • | 0.7 / 1.1 ticks (estimated) ✓ | 2.36 / 0.86 ✓ | USD 15 / 2.8 | same |
| Gold (GC / MGC) | Front month | 1.3 ticks, before 2016 • | not usable / 1.3 ticks (estimated) ✓ | 2.51 / 0.96 • | USD 15 / 3.2 | same |
| Corn (ZC / MZC) | Front month | about 1 tick, 2018 study • | 1.2 ticks / not usable | 3.01 / 0.76 • | USD 21 / 6.5 with an assumed two-tick spread | same |
| VIX futures (VX) | Front months | 0.05 points typical, data to 2018 • | not found | 2.37 ✓ | USD 55 | fees Dec 2026 |

"Estimated" futures spreads come from a published estimator run on one-minute prices, not from bid and ask quotes. Where the estimate is below one tick, the cost uses one tick.

## Candidate 1: short S&P 500, long Nasdaq-100 volatility
**Verdict: can't tell.** SPY's spread is measured at the end of the day. Every total below includes 0.035 points of assumed fees (USD 0.70 a contract). No measured spread for near-the-money QQQ, XND or XSP options was found, so QQQ is **assumed** to be as wide as SPY in volatility points.

| Case | Points a month | USD a month per SPY straddle | Alpha left (t-value) |
|---|---|---|---|
| Before costs | 0 | 0 (earns about 118) | 0.75 (2.9) |
| Normal spreads, patient orders | 0.11 ✓ | 18 | 0.64 (2.5) |
| Normal spreads, trading at once | 0.16 ✓ | 27 | 0.59 (2.3) |
| QQQ twice as wide as SPY | 0.23 | 38 | 0.52 (2.0) |
| Nov–Dec 2026 spreads, patient orders | 0.24 | 41 | 0.51 (2.0) |
| Nov–Dec 2026 spreads, trading at once | 0.41 ✓ | 69 | 0.34 (1.3) |
| April 2025 spreads, trading at once | 0.98 | 164 | −0.23 (−0.9) |
| XSP and XND, held to cash settlement | 0.18 ~ | 30 | 0.57 (2.2) |

- **It no longer ties with the mix.** Even the cheapest case modelled costs about 0.05 points. In normal conditions its Sharpe ratio falls from 0.96 to about 0.74–0.81, against 0.92 for the mix. [E] ✓ for the threshold
- **Some alpha survives in calm markets.** But R09 picked this pair after looking at more than a dozen trades, so a t-value of 2.3 is weak evidence. [O]
- **The bad cases cluster.** Spreads widen in the same months that short volatility loses. [O]
- **One order can't cover both sides.** A Cboe complex order covers one underlying. The type that pairs related indexes can still only be executed on the trading floor. [E] ([Cboe rule text](https://www.sec.gov/files/rules/sro/cboe/2019/34-87015-ex5.pdf), [2021 filing](https://www.sec.gov/rules/sro/cboe/2021/34-91431-ex5.pdf), [current rulebook](https://cdn.cboe.com/resources/regulation/rule_book/C1_Exchange_Rule_Book.pdf)) ✓
- **Not included:** daily hedging with shares, margin interest, and the gap between one straddle and the index-level variance R09 measured.

**What to look up in your broker.** Between about 11:00 and 15:00 New York time, on two or three ordinary days, note the bid and ask of these eight options. Choose the expiry closest to 30 days and the strike closest to the current price.

| Product | Options |
|---|---|
| QQQ | call and put |
| SPY | call and put |
| XND | call and put |
| XSP | call and put |

Then apply this rule:
- **QQQ about 10 cents wide or less, with SPY near 5 cents:** the alpha survives costs on paper, with fees included. Buying ORATS' option history (USD 599 once) to test it becomes reasonable. ✓
- **QQQ wider than that, or SPY still near 15 cents:** costs rule it out.

## Candidate 2: commodity carry
**Verdict: can't tell, so don't buy data for it.** The break-even is 4.6% a year. Costs take about two-thirds of that at USD 25,000, over half at USD 100,000 and a quarter at USD 500,000. If spreads are double my estimate, costs do rule it out at USD 25,000.

| Account | Markets that fit | Cost a year | With spreads doubled | Left of 4.6% | Norgate data a year |
|---|---|---|---|---|---|
| USD 25,000 | 7 | 3.0% (USD 760) ✓ | 5.1% ✓ | 1.5% | 1.1% |
| USD 100,000 | 10 | 2.6% (USD 2,560) ✓ | 4.3% ✓ | 2.0% | 0.3% |
| USD 500,000 | 16 | 1.2% (USD 6,150) ✓ | 2.0% ✓ | 3.3% | 0.1% |

- **What's measured and what's assumed.** Fees are current. Spreads are estimated from one holiday week, with a minimum of one tick. Assumed: a two-tick spread in micro grains, roll dates, and positions worth twice the capital. Turnover comes from the published study.
- **A slower signal helps a little.** With a 12-month signal the costs are 2.3%, 1.9% and 0.9%. [E] (own calculation) ~
- **Small accounts are pushed into the worst contracts.** Five of the seven markets that fit USD 25,000 are the thinly traded micro grains and oilseeds. [E] (own calculation)
- **Fewer markets means less diversification.** The 4.6% comes from R10's full set of markets. A 7-market version may earn something quite different. [O]
- **Large traders pay far less.** The published study's Sharpe ratio fell only from 0.60 to 0.58 after one half-spread of costs. [E] ([Koijen et al.](https://research-api.cbs.dk/ws/files/57294842/lasse_heje_pedersen_et_al_carry_acceptedmanuscript.pdf)) ✓
- **Why not buy data even at USD 500,000?** What's left has a Sharpe ratio of about 0.20. R10 found the return since 2010 isn't statistically significant even before costs (t 1.1). More data on the same years can't settle that. [O]

## The earlier assumptions
| Run | Assumption | Result |
|---|---|---|
| R08 | One-month S&P 500 option selling costs about 0.2% of notional a year | **Holds, and is cautious for SPY in normal times.** It pays half of a 0.29-point spread once a month, on one option per unit of notional ✓. A straddle costs twice as much. SPY's normal spread gives about 0.04%, and the recent one 0.13%. Closing early doubles each figure. |
| R09 | VIX futures cost 0.03 points a side | **Holds.** Half of a 0.05-point spread plus fees is 0.027 ✓. The 0.05 was the typical closing spread in data to 2018 ([Van Tassel](https://aeaweb.org/conference/2020/preliminary/paper/BNtnQeRe)) •. No current measurement was found, and stress will be worse. |
| R02 | XSP is the better default than SPY for small orders | **Not supported on cost.** The only XSP figure is 12–13 cents, against about 2 for SPY in the same snapshot ~. XSP still avoids early assignment and share delivery, and it needs no closing trade. The gap is a few dollars a contract, so use SPY for trades you'll close early, and XSP for short options held to expiry. [O] |

## Order tactics
| Tactic | Measured effect | Setup |
|---|---|---|
| Midpoint limit, then trade at once | Pays 21–28% of the quoted spread instead of 50% ✓ (up to 31% when selling calls) | Customers buying same-day S&P 500 calls, Jul 2020 to Sep 2023 |
| [Price-improvement auction](https://faculty.haas.berkeley.edu/hender/Option_Auctions.pdf) | Pays 19% of the quoted spread per trade, against 37% in continuous trading ✓ | Single options on S&P 500 stocks, Aug–Dec 2020 |
| [Choice of broker](https://www.sec.gov/comments/4-887/4887-753447-2321514.pdf) | Best and worst broker differed by about 44% of the quoted spread per trade ✓ | About 7,000 market and marketable limit orders at six brokers, Mar–Jun 2024 |
| Vertical spread as one order | Saves up to 83% of costs, as cited by the SEC study • | Li, Musto and Pearson 2023 |
| [Avoiding the open and close](https://topcat.aeaweb.org/conference/2024/program/paper/DFs2GZND) | Spreads are wider then; size not found • | S&P 500 options |

- **"Working a limit order at mid is free money" is wrong.** Unfilled orders cost more than trading at once, because the price tends to move away. [E] ✓
- **Your older rule is a little kind.** Filling at the midpoint plus 20% of the spread fits patient or auction fills. For ordinary fills, 37% is better supported, though it was measured on stock options. [O]
- **None of this was measured on 30-day options.** Treat the percentages as the best available stand-in.

## Where sources disagree
| Question | Position A | Position B | When each holds |
|---|---|---|---|
| How wide are one-month S&P 500 options? | 0.28–0.30 points (SPX, 1996–2025) • | 0.06 points (SPY, normal times) ✓ | A pools three decades and uses SPX's larger price steps. B is SPY, which quotes in cents. |
| Is XSP expensive? | 12–13 cents wide ~ | Fills within a cent of the midpoint, says one forum user • | Quoted width and fill quality are different things. Neither is systematic. |
| Are costs in liquid options negligible? | Yes, at about 0.5% of price in calm markets ✓ | A vendor's option-selling test went from a Sharpe ratio of 0.10 at the midpoint to −0.37 after the spread plus a cent • | Small costs still decide thin edges. |

## Outdated or superseded material
- **Futures spreads from before 2016** (crude oil, heating oil, gasoline) are shown for reference only.
- **Option studies from 1996 to 2002** overstate today's costs in calm markets.

## Method and limitations
- Three researchers, three verification batches (15 claims, 7 supported, 8 partly supported and since corrected, none contradicted). Verifiers recomputed the calculations from raw data.
- **Option quotes are end-of-day.** Spreads can widen at the close, so trading-hours costs may be lower. The sample is quarterly windows of up to eight days, not every day.
- **The jump since mid-November 2026 is unexplained.** Volatility in December was about normal, yet 19% of SPY quotes were over 50 cents wide, against 2% before. That may be poor quotes at the close rather than real trading costs, so give it less weight.
- **Futures spreads come from one holiday week.** Normal weeks are probably a little cheaper.
- **Small orders only.** No market-impact measurement was found for 10 to 20 contracts.
- **Fees** are for Interactive Brokers, plus some from tastytrade. Schwab's pages couldn't be read, and a fourth broker wasn't checked.
- **Blocked:** Cboe's delayed quotes (403 at the old address and the new one), nasdaq.com, cmegroup.com, Schwab, optionsanalysissuite.com, and Yahoo's option chains. This is why QQQ, XSP and XND spreads are missing.

## Open questions
- How wide are 30-day QQQ, XND and XSP options in trading hours? Your broker lookup answers this.
- Does a calendar-spread order make futures rolls cheaper than two separate trades? No measurement was found.
- What do 30-day option trades really pay, compared with the quoted spread?
