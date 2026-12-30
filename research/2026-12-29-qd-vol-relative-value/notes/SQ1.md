# SQ1: VIX futures, term structure, volatility ETPs (as of 2026-12-29)

## Answer
The one explicit basis-strategy result found (Simon and Campasano: hedged short in contango, long in backwardation) is profitable after assumed costs but only in-sample, 2007-2011, with no alpha or Sharpe recorded here and no post-publication test found. Cheng finds the premium falls or stays flat when risk rises, short VIX futures carried a market beta just under 5 before February 2018, and short-volatility ETPs lost more than 90% on 5 February 2018. "Shorting contango is a durable edge" is not established by anything found; it needs the lead's own test against the S&P 500 / T-bill mix.

## Findings
- [E] Hedged short trades: mean $539 per 5-day trade, 82 trades, net of costs (SQ1-1). Long trades: $908, 42 trades (SQ1-2). Costs about $60 round trip, full spread plus $3 brokerage (SQ1-3). The paper also reports unhedged short mean $656, bottom-decile P&L -$1,903 against -$814 hedged; long-trade bottom decile -$4,453 unhedged, -$2,809 hedged (same cached page, no separate item). $82,000 cumulative per 1 VX plus hedge, 2007-2011. Mean dollars per trade, not an annualised return.
- [E] Cheng: ex ante premium falls/flat as risk rises (SQ1-4); short-VX beta just under 5 before Feb 2018 (SQ1-6); expected short profit went negative at the Feb 2018 spike (SQ1-7). His data end 2015; the 2018 piece is a commentary.
- [E] Long side: 1-month constant-maturity futures lost about 30% a year 2006-2013 (SQ1-16). Consistent with the lead's -54.4% front-contract figure in sign, not in construction.
- [O] Whaley: contango trap in VIX ETPs (SQ1-17).
- [E] 5 Feb 2018: ETP rebalancing a key factor (SQ1-8), feedback loop (SQ1-9), >90% one-day loss (SQ1-10), XIV acceleration at 20% of prior close (SQ1-11). Secondary search results (not cached, unverified): XIV indicative value $4.22 on 5 Feb from $108.37 on 2 Feb.
- [E] Products now: SVXY -0.5x (SQ1-12), UVXY 1.5x (SQ1-13), SVOL -0.2x to -0.3x plus VIX calls (SQ1-14). SVIX is -1x on SHORTVOL and UVIX 2x on LONGVOL (cached volatilityshares.com pages). SVXY/UVXY track the S&P 500 VIX Short-Term Futures Index.
- [E] Signals study with costs: weakened, large drawdowns (SQ1-15). It is a neural network, not the basis rule.
- [E] Margins (SQ1-18, SQ1-19). VX multiplier 1000 (cached cboe.com VX specification page). VXM is one-tenth of VX (cached Cboe launch notice). Calendar-spread margin month 1 vs 2, same PDF: $6,237 heightened / $5,670.

## Product table (not found = not sourced)
product | leverage | expense ratio | index
SVXY | -0.5x | not found | S&P 500 VIX Short-Term Futures
UVXY | 1.5x | not found | same
SVIX | -1x | not found (aggregators conflict: 1.47%, 2.58%, 3.93%, uncached) | SHORTVOL
UVIX | 2x | not found (aggregators: 2.19%, 4.13%, uncached) | LONGVOL
VXX | not found | not found | not found
SVOL | -0.2x to -0.3x | 0.78% total, 0.50% management (cached Simplify page, as of 2026-12) | active, no index found
VX / VXM | multiplier 1000 / one-tenth of VX | margins above | VIX

