# Which listed derivatives a US retail trader can actually trade

*Research run `research/2026-12-29-qd-market-structure/` (set run R02) · as of 2026-12-29 · tier: STANDARD*

**Tags:** [E] measured or documented, [O] opinion. ✓ independently verified, • quote matched to the source only,
~ unverified. "Calculated" means worked out here from the cited inputs.

## Answer
Every mainstream US-listed index option and future is open to this trader. **Contract size, not permission,
is the main limit.** With the S&P 500 at 7,419:

| Account | Workable | Not workable |
|---|---|---|
| USD 25,000 | XSP or SPY spreads with a fixed maximum loss; one or two micro futures | Cash-secured XSP puts (about USD 70,000 each); full-size ES; portfolio margin |
| USD 100,000 | One cash-secured XSP put; several micros; small uncovered XSP positions on Regulation T margin | ES held overnight (one contract is 3.7 times the account); uncovered SPX; portfolio margin at the two brokers checked |
| USD 500,000 | Portfolio margin; one ES (0.74 times the account); SPX spreads; about seven cash-secured XSP puts | A cash-secured SPX put near the current level (about USD 740,000) |

"Not workable" combines rules with a judgment [O] about exposure. Brokers would allow some of these positions.

**Starting point [O]:** XSP for options and micro contracts for futures, in a margin account.

