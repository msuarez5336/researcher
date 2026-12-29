# SQ5: 0-7 DTE against one month (as of 2026-12-29)

## Answer
No source found shows that short-dated S&P 500 option selling pays more than one-month selling per unit of risk after costs. The annualised gross variance premium is much larger at 0DTE (SQ5-1, SQ5-3), but it is tiny per day and judged hardly profitable after costs (SQ5-2), and the weekly put-write index had a lower gross Sharpe than the monthly one (SQ5-5). No like-for-like net comparison of 0DTE and one-month selling was found, so the net answer is "not shown", not "proven worse".

## Findings
- [E] Annualised 0DTE VRP about 5x that of 11-22 DTE, 2012 to mid-2023, gross (SQ5-1). Almeida: "up to four times"; the quantity is the annualised average VRP (SQ5-3).
- [E]/[O] Per day it is about 0.01%; "hardly profitable" after hedging and costs is the authors' judgment, not a backtest (SQ5-2).
- [E] Unconditional delta-hedged short ATM call Sharpe is about zero gross and negative at the bid (first wave). A conditional stochastic-dominance version in the same table is positive net, 0.10-0.16 (SQ5-4). Out-of-sample status not checked.
- [E] WPUT vs PUT 2006-2018: return 4.51% vs 5.97%, Sharpe 0.40 vs 0.50, gross (SQ5-5). Weekly collected more gross premium (SQ5-6) and, to 2015, had a shallower drawdown (SQ5-7). Replication of the Sharpe gap not found.
- [E, secondary] Vilkov static 0DTE rules: average returns of most strategies not significant (SQ5-8).
- [E] Quoted ATM spread is about 0.46 IV points at 1-9 days against 0.29 at 10-30 days, 1996-2025 (SQ5-9, SQ5-10). My arithmetic: about 2.4% against 1.7% of the IV level (mean spread over mean IV, a rough proxy for share of ATM premium; not a 2022+ figure and not 0DTE alone).

## Table
study | sample | expiry | structure | gross result (unit) | net result (unit) | costs assumed | evidence ids
--- | --- | --- | --- | --- | --- | --- | ---
Dim, Eraker, Vilkov | 2012 to 06/2023 | 0DTE vs 1-22 DTE | short variance swap (synthetic) | annualised VRP about 5x 11-22 DTE; 0.01% per day | not found | none (qualitative) | SQ5-1, SQ5-2
Almeida et al. | 2012-2025 | 0DTE | delta-hedged short ATM call | Sharpe -0.016 to 0.017 (first wave) | -0.042 to -0.010 (first wave) | sell at bid | SQ5-3
Almeida et al. | 2012-2025 | 0DTE | conditional (SSD) ATM call | Sharpe 0.125 to 0.190 | 0.101 to 0.159 | as in paper ("after transaction costs") | SQ5-4
Bondarenko | 2006-2018 | 1 week | ATM put-write (WPUT) | 4.51% a year, Sharpe 0.40 | not found | none | SQ5-5
Bondarenko | 2006-2018 | 1 month | ATM put-write (PUT) | 5.97% a year, Sharpe 0.50 | not found | none | SQ5-5
Vilkov, via Hull Tactical | 09/2016 to 01/2024 | 0DTE | straddle, strangle, condor, spreads | most means not significant; per-structure figures not found | not found | not found | SQ5-8
Li and Miller (first wave) | 12/2010-12/2019 | weekly | short strangle | not found here | about 3% a month on margin; lost in 2020 | spread | first wave

## Conflicts
- Size of premium vs profitability: annualised variance units favour 0DTE (SQ5-1, SQ5-3); per-day and per-trade risk-adjusted measures do not (SQ5-2, first wave). Both hold, under different units.
- Weekly: Li and Miller (strangles, margin return, to 2019) find weekly selling profitable after spread; WPUT (ATM puts, fully collateralised) trails PUT in gross terms. Different strikes, leverage and periods; neither is a direct test against the other.
- Lead's VIX1D figures (smaller one-day payoff than 30 or 93 days since 2022) differ from the paper's annualised ranking; samples and units differ.
- Vilkov sample end: 05/2023 in the November 2023 version (CXO summary), 11/01/2024 per Hull Tactical (later revision, presumably).

## Not found
- Vilkov's own paper: per-structure results (straddle, strangle, condor, spreads) and net-of-cost figures. SSRN and osf.io refuse; the studylib copy caches only page furniture; CXO is paywalled.
- Andersen, Fusari and Todorov weekly-option study: not searched by name.
- Beckmeyer / Bandi / Johannes: seller earnings by structure after costs: not found.
- Theta or premium per unit of gamma or tail risk by maturity: not found.
- Effective spread as share of premium by expiry, 2022 or later: not found.
- Direct 2024-2026 test of whether the 0DTE premium changed after daily expiries in 2022: not found. Dim et al. say their 0DTE VRP exceeds longer buckets in every sample year, but their sample stops in mid-2023.
- Bondarenko update past 2018: not found.

## Blocked
- carey.jhu.edu (403), scholars.cityu.edu.hk (403).
- bauer.uh.edu/hdoshi/docs/DPS_May_2025.pdf returned a server error page (cached as "ok"; unusable).
- studylib.net copy of Vilkov holds no paper text.
- No prompt-injection content seen.

## Search log
1. "Vilkov 0DTE Trading Rules arxiv" - search - several secondary sources, Hull Tactical and studylib.
2. "0DTE variance risk premium small or disappeared..." - disconfirm - OptionMetrics, Hull Tactical; nothing showing disappearance.
3. "Bondarenko PutWrite weekly WPUT vs monthly PUT" - search - Cboe release and study.
4. "arxiv 0DTE ... spread cost share by maturity" (extended) - search - Dim et al., arXiv 2509.08096, Dew-Becker.
5. "Dim Eraker Vilkov ... by maturity" - search - 1 (NY Fed SR736, not used).
6. "SPX 0DTE retail sellers effective spread ... Bandi Fusari Reno" - search - no usable new source.

Budget: 16 of 16 calls.
