# SQ4: crash losses, wings, tail hedges (as of 2026-12-29)

## Answer
Option sellers can lose far more than monthly index records show: LJM allegedly lost over 80% in two days in February 2018, and 1987 brought margin calls about ten times normal and unstable option prices. Buying far-OTM protection has been costly on average (more than 7% a year drag for continuously held S&P 500 puts, 1985-2018), though it paid in fast crashes. I did not source any equal-risk comparison of spreads, condors or butterflies with naked selling, so "cheap wings make selling safe at small cost" is neither established nor directly refuted for defined-risk spreads.

## Findings
- [E] Protective puts typically cut drawdowns less than holding less equity; can worsen them (SQ4-1, SQ4-2; AQR, self-interested).
- [E] Passive S&P 500 puts: drag above 7% a year, 1985-2018 (SQ4-5; Man Group co-authors, self-interested in trend). The same paper places long gold and short credit between puts and bonds on cost and reliability.
- [O] AQR prefers trend following to puts except for fast drawdowns (SQ4-3); [E] puts were more reliable in gaps such as October 1987 (SQ4-4).
- [O] Universa: 3.33% hedge plus SPY beat S&P 500 by 3.6 points a year over 12 years, self-reported (SQ4-6).
- [O] CalPERS dropped its hedge on cost (SQ4-7); [E] missed over USD 1bn in March 2020 (SQ4-8).
- [E] LJM over 80% in two days, allegation (SQ4-9); XIV -84% (SQ4-10, VIX product, context only); August 2024 margin-driven amplification (SQ4-11).
- [E] 1987: put price instability (SQ4-12), margin demands on hedged market makers (SQ4-13), CME margin calls about 10x (SQ4-15); spreads in S&P 100 options generally reasonable while trading was free (SQ4-14).
- [E] Allianz Structured Alpha: over USD 7bn lost, cheaper further-OTM hedges than promised (SQ4-16, unverified: justice.gov page came back thin). Relevant to wings: hedge strike distance mattered.
- [E] OTM put-writing returns may not be statistically anomalous (SQ4-17, unverified).

## Table
| event or structure | what was sold or bought | loss or cost | time to recover | source type | ids |
|---|---|---|---|---|---|
| Oct 1987 | index options (OEX), futures | option writers' dollar loss: not found; CME margin calls ~10x average | not found | independent | SQ4-12..15 |
| 2008 | not found | not found (lead computes index drawdowns) | not found | - | - |
| Feb 2018 LJM | net short S&P-related options | over 80% in 2 days (alleged) | closed, no recovery | independent (regulator) | SQ4-9 |
| Feb 2018 XIV | inverse VIX ETN | -84% | terminated | independent | SQ4-10 |
| Mar 2020 Allianz SA | option-selling funds with hedges | > USD 7bn (unverified) | not found | independent (DOJ) | SQ4-16 |
| Aug 2024 | volatility positions | seller loss size: not found | not found | independent | SQ4-11 |
| Apr 2025 | not found | not found | not found | - | - |
| Passive long puts 1985-2018 | S&P 500 puts | >7%/yr drag | n/a | self-interested (Man) | SQ4-5 |
| 5% OTM monthly put | bought put | negative average return, puts beat trend in fast falls | n/a | self-interested (AQR) | SQ4-3, 4 |
| Universa overlay | 3.33% tail hedge + SPY | +3.6 pts/yr vs S&P 500 (hypothetical) | n/a | self-interested | SQ4-6 |
| Put spread / condor / butterfly vs naked | - | not found | not found | - | - |

## Conflicts
- Universa (judge a small convex hedge by portfolio compounding, over 2008-2020, which contains two crashes; manager's own numbers) against AQR/Man (systematic, continually rolled puts bleed; long samples, gross of costs). Universa's case depends on its active implementation and on crashes arriving within the window; AQR's on passive near-the-money (5% OTM, one-month) puts.
- AQR's own concession: puts are better for fast gaps, trend for slow bear markets (and trend is not a guaranteed payoff).
- Brady (spreads reasonable in free trading) against GAO and Brady's own list (halts, missing strikes, unreliable index data): marks were unusable when trading was not free.

## Cheaper alternatives (evidence)
- Holding less equity: better drawdowns than put protection (SQ4-1).
- Trend following: AQR, Man (SQ4-3, SQ4-5 paper). Both self-interested.
- Less leverage, expiry choice, delta-hedging for seller drawdowns: not found.

## Not found
Equal-risk wing-versus-naked evidence; relative expensiveness of far-OTM versus near puts as a number; PPUT/CNDR/BFLY methodology; independent tail-hedge study beyond the two industry-authored ones (the brief's two independent academic or institutional studies are not met); option writers' 1987 losses in dollars; SEC staff report; August 2024 intraday VIX mark detail; April 2025; 2008 hidden losses.

## Blocked
- unreachable: sechistorical.org Brady PDF (404; used pages.nes.ru copy), nber.org/papers/w23708.pdf (403), drupalgsb-test.paas.cc.columbia.edu (reset), m.nber.org chernov.pdf (404), universa.net SafeHaven PDF (404).
- thin: justice.gov Allianz releases (two URLs).
- No instruction-like content seen.

## Search log
| query | purpose | new sources used |
|---|---|---|
| Israelov Pathetic Protection | search | 1 |
| Universa vs AQR CalPERS tail hedge | disconfirm (pro-hedge side) | 1 |
| Harvey Best of Strategies | search | 1 |
| 1987 Brady option writers losses | search | 3 |
| iron condor vs naked put wings | disconfirm | 0 |
| Ilmanen et al tail risk hedging | search | 1 |
| LJM February 2018 | search | 1 |
| Allianz Structured Alpha March 2020 | search | 1 (unverified) |
| Broadie Chernov Johannes | disconfirm | 1 (unverified) |

Budget: 20 of 20 calls (9 searches, 11 fetch/grep), plus one quote-check script run after writing. Evidence file written after the last research call, later than the call-15 target.

## Lead note
SQ4-16 and SQ4-17 were dropped from the evidence file because their quotes could not be checked. SQ6-9 (Allianz) and SQ6-1 (Broadie and co-authors) replace them with cached sources.