## Top findings
1. **One contract is large.** At 7,418.97, SPX controls about USD 742,000, ES 371,000, XSP 74,000 and MES 37,000.
   [E] ([index level](https://fred.stlouisfed.org/series/SP500), [multipliers](https://www.ninjatrader.com/futures/futures-contracts/micro-vs-mini-futures-comparison/)) ✓
2. **XSP removes early assignment and share delivery; SPY does not.** SPX, SPXW and XSP are European-style and
   settle in cash. SPY options are American-style and deliver shares. [E] ([Cboe](https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf)) ✓
3. **Margin is far smaller than the risk.** A long ES position needs about USD 28,359 overnight but only USD 993
   to 1,418 intraday, for the same USD 371,000 exposure. [E] ([TradeStation](https://www.tradestation.com/pricing/futures-margin-requirements/),
   [Webull](https://www.webull.com/futures-margin-rates)) ✓
4. **Portfolio margin starts at USD 110,000 (Interactive Brokers) or 125,000 (tastytrade), and it doesn't always
   lower the requirement.** Interactive Brokers says it can exceed Regulation T for riskier portfolios. [E]
   ([IBKR](https://www.interactivebrokers.com/en/trading/marginRequirements/marginPortfolio.php),
   [tastytrade](https://tastytrade.com/learn/accounts/account-resources/portfolio-margin-risks/)) ✓
5. **Spreads on same-day S&P 500 options narrowed between 2020 and 2023.** Whether growth in same-day trading
   caused that is not shown, and costs still matter (see "Same-day options"). [E] ([SEC staff paper](https://www.sec.gov/files/dera-hope-reasonable-prc-2503.pdf)) ✓
6. **Hours are about to change.** Cboe says that from 2027-01-25, AM-settled SPX and VIX options will trade into the
   morning they expire. [E] ([Cboe FAQ](https://www.cboe.com/document/tech-spec/content/technical-specifications/cboe-options-exchange-245-faq/general-questions)) ✓

## The contracts
Notional uses the S&P 500 at 7,418.97 and crude at USD 86.64 (spot, 2026-12-22). Futures margin is TradeStation's
overnight initial figure for a long position, seen 2026-12-29. Hours are Eastern Time.

| Contract | Exercise and settlement | Multiplier and notional | Trading hours | Margin regime | Main constraint |
|---|---|---|---|---|---|
| SPX | European, cash, AM | $100; 742,000 | 9:30–4:15, late session to 5:00, overnight 8:15 pm–9:25 am | Options | Size; trading stops the day before settlement until 2027-01-25 |
| SPXW | European, cash, PM | $100; 742,000 | As SPX; expiring series stop at 4:00 pm | Options | Size |
| XSP | European, cash, PM | $100 × one-tenth of the index; 74,000 | As SPX; expiring series stop at 4:00 pm | Options | Liquidity against SPY not measured here (R16) |
| SPY | American, ETF shares | about 74,000 | Regular session, plus 7:30–9:25 am at Cboe since October 2026 | Options | Early assignment, especially near ex-dividend dates |
| Options on ES and MES | American and European series exist; exercise gives a future | $50 and $5 per point | not found | Futures | Check the style of each series |
| ES | Cash | $50; 371,000 | Sun 6 pm–Fri 5 pm | Futures: 28,359 | Size |
| MES | Cash ~ | $5; 37,000 | As ES ~ | Futures: 2,836 | Still 1.5 times a USD 25,000 account |
| VIX options | European, cash, AM | $100 | 9:30–4:15, late session to 5:00, overnight 8:15 pm–9:25 am | Options | Trading stops the day before settlement until 2027-01-25 |
| VX, Mini VXM | Cash | $1,000 and $100 per point | Nearly 24 hours on weekdays | Futures: 8,723 and 872 | Large jumps in stress |
| Crude oil CL, micro MCL | CL delivers oil; MCL is cash | 1,000 and 100 barrels; 86,600 and 8,700 | Sun 6 pm–Fri 5 pm | Futures: 8,283 and 831 | Close or roll CL before notice |
| Gold GC, micro MGC, 1OZ | GC delivers; micros ~ | 100, 10 and 1 oz; notional not found | Sun 6 pm–Fri 5 pm | Futures: 23,976, 2,505 and 239 | Close or roll before notice |
| 10-year Treasury ZN | Delivers notes ~ | $100,000 face value | not found | Futures: 2,063 | Close or roll before notice |

Sources: [SPX fact sheet](https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf),
[SPX](https://www.cboe.com/tradable_products/sp_500/spx_options/specifications/),
[XSP](https://www.cboe.com/tradable_products/sp_500/mini_spx_options/specifications/) and
[VIX](https://www.cboe.com/tradable_products/vix/vix_options/specifications/) specifications,
[VX options paper](https://cdn.cboe.com/resources/membership/Options_on_VX_Futures_Whitepaper.pdf),
[Mini VIX](https://cdn.cboe.com/resources/futures/VXM_Contract_Specifications.pdf), NinjaTrader
([ES](https://ninjatrader.com/futures/futures-contracts/index/e-mini-s-p-500/),
[crude](https://ninjatrader.com/futures/futures-contracts/energy/crude-oil/),
[gold](https://ninjatrader.com/futures/futures-contracts/metals/gold/)),
[AMP](https://www.ampfutures.com/trading-info/contract-specifications),
[TradeStation](https://www.tradestation.com/pricing/futures-margin-requirements/). CME's own site refused requests.

**Settlement traps**
- **AM settlement.** Standard SPX and VIX options currently stop trading the business day before their settlement
  value is set, so a position can't be closed against an overnight move. [E] ✓ Cboe's FAQ gives 2027-01-25 for the
  change; a [Cboe post of 2026-11-09](https://www.cboe.com/insights/posts/cboe-introduces-am-settled-weekly-options-on-the-s-p-500-index/)
  still said the date was to be determined. Confirm it with the broker.
- **Automatic exercise.** Options one cent in the money are exercised by default. [E]
  ([OIC](https://www.optionseducation.org/referencelibrary/faq/options-exercise)) •
- **Broker action.** Interactive Brokers may restrict or liquidate a position if settling it would breach margin. [E]
  ([IBKR](https://www.interactivebrokers.com/en/trading/delivery-exercise-actions.php)) • NinjaTrader closes deliverable
  futures before first notice date. [E] ([NinjaTrader](https://ninjatrader.com/futures/futures-contracts/metals/gold/)) •

**Are index options always better than ETF options?** No. They win on assignment, delivery and certainty of
settlement. SPX is ten times the size, AM settlement adds a gap, and XSP's trading costs against SPY's are unmeasured
here. Cboe's case for XSP is self-interested.

## Capital needed
**The rules** (exchange minimums; brokers can ask for more)
- **Cash account:** a short put needs cash equal to the full strike price, or an equivalent. [E] ([Cboe](https://www.cboe.com/us/options/strategy_based_margin)) ✓
- **Margin account, uncovered short option:** the premium, plus 15% of the index value (20% for stocks and ETFs in the
  general rule), less any out-of-the-money amount. The floor is the premium plus 10% of the index value for calls, or
  10% of the strike for puts. [E] ([Cboe](https://www.cboe.com/us/options/strategy_based_margin)) ✓
- **Spreads:** no more than the maximum possible loss. [E] ([FINRA 4210](https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210)) ✓
- **Portfolio margin:** the worst loss across a set of price and volatility moves. Interactive Brokers uses −8% to +6%
  for broad indices, with volatility up or down 75%. [E] ([IBKR](https://www.interactivebrokers.com/en/trading/marginRequirements/marginPortfolio.php)) •

**Worked example, one XSP contract, 30 days (calculated).** XSP at 741.90, all options priced at 15.43% volatility (the
VIX on 2026-12-28), no interest or dividends. Real premiums and broker figures will differ. Figures are your own
money tied up, after the premium received. The model is in `notes/margin_calc.py`.

| Position | Cash account | Margin account | Portfolio margin (modelled) |
|---|---|---|---|
| Short 705 put | about 70,300 | about 7,440 | about 3,580 |
| 705/690 put spread | about 1,370 | about 1,370 | about 1,440 |
| 690/705/780/795 iron condor | not checked | about 1,240 | about 1,290 |
| Short 705 put and 780 call | not found | about 7,440 | about 3,450 |
| One long ES future | n/a | 28,359 (futures margin) | not available at IBKR |

- SPX figures are ten times larger.
- **What the margin figure hides:** if the index is 20% lower at expiry, the short 705 put loses about USD 10,950. That is
  about 1.5 times the margin-account figure and three times the portfolio-margin figure (calculated).
- Portfolio margin helps uncovered positions here and does nothing for spreads.

**Margin can rise while you hold the position**
- It can increase when price, volatility or concentration changes, without a new trade. [E] ([tastytrade](https://tastytrade.com/learn/accounts/account-resources/portfolio-margin-risks/)) •
- Webull may raise futures margin temporarily without notice. [E] ([Webull](https://www.webull.com/futures-margin-rates)) •
- Cleared-market margin rose significantly in March 2020 (older evidence). [E] ([BIS](https://www.bis.org/bcbs/publ/d537.pdf)) •

**Day trading.** The USD 25,000 pattern-day-trader rule was replaced on 2026-06-04, with brokers allowed until
2027-10-20 to switch. Brokers may calculate intraday margin once a day instead of monitoring in real time. [E]
([FINRA 26-10](https://www.finra.org/rules-guidance/notices/26-10)) ✓ Ask the broker which system it runs today.

## How the options market works now
- **Venues.** Cboe counted 20 options exchanges run by six operators in October 2026. [E]
  ([Cboe](https://www.cboe.com/insights/posts/state-of-the-options-industry-q-3-2026-volume-growth-concentrated-in-index-and-etf-options)) ✓
- **Who takes your order.** Brokers sell many retail orders to trading firms called wholesalers. A study of August to December 2020
  puts those orders at about 48% of listed option volume. Its auctions improved prices by 67% of the
  quoted half-spread, but most had no real competition. [E] ([study](https://faculty.haas.berkeley.edu/hender/Option_Auctions.pdf)) ✓ Old data.
- **New expiries.** Since 2026-01-26, Cboe lists Monday and Wednesday expiries on some stocks and ETFs. [E]
  ([Cboe](https://www.cboe.com/notices/content/?id=58202)) •
- **Longer hours.** Since 2026-10-19, Cboe opens options on 24 stocks and five ETFs, SPY included, from 7:30 to 9:25 am. The 4:00
  to 4:15 pm session mainly adds stocks. Only limit orders are accepted, according to one news report. [E]
  ([Finance Magnates](https://www.financemagnates.com/institutional-forex/cboe-and-nyse-roll-out-pre-market-trading-for-key-stock-options/)) ✓
- **Pending.** The SEC held a roundtable on options market structure in April 2026. No formal proposal on option price
  increments turned up in one search. ~

**Fees per contract (seen 2026-12-29)**

| Fee | Amount | Status |
|---|---|---|
| Interactive Brokers | 0.65 (Lite); 0.25 to 0.65 by premium (Pro, up to 10,000 a month) | • ([source](https://www.interactivebrokers.com/en/pricing/commissions-options.php)) |
| tastytrade, stocks and ETFs | 1.00 to open (maximum 10 per leg), 0 to close | • ([source](https://tastytrade.com/pricing/)) |
| Cboe fee on SPX and SPXW | 0.36 below a 1.00 premium, 0.45 from 1.00, before surcharges | • column reading inferred ([source](https://cdn.cboe.com/resources/membership/Cboe_FeeSchedule.pdf)) |
| Clearing (OCC) | 0.025; waived for December 2026 only | • ([source](https://public-inspection.federalregister.gov/2026-23547.pdf)) |
| Options regulatory fee | Since 2026-07-01 Cboe charges it only on trades on its own exchanges; rate not found | • ([source](https://cdn.cboe.com/resources/regulation/circulars/regulatory/RC26-009-New-Methodology-for-Assessment-and-Collection-of-the-Options-Regulatory-Fee.pdf)) |

### Same-day options
- **Volume.** A record 24.2 million contracts a day in Q3 2026. Cboe calls that about 36% of all option volume, but its own total of
  70.6 million implies about 34%. [E] ([Cboe](https://www.cboe.com/insights/posts/state-of-the-options-industry-q-3-2026-volume-growth-concentrated-in-index-and-etf-options)) ✓
- **Spreads.** For at-the-money SPXW options around 1 pm, the spread was at its one-tick minimum 0.5% of the time in July 2020
  and 64.7% in July 2023. [E] ([SEC staff paper](https://www.sec.gov/files/dera-hope-reasonable-prc-2503.pdf)) ✓
- **Order type matters.** The same paper finds large savings from limit orders that wait in the book instead of trading at once. [E] •
- **Losses.** A 2023 study, read through a press summary, put retail losses at USD 358,000 a day after daily expiries began, about
  60% of it trading costs. The SEC staff paper says that study matched trades to the wrong quotes, so treat
  the 60% with caution. [E] ([summary](https://www.wealthmanagement.com/equities/retail-investors-are-in-love-with-same-day-options)) ✓

## Where sources disagree
| Question | Position A | Position B | When each holds |
|---|---|---|---|
| Did same-day growth make options cheaper? | Yes for SPXW: spreads narrowed from 2020 to 2023 (SEC staff paper) | Retail losses rose, mostly from costs (2023 study) | A covers patient limit orders in one product and shows no cause. B covers total losses, and its cost share is disputed |
| Does portfolio margin lower capital? | [tastytrade's strangle example](https://tastytrade.com/learn/accounts/account-resources/what-is-portfolio-margin-how-it-works/): 1,766 against about 3,000 | IBKR: it can be higher for riskier portfolios | Lower for uncovered index options and hedged books; no gain for spreads; can be higher when concentrated |
| When does the AM-settlement change start? | Cboe FAQ: 2027-01-25 | Cboe post, 2026-11-09: to be determined | The FAQ gives the specific date, but it is undated |

## Outdated or superseded material
- The USD 25,000 pattern-day-trader rule: replaced from 2026-06-04.
- "SPY options trade only in regular hours" (Cboe's XSP article): no longer true since October 2026.
- Contract sizes quoted at an index level of 6,500: about 12% below today's level.

## Method and limitations
- Three researchers (up to 15 calls each), extra originals read by the lead, 15 key claims checked by three independent
  reviewers: 7 supported, 7 narrowed, 1 unsupported and rewritten (option styles on ES futures).
- **Not reached:** CME's site, so futures details come from brokers. The futures margin method (SPAN and SPAN 2) and the
  official CME margins are therefore missing.
- **Not found:** a broker's portfolio-margin figure for a spread or condor, a dated 2025 or 2026 example of brokers raising retail margin, the
  current regulatory fee rate, or a same-day cost study with data after 2023.
- Margin and fee figures are one-day snapshots. Several broker and Cboe pages are undated.
- This is evidence, not financial advice.

## Open questions
- XSP against SPY: real trading cost for one to ten contracts (R16).
- How much capital to hold beyond the margin requirement (R18).
- The chosen broker's portfolio-margin figure for a real position: ask it to preview one.
