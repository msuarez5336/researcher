# SQ2: order tactics that lower option costs (as of 2026-12-30)

## Answer
A limit order at or inside the midpoint, with a marketable fallback, measurably cuts cost: in 0DTE SPXW two-tick markets from about 50% of the quoted spread to 21-28% [SQ2-1..3]. It is not free: 38-50% of orders did not fill within one second and the fallback cost more than the original half-spread. Broker choice can matter as much (89% of the quoted spread across six brokers) [SQ2-8]. Verticals are cheaper as one complex order (secondary report) [SQ2-12].

## Findings
- [E] Midpoint order fill rate 50% then 62% (two-tick, calls under $3) [SQ2-1]; fallback $0.056-0.057 vs $0.05 [SQ2-2]; all-in $0.028 / $0.021 vs $0.05 [SQ2-3].
- [E] Wider (three-tick) markets: less aggressive orders fill less often (22% then 36%), net effective spread 5.5 then 3.8 cents [SQ2-4].
- [E] Filled orders are mildly adversely selected; counterparty revenue about 2.5 cents at 1 second early, under 1 cent at 1 minute later [SQ2-5].
- [E] Auction EQ 0.38 vs continuous 0.74, i.e. about midpoint + 19% and + 37% of full quoted spread (my conversion, EQ/2) [SQ2-6, SQ2-7]. Retail cannot choose "auction" directly; it applies to marketable flow sent by brokers.
- [E] Brokers differ: 89% of quoted spread [SQ2-8]; correlation with PFOF -0.91 [SQ2-9]; round trip 0% to 7% (press account; unit is as reported) [SQ2-10]. Marketable limits behaved like market orders [SQ2-11].
- [E] Vertical as complex order saves up to 83% (an upper figure, via citation; original not read) [SQ2-12]; complex auctions best, leg-in to single books worst [SQ2-13].
- [E] Complex order = same underlying [SQ2-14]. A cross-class route exists for related broad-based indexes [SQ2-15] but was floor-only and manual in 2021 [SQ2-16]. Search snippets of a 2020 Cboe release (unverified; cdn.cboe.com) group SPX with XSP/OEX and NDX with MNX/QQQ, not SPX with NDX. So assume SPX-against-NDX must be two separate orders.
- [E] Spreads are widest at the open and near the close [SQ2-17] (no size of effect extracted).

Cost-model reading (my inference): midpoint + 20% of full spread matches a patient order with fallback in SPXW two-tick markets (21-28%) and auction fills (about 19%). It is too kind for immediate continuous fills (about 37%) or marketable orders in the SPXW case (50%). The full-spread stress (mid + 50%) is the quoted-touch case, not a worst case: fallbacks cost 56-57% [SQ2-2], and broker dispersion is large.

## Table
| tactic | measured saving | unit | fill probability | cost of not filling | who, period, order type | ids |
|---|---|---|---|---|---|---|
| Mid limit, 1 s then marketable | 5 to 2.8 / 2.1 | cents per share | 50% / 62% | fallback 5.6-5.7 c | SEC DERA, 2020-07 to 2023-09, customer 0DTE SPXW, 2-tick | SQ2-1,2,3 |
| One-tick improve, 3-tick market | net eff. spread 5.5 / 3.8 (marketable 7.5) | cents | 22% / 36% | included in net | same | SQ2-4 |
| Auction vs continuous | EQ 0.38 vs 0.74 | effective/quoted | n/a | n/a | RFS, 2020-08 to 12 | SQ2-6,7 |
| Broker choice | 89% of quoted spread gap | share of spread | n/a | n/a | Huang/Schwarz, 2024-03 to 06, marketable | SQ2-8,9 |
| Vertical as complex order | up to 83% | of transaction cost | not found | not found | Li et al. 2023 via SEC | SQ2-12 |
| Avoid open/close | not quantified | % spread | n/a | n/a | SPX, conference paper | SQ2-17 |

## Conflicts
- SEC 0DTE finds low cost for resting orders; theory and equity work (search snippets, not cached) warn of adverse selection and non-fill. The SEC result holds for two-to-four tick SPXW markets with price-time priority, a one-second horizon and retail-sized orders. It does not establish anything for 30-day straddles, wide markets or slow price walking.
- Marketable-order cost depends on broker [SQ2-8] and mechanism [SQ2-6], so a single share-of-spread figure is broker-specific.

## Not found
- Fill probabilities or savings for 30-day ATM options, straddles as complex orders, or multi-contract (10-20) orders.
- Measured results for price walking.
- A current Rule 5.6(c) eligible-pair list.
- Size of the open/close effect in 2024 or later data; recent (2024-12 or later) measurements of any tactic.

## PDFs for the lead
None (all requested PDFs cached).

## Blocked
No fetch was refused. cdn.cboe.com (known blocked) not tried. papers.ssrn.com not tried (hosts the broker experiment paper). No page contained instructions to the agent.

## Search log
1. retail option execution experiment midpoint: search, several (broker letter, auction paper).
2. limit orders adverse selection non-execution: disconfirm, 0 options-specific beyond SEC paper.
3. Cboe complex order same underlying: search, rule exhibits.
4. trading experiment retail options brokers: search, 2.
5. SPX NDX multi-class spread: search, filings and release.
6. option spreads intraday: search, 1 used.
7. complex vs legging: search, SEC complex paper.
Budget used: 15 of 15.
