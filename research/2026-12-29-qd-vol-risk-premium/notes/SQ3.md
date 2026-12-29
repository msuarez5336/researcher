# SQ3 notes (as of 2026-12-29)

## Answer
A variance premium is documented outside index options in commodities (most of 21 markets), Treasury futures and, more modestly, currencies; for single stocks it is on average zero or of the wrong sign for a 30-day seller. "Strongest in the shortest expiries" was not supported: in one 2012-2025 study, selling delta-hedged 0DTE SPX calls had a Sharpe near zero before costs and negative at the bid. Most non-equity evidence uses synthetic (OTC-style) swaps with samples ending about 2011, so it does not show what a retail seller of listed options earns today.

## Findings
- [E] Single stocks: average premium indistinguishable from zero 1996-2012 (SQ3-1, SQ3-2); constituents positive (seller loses) on average against negative index premium, S&P 100 1996-2017 (SQ3-3).
- [E] Sector ETFs: IV minus trailing RV 0.0 to 0.9 points, Energy -0.24, 2015-2024; weak evidence, a master's thesis using trailing not subsequent RV (SQ3-4).
- [E] Commodities: negative realised-minus-implied in most markets (SQ3-5 to SQ3-8), grains small (SQ3-9), survives assumed costs (SQ3-10). Cotton, soybean meal and coffee averages are positive (seller lost) in the paper's Table 1.
- [E] Treasuries: short variance swap Sharpe almost 2, significant after costs (SQ3-11, SQ3-12). Sample period not in the abstract.
- [E] Currencies: 1-year volatility swap minus realised 0.78 points (SQ3-13). The same paper's Sharpe 0.61/0.51 is a cross-sectional spot-currency sort on the premium, not option selling; do not quote it as a seller's return.
- [E] 0DTE: seller Sharpe about zero gross, negative net (SQ3-14, SQ3-15). The same paper finds a different, conditional no-arbitrage-bound (SSD) strategy profitable after costs up to 2022, fading once daily expiries arrived (its introduction, not recorded as evidence).
- [E] Spread by time of day (SQ3-16). Overnight versus intraday (SQ3-17): a seller entering at the open and exiting at the close held the losing part on average; holding close-to-open held the earning part.
- [E] Single-name 0DTE ex-ante premium larger than SPX in variance units (SQ3-18), with negative skew; scales with volatility level, not a per-risk comparison.

## Table
market | premium sign and size (unit) | period | horizon | survives costs? | present / weak / absent | source | evidence ids
---|---|---|---|---|---|---|---
Single stocks | about zero: IV 43.38% vs RV 41.99% (vol) | 1996-2012 | 30d | not found | absent on average | DMV | SQ3-1, 2, 3
Sector ETFs | +0.06 to +0.94 vol pts; Energy -0.24 (trailing RV) | 2015-2024 | about 25d+ | not found | weak | Aalto thesis | SQ3-4
Crude oil | seller +2.79% (variance) | c.1989-2011 | 60d | yes for "most commodities", assumed costs; crude itself not checked | present | Prokopczuk et al. | SQ3-6, 10
Natural gas | seller +8.99% (variance) | c.1992-2011 | 60d | same; not checked per market | present | same | SQ3-7, 10
Gold | seller +0.86% (variance) | c.1989-2011 | 60d | same | present | same | SQ3-8, 10
Agriculture | grains +0.33% (variance); mixed by market | c.1989-2011 | 60d | not found for grains | weak | same | SQ3-9
US Treasuries | Sharpe almost 2 (annualised) | not found | not found | yes (authors) | present | Choi, Mueller, Vedolin | SQ3-11, 12
Currencies | +0.78 vol pts, developed | about 16 years to early 2010s (end date not checked) | 1y | not found for selling the premium | weak/present | Della Corte et al. | SQ3-13
0DTE SPX | delta-hedged short call Sharpe -0.016 to 0.017 gross; -0.042 to -0.010 net | 2012-2025 | intraday, 2-6h | no | weak/absent | Almeida et al. | SQ3-14, 15
Weekly SPX | not found | - | - | not found | not found | - | -
Overnight vs intraday (SPX) | -1% overnight, +0.3% intraday (option holder, per day) | not found | all maturities | not found | earned overnight | Muravyev and Ni | SQ3-17

## Access
None of the cached sources states which listed products (XSP, SPY, GLD, TLT, USO, futures options) a US individual can sell: not found. The Treasury study uses Treasury futures options; the sector study uses Sector SPDR ETF options.

## Conflicts
- Single stocks: AEA paper says constituents' premia are positive on average (RV minus IV convention); DMV says zero. Both reject a reliable average seller premium. A thesis/SSRN copy seen only in search claims small positive stock premia (not recorded).
- 0DTE: OptionMetrics finds positive ex-ante VRP at 10:00 (SPX, previous-day RV forecast, gross); Almeida et al. find near-zero realised seller Sharpe. A forecast-based gap is not a realised return.
- Vilkov "0DTE Trading Rules" (2016-09 to 2023-05), seen only via search summary (unverified; osf.io refused): premium positive and significant but tiny, hardly tradeable for retail after costs.
- Cross-asset magnitudes differ in unit (variance, volatility, Sharpe) and horizon and are not comparable.

## Not found
- Per-day size of the 0DTE or weekly premium, and a like-for-like weekly versus one-month seller Sharpe after costs. The Almeida introduction says something is "up to four times larger than what is observed for longer horizons"; I did not read which quantity, so do not rely on the 0DTE result being "smaller" in all measures.
- Andersen, Fusari, Todorov weekly options; Bandi et al.; Johannes et al.: not reached.
- Net-of-cost returns for single-stock, sector ETF and currency option selling; post-2011 update of the commodity premium; post-2017 Treasury update.
- Carr and Wu original (link 404). Commodity Sharpe of about 40% for an equal-weight short portfolio: search summary only, not recorded.
- A 2026 FAJ article (cross-asset volatility carry) reports that after costs volatility swap strategies stay robust while forward volatility agreements suffer: cross-sectional carry, out of scope. https://rpc.cfainstitute.org/research/financial-analysts-journal/2026/volatility-carry-strategies-across-global-asset-classes

## Blocked
- 403: repec.cepr.org (DP8268), osf.io/7q86u.
- 404: engineering.nyu.edu Carr-Wu PDF.
- Connection reset: bm.hkust.edu.hk, wrap.warwick.ac.uk.
- No instructions found in page content.

## Search log
1. 0DTE VRP small/insignificant (disconfirm): about 5 new.
2. single stocks vs index VRP (search): about 4.
3. Fallon Park Yu (search): 2.
4. Muravyev Ni (search): 3.
5. commodity VRP (search): 2.
6. Treasury VRP (search): 2.
7. currency VRP (search): 3.
8. 0DTE/weekly vs monthly after costs (disconfirm): 2.
9. single stock and sector ETF premium (search): 2.
Budget used: 20 of 20 (9 searches, 2 fetches, 9 reads/greps).
