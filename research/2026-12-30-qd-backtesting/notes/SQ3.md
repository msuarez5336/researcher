# SQ3: data and timing errors that create false profits (as of 2026-12-30)

## Answer
The best-measured errors are timing ones: end-of-day option quotes raised daily delta-hedged and straddle returns by up to about 100 bp against 10am quotes (working paper), and filters using same-day later information made a strategy with claimed returns above 3% a day look far better than it was (secondary account). "Published option strategies replicate with standard data" is not safe: at least one published weekend/nontrading effect largely disappears with 10am quotes. No measured effect was found for survivorship in options or futures, or for modelled prices in place of quotes.

## Findings
- [E] Look-ahead filter: full-day average price used to pick contracts at the start of the day; returns much smaller and riskier once removed. SQ3-1, 2, 3.
- [E] End-of-day quotes bias option returns upward; published nontrading effect shrinks (-92 bp to -21 bp). SQ3-4, 5, 6, 7.
- [E] 3:59 option versus 4:00 stock timing distorts IV spreads; effect on returns not measured. SQ3-8, 9.
- [E] Put-call parity "violations" are exaggerated by nonsynchronous closes; intraday data show almost none. SQ3-10, 11.
- [E] Noise in underlying prices biases delta-hedged returns upward (simulation). SQ3-12, 13.
- [E] Sample dates: index option alphas converged to zero since 2010. SQ3-14.
- [E, unverified] Commodity futures premium held up out of sample. SQ3-15.

## Rules
Code checks are this researcher's suggestions [O].

| rule | why it is needed | measured effect of breaking it | how to check it in code [O] | applies to | evidence ids |
|---|---|---|---|---|---|
| Every filter and selection field must be known at the decision time | Later data select the winners | Claimed >3% a day; "much smaller" and riskier once fixed (corrected figure not found) | Store an available_at stamp per field; assert available_at <= decision_time; re-run with inputs lagged one bar | options (futures by analogy, not sourced) | SQ3-1,2,3 |
| Do not rely on closing option mids alone; test another quote time | Closing quotes carry end-of-day noise | >100 bp a day against 10am mids; gap -92 to -21 bp | Re-price entry/exit at another snapshot, or enter one day later; report the change | options | SQ3-4,5,6 |
| Option, stock and futures prices in one signal must share a timestamp | Mismatch creates false parity gaps and IV signals | IV-spread SD 2.06 vs 0.13 points; return effect not found | Assert equal timestamps per joined row; flag parity gaps beyond the quoted spread | both (futures effect not found) | SQ3-8,9,10,11 |
| Hedge with a lagged delta, or check sensitivity to it | Same noisy price sets hedge and return | 17 to 25 bp upward bias (end-of-day, simulation) | Compare returns with delta at t and t-1 | options | SQ3-12,13 |
| Report results by subperiod, including post-2010 | Effects change over time | Index option alpha from strongly negative to about zero | Split statistics at fixed dates chosen in advance | options | SQ3-14 |
| Lag open interest and volume | Published later than the trade time | not found (publication timing already known) | Shift open interest by one session | both | not found |
| Exclude stale, zero-bid, crossed quotes and last trades at entry | Untradable prices | not found (search summary only: Battalio-Schultz parity violations mostly vanish after dropping locked/crossed and fast-market quotes; unverified) | Filter bid<=0, ask<=bid using only quotes at decision time | both | not found |
| Point-in-time universe and contract list | Survivorship | not found for options or futures beyond the already-known 7 bp a month | Universe table keyed by date, including delisted names | both | not found |
| Do not substitute model prices for quotes | Skew and event volatility missed | not found | Compare model and quoted prices on overlapping dates | options | not found |

## Conflicts
- Nontrading/weekend effect: Jones and Shemesh (2018, peer-reviewed, SQ3-7) versus Goyenko and Zhang (2020 working paper, SQ3-5,6). The effect holds with closing quotes and shrinks with 10am quotes. Peer-reviewed revision of Goyenko-Zhang not checked.
- Data variants: Goyenko-Zhang is about when the quote is taken (noise/inventory), not look-ahead as such.
- Replication: the Gorton-Rouwenhorst premium held (SQ3-15, unverified); option cases above did not.
- Index option puzzle: Chambers et al. (RFS 2014, 1987-2012) still reject model-consistent put returns, contrary to Broadie et al. (2009). Search summary only; for SQ4.

## Not found
- Original Duarte, Jones, Khorram, Mo and Wang paper (SSRN abstract 4590083; refused host, not fetched; no copy seen on author page search). A search summary attributed to CXO Advisory gave "2.27% to 0.10%" average gross monthly return for one strategy; it was NOT in the cached free page, so do not use it. The 0.5 to above 5 Sharpe figure remains unconfirmed. Rice article says it is forthcoming in RFS (2025).
- Measured effect of look-ahead in implied volatility, Greeks or open interest.
- Futures non-synchronous closes: only CFE filings on the VX settlement time (3:15 to 3:00 pm Chicago), no measured false profit.
- Survivorship or today's-contract-list effect in futures or options; commodity factor failures from data errors.
- Gap between Black-Scholes/VIX-modelled and quoted-price backtests.
- Second search in a row on modelled prices not run (budget).

## For other workers
- SQ1: Goyenko-Zhang recommend 10am or 12pm quotes; spreads jump at the close.
- SQ4: Dew-Becker and Giglio post-2010 break; Chambers et al. versus Broadie et al.

## Blocked
- www3.nd.edu (Battalio-Schultz PDF): HTTP 403.
- www.cfr-cologne.de (cfr-21-08.pdf) and pages.stern.nyu.edu (~eofek/options.pdf): HTTP 404.
- papers.ssrn.com: known refusal, not tried.
- No instructions found in pages. check_quotes.py was not run.

## Search log
1. Duarte look-ahead paper (search): Rice and CXO pages, SFS listing.
2. Non-synchronous closes replication (search): Wallmeier, Molnar, Jones-Shemesh.
3. Battalio-Schultz (search): journal listing, review text.
4. Fetch of 6 pages.
5. Disconfirm: do anomalies replicate (search): Dallas Fed, Bali et al.; mixed.
6. Duarte original (search, extended): SSRN only.
7. Fetch of 5 pages and grep.
8. VIX settlement change (search): CFE filings, no measured effect.
9. Synthetic versus quoted prices (search): no direct study.
10. Grep of cache.
11. Fetch (Battalio-Schultz abstract, arXiv 2601.13770, not relevant) and grep.
12. Chambers et al. sample period (search): 1.
13. Commodity futures replication (search): Gorton-Rouwenhorst.
14. Grep of cache.
15. Filters/stale quotes replication (search, extended): Goyenko-Zhang.
16. Fetch Goyenko-Zhang and others, grep.
17. Model-price backtest gap (search): nothing usable.
18. Grep of Goyenko-Zhang.
19. Sample-period decline (search): Dew-Becker and Giglio.
20. Fetch Chicago Fed and grep.
