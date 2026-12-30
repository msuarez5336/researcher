# SQ1: fill and cost assumptions (as of 2026-12-30)

## Answer
Mid fills are not defensible for a go/no-go decision: in the two same-strategy comparisons found, results fell sharply and some changed sign between mid and a wider fill (SQ1-1, SQ1-3). Use a mid-plus-fraction-of-quoted-spread base with a full-spread stress and a per-leg fixed slip for penny-wide markets; the low Muravyev-Pearson effective spreads rely on execution timing that retail mostly lacks (SQ1-6, SQ1-18). No measured fills for retail multi-leg orders were found.

## Findings
- [E] S&P 500 options 1996-2002: straddle Sharpe -0.182 near maturity, far-maturity straddle/strangle Sharpe turns negative at bid-to-ask (SQ1-1); far 5% put 0.131 -> 0.018 (SQ1-2).
- [E, self-reported] FlashAlpha 2018-2026: Sharpe 0.10 / -0.25 / -0.37 at mid / halfway / bid-ask+1c (SQ1-3); 0DTE and 4-leg lose most (SQ1-4); 1c slip costs more than half the spread (SQ1-5). Same source: design ranking barely changes (rank corr. 0.93), and on index ETFs 39% of designs still made money at bid/ask. Scenarios from quotes, not fills.
- [E] Muravyev-Pearson: adjusted effective = 67% of conventional effective, 53% of quoted (SQ1-6); timers 16% of quoted (SQ1-7). Derived by me [O]: the definitions are full-width spreads, so with fill = bid + k*(ask-bid), k = 0.5 + ratio/2: conventional 6.2/8.1 -> k about 0.88; all-trade adjusted 53% -> k about 0.77; timers 16% -> k about 0.58. This suggests base k=0.70 in the earlier spec is below the paper's all-trade average; "53%" is a share of the quoted spread, not a k. Orchestrator should check the spread definition in the paper before relying on the conversion.
- [E] Retail SLIM trades: quoted 13.7%, effective 6.7% (SQ1-8).
- [E] Complex orders: legging into single-leg books costliest, auctions best (SQ1-9; secondhand via SEC DERA). Suggests full spread on every leg is a stress case, not the base; no size of saving read.
- [O, vendor] ORATS: 75% one leg, 56% four legs (SQ1-12, SQ1-13).
- [E] Cboe PutWrite: VWAP of non-spread trades, else last bid (SQ1-14). The same file also uses last bid / last ask for some index variants (TLT, lines near "4:00 p.m.").
- [E] March 2020 quoted width +256% in dollars, +123% in bps (SQ1-10, SQ1-11). 5 Aug 2024: put spread widening distorted quotes (SQ1-17).
- [O/E] Futures: assumed costs 2 bp round-turn, roll 2-15 bp (SQ1-15); in simulation only, 20 bp cost moves trend Sharpe <= 0.02 (SQ1-16).

## Rule table
| rule | why | measured effect of breaking it | how to check in code | applies | ids |
|---|---|---|---|---|---|
| Never decide on mid fills; mid is reported only | Traders cross part of the spread | Sharpe 0.10 -> -0.25 (self-reported); far straddle Sharpe turns negative at full spread | [O] run mid, base, stress; fail if base <= 0 | options | SQ1-1,3 |
| Base fill = stated fraction of quoted spread; stress = bid/ask | Effective spread < quoted only for some traders | Put Sharpe 0.131 -> 0.018 mid vs full | [O] buy=bid+k*(ask-bid), sell=ask-k*(ask-bid), k a parameter | options | SQ1-2,6,8,18 |
| Add fixed per-share slip per leg per side (e.g. 0.01) | Fraction of a penny spread is near zero | Sharpe -0.22 for 1c vs -0.16 for half spread (self-reported) | [O] fill worse by slip after k | options | SQ1-5 |
| Charge every leg, each entry and exit; package discount only as a sensitivity | Cost grows with legs | iron condor -0.62 vs short put -0.16 Sharpe, mid to halfway (self-reported) | [O] sum per-leg costs; optional lower k for packages | options | SQ1-4,9,13 |
| Stress short-dated trades separately | Cost large relative to premium | 0DTE -0.82 vs 1-month -0.09 Sharpe (self-reported) | [O] report by DTE bucket | options | SQ1-4 |
| Use same-day quoted spreads in crises, not an average | Spreads widen | March 2020 width +256% ($), +123% (bps); effect on a backtest result: not found | [O] fill from that date's bid/ask | options | SQ1-10,11,17 |
| Exit with missing/zero bid: assumed price | not found | not found | [O] buy to close at ask; sell to close at 0 | options | not found |
| Charge futures round-turn and roll cost separately | Roll drag | assumption 2 bp / 2-15 bp; measured effect on historical results: not found (simulation: <= 0.02 Sharpe at 20 bp) | [O] deduct per trade and per roll | futures | SQ1-15,16 |

## Conflicts
- Muravyev-Pearson (effective spreads much lower than quoted) vs FlashAlpha/Santa-Clara (results collapse beyond mid): not contradictory; the low figure applies to execution timers (SQ1-7, SQ1-18). End-of-day backtests cannot model timing.
- FlashAlpha: fill choice barely changes ranking but changes profitability; long-dated single short puts barely move (SPY 1-month 0.72 mid vs 0.70 halfway), so "mid is close" holds only for such trades.
- Santa-Clara & Saretto sample is 1996-2002, pre penny pilot: old spreads, likely too wide for today.

## Not found
- Measured fills for retail multi-leg orders.
- Effective vs quoted spread by retail trade type from Ernst-Spatt or Bogousslavsky-Muravyev (not fetched, budget).
- Exit price rule or evidence for zero/missing bids at exit; measured spread widening for February 2018; magnitude for 5 Aug 2024.
- QuantConnect and Option Alpha default fill rules (QuantConnect URL returned 404).
- Historical trend/carry result with and without costs.
- Muravyev-Pearson published RFS version (only a working-paper copy on a mirror host, c.mql5.com).

## Blocked
- quantconnect.com docs URL .../supported-models/equity-option-model: HTTP 404 (fetch_page.py reported ok; the cached page is not usable).
- bis.org/publ/bisbull95.pdf: cache holds the landing-page summary, not the 8-page text.
- No instruction-like content found in pages.

## For other questions
- SQ2: Santa-Clara & Saretto: with margin calls, near-maturity 5% short strangle goes from +2.7% to -1.0% a month.
- SQ4: FlashAlpha design results depend heavily on period and month start date.

## Search log
| query | purpose | new sources |
|---|---|---|
| option strategy returns bid-ask spread fraction mid vs full spread backtest | search/disconfirm mid | 3 |
| retail multi-leg option complex order effective spread versus legs research | search | 3 |
| Muravyev Pearson ... midpoint bias criticism retail pay more | disconfirm | 3 |
| trend following futures transaction costs per trade roll ... | search | 3 |
| options bid-ask spreads widened March 2020 ... | search | 1 |
| complex option orders effective spread lower than sum of legs ... | search | 1 |
| Li Musto Pearson complex option trades execution cost | search | 0 |
| August 5 2024 VIX spike SPX options bid-ask spreads widened | search | 1 |

Budget: 20 of 20 calls.
