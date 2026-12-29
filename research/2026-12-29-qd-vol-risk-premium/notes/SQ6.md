# SQ6: wings, leverage, tail hedges

## Answer
No source found shows that defined-risk structures make option selling safe at small cost; no net-of-cost comparison of spreads or condors with naked puts was located. Far-OTM puts earned large returns for sellers (so wings are dear to buy), though BCJ argue the put-writing returns are not statistically anomalous. Margin calls can turn a profitable short strangle into a losing one, and the evidence on tail-hedge cost is mixed.

## Findings
- [E] SQ6-2, SQ6-5: large gross short-put returns (Santa-Clara/Saretto 10% OTM 59.1% a month; Bondarenko via CXO 39% a month ATM). The two samples and measures differ; do not compare them directly.
- [E] SQ6-1: BCJ: OTM put-writing returns not statistically inconsistent with Black-Scholes or Heston; their market-neutral returns are explained by jump risk premia and estimation risk.
- [E] SQ6-3: bid-ask cuts short 10% OTM put return by 6.9 points a month.
- [E] SQ6-4: margin calls turn the 5% strangle from +2.7% to -1.0% a month.
- [E] SQ6-6, SQ6-7: hedges dearer when VVIX high; simulated tail hedges lagged simply holding less risk.
- [E] SQ6-8: monthly put protection under 2% a year, worst month 15%.
- [E] SQ6-9, SQ6-10: Allianz loss and cheaper hedges (indictment, via OCCRP).
- [E] SQ6-11: Catalyst -18% in February 2017 (CFTC allegation). [O] SQ6-12: OptionSellers about USD 150 million (headline only).

## Table
| structure or event | sample | cost or loss (unit) | effect on tail | source type | evidence ids |
|---|---|---|---|---|---|
| Short 10% OTM near put | 1985-2001 | +59.1%/month gross; -6.9 points for bid-ask | skew -11.062; max loss 20x | independent | SQ6-2, SQ6-3 |
| Short 5% strangle with margin | 1985-2001 | +2.7% to -1.0%/month | forced exits at losses | independent | SQ6-4 |
| Short 1-month put (Bondarenko) | 1987-2000 | +39%/month gross | not found | independent (secondary) | SQ6-5 |
| Credit spread / iron condor / butterfly vs naked, net | not found | not found | not found | not found | none |
| Monthly put protection on stocks | 29 years | < 2%/year | worst month -15% | independent | SQ6-8 |
| Tail-hedge strategies vs de-risking | not found | not found | de-risking had similar or smaller drawdowns (page text, not in quote) | vendor | SQ6-7 |
| Allianz Structured Alpha | March 2020 | > USD 7bn | hedges weaker than promised (alleged) | press citing indictment | SQ6-9, SQ6-10 |
| Catalyst Hedged Futures | Feb 2017 | about -18% | not found | regulator complaint | SQ6-11 |
| OptionSellers.com | Nov 2018 | about USD 150m | not found | newsletter headline | SQ6-12 |
| Malachite or similar | March 2020 | not found | not found | not found | none |
| Seller losses Aug 2024, Apr 2025 | not found | not found | not found | not found | none |

## Conflicts
- Put protection cost: SQ6-8 (under 2% a year, "relatively cheap") against SQ6-7 (cost outweighs protection unless timed) and the lead's 3.5% of notional for 5% OTM one-month puts. Strike, period and benchmark differ; SQ6-8's strike is not established here.
- Anomaly: Santa-Clara/Saretto (returns not justified by asset pricing models) and Bondarenko against BCJ (SQ6-1, statistically insignificant for raw put returns).

## Not found / caveats
- No net-of-cost study of spreads/condors/butterflies against naked puts or strangles (one search). Santa-Clara/Saretto do not test them as far as the passages read show.
- Deep-OTM versus ATM returns: a search snippet of BCJ's 2007 draft gives Bondarenko ATM -40%, deep OTM -95% a month (unverified; NBER copy returned 503). Coval-Shumway and implied/realised ratios by moneyness: not found.
- Bhansali, Litterman, Hurst, pension/BIS tail-hedge reports: not found.
- Santa-Clara/Saretto quotes are from the eScholarship working paper; the published JFM 2009 numbers may differ. The sample dates (January 1985 to May 2001) come from table notes.
- MSCI page date (search summary says 2020) not verified. OCCRP date inferred from the 2022 settlement. CXO summary text is garbled on the deep-OTM figure, so only the ATM sentence is used.
- August 2024 and April 2025: not searched (budget exhausted). Malachite: one combined search only.

## Blocked
- business.columbia.edu 403; m.nber.org 503; nber.org 403.
- justice.gov (three URLs) returned thin pages.
- personal.utdallas.edu copy was truncated (used eScholarship). Substack article paywalled.
- No instructions found in page content.

## Search log
1. BCJ abstract (search): 2 useful.
2. Condor/spread vs naked puts (search, disconfirm of "cheap wings are safe"): 0 usable.
3. Allianz DOJ (search): 1 (OCCRP).
4. Santa-Clara/Saretto margin (search, disconfirm): 1.
5. Bondarenko by moneyness (search): 1 lead.
6. Tail-hedging studies (search, disconfirm): 3 (Fed, MSCI, CFA).
7. CFTC OptionSellers/Catalyst/Malachite (search): 2.
8. Bondarenko -95% (search): 1 (CXO).
Budget: 16 of 16 calls (8 searches, 4 fetch-only, 1 fetch+grep, 3 grep/read).
