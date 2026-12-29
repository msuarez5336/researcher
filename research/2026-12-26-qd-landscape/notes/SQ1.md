# SQ1: product types, size, users, retail access (as of 2026-12-29)

## Answer
The likely answer is only partly right. Individuals below the ECP threshold ($10M invested, or $5M when hedging) face limits on OTC swaps, but the law allows them security-based swaps on a national securities exchange and off-exchange FX with regulated counterparties (SQ1-9 to 11). "Everything listed is open" is not established: I retrieved no rule covering retail access for most listed products, nor for offshore crypto options.

## Findings
- [E] ETD volume 2025: 119.29bn contracts, -42.2%, mostly equity (SQ1-1); by asset class (SQ1-2). FIA attributes the fall to Indian equity index options (same cached FIA marketvoice article, www.fia.org/marketvoice/...; not a separate evidence item).
- [E] US listed options 15.2bn contracts in 2025 (SQ1-3); SPX 970.6M (SQ1-4); VIX options 215.6M (SQ1-5).
- [E] OTC notional $846tn at June 2025, FX $155tn (SQ1-6, 7). Turnover April 2025: IR derivatives $7.9tn/day; FX $9.6tn/day includes spot, so it is not a derivatives-only figure (SQ1-8).
- [E] ECP test for individuals (SQ1-9); security-based swap exchange exception (SQ1-10); retail FX (SQ1-11).
- [E] US perpetuals: BTC on Kalshi May 2026 (SQ1-12); foreign Deribit perps via Coinbase FCM (SQ1-13); single-stock perps permitted Nov 2026 (SQ1-14).
- [E] Crypto derivatives $111.5tn notional turnover 2025, Cboe estimate (SQ1-15).

## Table
"Conditional" and "yes" rest only on the cited ids. "Not found" means no source retrieved, not that access is barred.

| product | listed/OTC | size (measure, date) | main users | open to US individual | ids |
|---|---|---|---|---|---|
| Equity index options | listed | SPX only: 970.6M contracts traded, 2025 | not found for this product (retail and institutional flow reported for US options overall) | not found (rule) | SQ1-3, 4 |
| Single-stock and ETF options | listed | US all options 15.2bn contracts, 2025 (includes index) | retail and institutional (Cboe, US options overall) | not found (rule) | SQ1-3 |
| VIX options | listed | 215.6M contracts, 2025 | not found | not found | SQ1-5 |
| VIX futures | listed | not found (Cboe total futures ADV only) | not found | not found | |
| Equity index futures | listed | not found separately (FIA equity 94.8bn includes options and single-name) | not found | not found | SQ1-2 |
| Commodity futures and options | listed | agriculture 2.93bn, energy 3.79bn, metals 3.80bn contracts, 2025 | not found | not found | SQ1-2 |
| Interest-rate futures and options | listed | 7.13bn contracts, 2025 | not found | not found | SQ1-2 |
| Currency futures | listed | 1.89bn contracts, 2025 (FIA "Currencies", futures and options) | not found | not found | SQ1-2 |
| Crypto futures, options, perpetuals | listed and offshore | $111.5tn notional volume, 2025, all venues; split not cached | not found | conditional: CFTC-registered venues or FCM route for perps; offshore options not found | SQ1-12, 13, 15 |
| Single-stock perpetuals | listed | not found (permitted Nov 2026) | not found | not found (permission to list only) | SQ1-14 |
| Interest-rate swaps and swaptions | OTC | not found (IRS/swaption notional); IR derivatives turnover $7.9tn/day, April 2025 | not found (BIS data are collected from dealers) | conditional: ECP status; the governing rule 7 U.S.C. 2(e) was not verified | SQ1-8, 9 |
| Credit default swaps | OTC | not found (only +23% yoy growth for credit derivatives, June 2025) | not found | conditional: single-name (security-based) needs ECP unless on a national securities exchange; index CDS rule not verified | SQ1-9, 10 |
| Currency derivatives | OTC | $155tn notional outstanding, June 2025 | not found | conditional: retail futures/options-type FX with regulated counterparties | SQ1-7, 11 |
| Equity and variance swaps | OTC | not found | not found | conditional: security-based swaps need ECP unless exchange-traded; broad-index variance swap rule not verified | SQ1-9, 10 |

## Conflicts
- OTC total: BIS $846tn (June 2025, SQ1-6). A search summary of an ISDA note gave $844.6tn for end-2025 with a changed reporting base; not cached (PDF unsupported, HTML summary lacks the figure), so unverified.
- Crypto 2025 volume: Cboe $111.5tn (all venues) vs about $85.7tn centralized-only (CoinGlass, seen only in a search summary; unverified). Different coverage.

## Not found
- BIS end-2025 release (guessed URL returned 404); IRS, swaption, CDS and equity-linked notional.
- 7 U.S.C. 2(e) wording (swaps by non-ECPs must be on a DCM, as I recall it; not quoted, unverified). Budget ran out.
- Retail-access rules for listed options and futures; main-user breakdowns by product; offshore crypto options access; VIX futures and equity index futures volume.
- For other sub-questions: FIA notes India tightened rules after heavy retail losses in short-dated options (SQ2).

## Blocked
- ISDA PDF: unsupported content type. https://www.bis.org/publ/otc_hy2605.htm: 404. No prompt-injection content seen.

## Search log
1. FIA 2025 annual volume (search): FIA December 2025 and full-year pages.
2. BIS OTC statistics 2026 (search): BIS June 2025, ISDA end-2025.
3. CFTC perpetuals / ECP retail (disconfirm): Troutman, CFTC single-stock perps.
4. Cboe 2025 volume (search): Cboe press release and industry post.
5. BIS end-December 2025 (search): nothing new beyond ISDA.
6. Crypto derivatives volume / Deribit US access (disconfirm): Cboe crypto post.
Budget: 15 of 15 (6 searches, 9 fetch/grep calls).