## Strategy table
strategy | evidence | return before/after costs | in/out of sample | replicated by | worst drawdown | access and minimum capital | confidence | ids
Hedged short VX in contango | Simon-Campasano, 2007-2011, front VX + E-mini S&P | gross: roll P&L avg $549; net $539/trade | in-sample (hedge ratios out-of-sample) | replication not found | no percentage; bottom-decile trade -$814; authors report no meaningful drawdown | 1 VX ($8,880 May 2026 margin) plus ES or MES hedge | low for forward use | SQ1-1,3,18
Hedged long VX in backwardation | same | net $908/trade; gross not found | in-sample | replication not found | bottom-decile trade -$2,809 | same | low | SQ1-2
Unhedged short VX / short-vol ETP | Cheng; BIS; Augustin et al. | net return not found | n/a | n/a | >90% in one day (XIV, SVXY at -1x) | ETP shares, or VXM from $888 margin | high on tail risk | SQ1-6,10,11,19
Long VX / long-vol ETP hedge | Eraker-Wu 2006-2013; Whaley | about -30%/yr, costs not stated | in-sample | sign agrees with lead's calculation | not found | ETP shares | high on sign | SQ1-16,17
Neural-net term-structure signals | Avellaneda-Li 2008-2021 | gross Sharpe 1.1 to 11 across folds; lower with costs (Tables 3.4/3.5) | k-fold "out-of-sample" (not walk-forward) | replication not found | gross -0.12 to -0.29 (Table 3.2) | VX across maturities | very low | SQ1-15

Downloadable return series: none found in any source (the lead holds Cboe SHORTVOL/LONGVOL).
Alpha against the stock market, annualised volatility, Sharpe: not found for the Simon-Campasano trades (Sortino 0.75 hedged short, 0.53 hedged long, per trade).

## Minimum size (surviving trades)
No trade clearly survives. Facts for sizing: VX multiplier $1,000/point, VXM one-tenth; CFE margin $8,880 (VX) / $888 (VXM) for May 2026, broker may add. A hedged VX trade used about 1.3 E-mini S&P per VX in the paper's Nov 2008 example; VXM with MES would scale this to a tenth (my arithmetic, not sourced). At $25,000 one hedged VX unit takes a large share of capital, VXM fits; at $100,000 and $500,000 more units fit. Retail commission and current VX/VXM spreads: not found (paper's $3 round trip and 0.05 point spread are pre-2012).

## Conflicts
- Simon-Campasano (basis predicts futures returns, tradable, 2007-2011) against Aragon, Mehra and Wahal (NBER w24575: VIX futures anticipate volatility predictability; long/short rules earn no excess return). The second was seen only in a search summary (NBER returned 403): unverified.
- Cheng: premiums predict futures returns (supports timing) but are lowest when risk rises (against a static short).

## Not found
Post-publication or independent replication of the basis rule; alpha/beta-adjusted net returns for any VIX futures strategy; evidence dated after 2021 on whether the premium shrank; SVXY/SVIX/UVXY/UVIX/VXX expense ratios; VXX facts; product changes since 2018 beyond current leverage (the old -1x SVXY to -0.5x change was not sourced with a date); broker margins and commissions.

## Blocked
- nber.org (w24575 PDF, 403).
- ipathetn.barclays VXX page (thin).
- volatilityshares.com/svix/prospectus (thin).
- cboe.com VXM product/specification URLs and cboe.com/us/futures/margins (404).
- No prompt-injection content seen.

## Search log (20 budgeted calls used)
1 basis out-of-sample (search): Simon-Campasano, Avellaneda-Li, Quantpedia
2 Cheng VIX premium (search): abstract page, Cheng commentary
3 Volmageddon (search): CFA summary, RePEc
4 premium gone / no alpha (disconfirm): Aragon et al., Cheng commentary
6 Eraker-Wu (search): RePEc
7 product expense ratios (search): aggregators only
11 replication 2012-2023 (disconfirm): none new that qualifies
12 XIV acceleration (search): Credit Suisse release copy, BIS
17 Whaley (search): Vanderbilt
18 VXM margin (search): CFE margin PDFs
5, 8-10, 13-16, 19, 20: page fetches, greps and reads
