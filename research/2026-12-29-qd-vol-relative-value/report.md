# Volatility relative value

*Research run `research/2026-12-29-qd-vol-relative-value/` (R09) · as of 2026-12-30, prices to 2026-12-28 · tier: DEEP*

**Tags:** [E] measured result, [O] opinion. ✓ checked by an independent claim-verifier (claim number in brackets, see `verdicts/`),
✓n narrowed after that check, ~ quoted from a cached page or calculated here but not independently checked, ✗ not verified against the original.
**Own** = calculated in this run by the scripts in `calc/` from daily Cboe and Yahoo data.

**The test.** Each trade is compared with "the mix": the S&P 500 plus T-bills, weighted to the trade's volatility. A trade beats the mix only if its Sharpe ratio (return
above T-bills per unit of volatility) is higher than the S&P 500's. For very volatile trades the mix is an S&P 500 position above 100%, borrowing at the T-bill rate
without costs: about 2.0 times for SVXY and 3.6 times for SVIX. There, compare Sharpe ratios. "Alpha" is return beyond stock-market exposure. A trade can trail the mix and still have alpha if it
moves independently of stocks, so both are shown. A t-statistic beyond about 2 is the usual bar for "not luck".

## Answer
**No volatility relative-value trade examined here has evidence good enough to trade now.** On recent data, every one that could be tested trailed the mix
after costs. One rule, the hedged VIX futures basis trade, beats the mix over 2007-2026 as a whole, but only because of its gains before 2018. One pair tied with the mix, before costs only. The better published results are old, rely on cheaper execution than a retail trader gets, or have not been
repeated by anyone else.

**If the trader wants to continue,** two are worth a cheap paper test, and neither is ready for money:
1. **Selling S&P 500 volatility against Nasdaq-100 volatility.** It tied with the mix before costs. I found it by scanning many pairs, so treat it as a hypothesis.
2. **The hedged VIX futures basis rule, watched but not traded.** It worked from 2007 to 2017 and has earned nothing since 2018.

This reports evidence. It is not advice to trade.

## Top findings
1. **The published VIX futures rule kept working for six years after its sample, then stopped.** Rebuilt here with a simplified hedge, hedged short trades made about $556 each after costs from late September 2007 to 2011
   (the paper says $539 for January 2007 to 2011), $247 in 2012-2017 and about zero in 2018-2026. [E] Own, and [Simon and Campasano](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2013-Reading/papers/EFMA2013_0164_fullpaper.pdf) ✓n [C1]
2. **Shorting VIX futures in contango is mostly stock-market risk.** Shorting the front future only when it stood above the VIX, with 25% of capital, made 7.7% a year from 2010 to 2026 after costs
   and including T-bill interest, against 13.5% for the mix. [E] Own ✓ [C3]
3. **Index skew is not a separate premium.** Cboe's risk-reversal index made 8.5% a year from 2010, before costs, against 8.9% for the mix, with alpha near zero. [E] Own ✓ [C6]
4. **Costs take almost all of dispersion's profit.** On 50 stocks, 1996-2024, 1.385 volatility points a month became 0.030 after half-spreads, and the trade lost after
   costs from 2015. [E] ([open-code study](https://raw.githubusercontent.com/petersifter/correlation-risk-premium/main/README.md)) ✓ [C11]
5. **Most stock-option anomalies do not survive the quoted spread.** Of 24 strategies, 17 were significant before costs and none was significantly positive after costs without cost-saving methods.
   [E] ([O'Donovan and Yu](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2024-Lisbon/papers/OptionTC_Names.pdf), verified in R03, LEAD-23)

## Main table
"Mix" and Sharpe comparisons are Own. Own VIX futures rows use 25% of capital per leg and 0.03 points a side (half of a one-tick spread plus commission, my assumption). "Not found" means
no source was found. Minimum capital is arithmetic from contract sizes, not a broker quote.

| Strategy | Evidence (period, universe) | Return before and after costs | In- or out-of-sample | Replicated by | Worst drawdown | Access and minimum capital | Confidence |
|---|---|---|---|---|---|---|---|
| VIX basis rule, short side, hedged | Simon and Campasano 2007-2011; Own to 2026 | After: $556 a trade 2007-11, $247 2012-17, -$8 2018-26. Sharpe 0.86 against 0.65 over 2007-26, but 0.48 against 0.94 in 2012-26 and -0.03 against 0.72 in 2018-26 | Both | This run | Worst trade -$4,992 per VX; drawdown not computed | One VXM plus a micro S&P future; $25,000 is enough | High that it stopped |
| VIX basis rule, long side, hedged | Same | After: $1,632 a trade 2007-11, -$198 2012-26 | Both | This run; failed after 2011 | Worst trade -$14,034 per VX | Same | Medium |
| Short front VIX future, always | Own, 2010-2026 | Before 10.4%/yr; after 8.9%, mix 17.5% | Rule fixed in advance | Cboe VPD, same direction | -50.9% | One VXM, about $1,800 of exposure | High |
| Short front VIX future only above VIX | Own, 2010-2026 | Before 9.8%/yr, mix 13.4%; after 7.7%, mix 13.5% | Same | not found | -33.1% | Same | High |
| VIX futures calendar, short 1st, long 4th | Own, 2010-2026 | Before 6.9%/yr; after 4.4%, mix 11.1% | Same | not found | -31.7% | Two VXM; far contracts may be thin | Medium |
| VIX futures against option-implied value | Van Tassel, 3/2004-12/2018 | After spread: Sharpe 0.62 (2020 version; 0.73 in the 2019 draft) | Rolling estimates, no later test | not found | 16.7% at 10% volatility (2019 draft) | VX, stock hedge, live option data; minimum not found | Low to medium |
| Short-VIX funds | SVXY 3/2018-12/2026; SVIX 4/2022-12/2026; SVOL 6/2021-12/2026 | After: 10.2%, 9.2%, 5.1% a year. Sharpe 0.39 against 0.72; 0.37 against 0.58; 0.18 against 0.61 | Live | n/a | -62.2%; -79.3%; -33.5% | One share | High |
| Long-VIX funds as a hedge | VIXY and VIXM, 2/2011-12/2026 | After: -48.0%/yr; -17.6%/yr | Live | Eraker and Wu, about -30%/yr 2006-2013 | -100%; -96.5% | One share | High |
| S&P 500 risk reversal (RXM) | Cboe index, 2010-2026 | Before 8.5%/yr, mix 8.9%. After: not found | Rule-based index | Kozhan et al., same direction | -26.5% | One XSP pair, about $74,000 if cash-secured | High |
| Skew swap, variance hedged | Kozhan et al., S&P 500, 1996-2012 | 0.216% a month before costs, not significant (market risk hedged too) | In-sample | not found | not found | Option strip plus hedging; not practical | Medium |
| Stock term-structure straddles | Vasquez working paper, 1996-6/2007 | 19.6%/month before, 5.5% after quoted spread, nil at 1.25 times the spread | In-sample | O'Donovan and Yu find no strategy of this type survives | not found | Dozens of long and naked short straddles; minimum not found | Low |
| Index option calendar | Santa-Clara and Saretto, S&P 500, 1985-2002 | Best one 20%/month before. After: not found | In-sample | not found | not found | One XSP spread | Low |
| Earnings calendar | not found | not found | not found | not found | not found | not found | None |
| Earnings straddles, cheap against rich | Self-published, 36 US large caps, 2010-2025 | 2.8% of premium before, -0.8% after | Out-of-sample 2018-2025 | A 2014-2017 study is positive before costs only | not found | One straddle | Low to medium |
| Dispersion, 50 stocks | Open-code study, 1996-2024 | 1.385 points a month before, 0.030 after; -0.94 in 2020-24 | Rule fixed in advance | Driessen et al. 2009, same conclusion on costs | -169 points, against 10.5 earned | About $1.3 million short S&P notional | Medium |
| Dispersion, 5 stocks | Own, 2011-2026, Cboe volatility levels | Before 0.47 points a month (t 1.5), Sharpe 0.35 against 0.87. After: not found | Rule fixed in advance; stocks set by data | not found | Worst month -28.6 points | Five or six short XSP straddles, about $371,000 to $445,000 notional | Medium |
| Option momentum | Heston et al., US stocks, 1996-6/2019 | 3.64%/month before; not profitable at the full spread | In-sample | O'Donovan and Yu, none survives | not found | Many naked straddles; minimum not found | Medium |
| Implied against realised (stocks) | Goyal and Saretto, 1996-2005 | 16.1%/month before, 5.5% at 75% of the spread | In-sample | not found after publication | not found | Same | Low |
| Idiosyncratic volatility (stocks) | Cao and Han, 1996-2009 | About 2%/month at mid, about zero at the full spread | In-sample | not found after costs | not found | Same | Medium |
| Rich against cheap across up to 8 markets | Own, 4/2011-10/2026 | Before 1.18 points a month (t 1.6), Sharpe 0.40 against 0.85. After: not found | Rule fixed in advance | not found | Worst month -24.4 points (stale data, see section 4) | Several ETF straddles; minimum not found | Medium |
| **Short S&P 500, long Nasdaq-100 volatility** | Own, 2010-10/2026 | Before 0.70 points a month (t 3.6), Sharpe 0.96 against 0.92. After: not found | **Picked after the fact** | not found | Worst month -14.7 points | XSP and Nasdaq-100 straddles; minimum not checked | Low |
| Currency option ranking | City University paper, FX options | 34% of premium a month after costs, Sharpe 1.03 | In-sample | not found | not found | Mainly a dealer market; retail access not found | Low |

## 1. VIX futures and volatility products
- **The published rule.** Short the VIX future when it stands more than 0.10 points per remaining day above the VIX, hold five days, and hedge with S&P futures. Its Sharpe ratio was
  1.32 in 2012-2017, still below the S&P 500's 1.57 in those strong years, and -0.03 in 2018-2026 against 0.72. [E] Own ~ Entering a day later gives the same pattern (-$86 a trade since 2018). ~
  Over 2007-2026 its Sharpe ratio was 0.86 against about 0.65 for the S&P 500, or 0.59 if entered a day later. ~
- **The other side failed sooner.** Buying VIX futures in backwardation lost $198 a trade in 2012-2026, not significantly different from zero. [E] Own ✓ [C2]
- **Why shorting looks good and isn't special.** A short front-month position with 25% of capital had a stock beta near 1. After removing it, alpha was -3.5% a year (t -1.0). [E] Own ~
  Cheng finds the VIX futures premium falls or stays flat when risk rises, so the pay is lowest when the danger is highest.
  [E] ([Cheng 2019](https://econpapers.repec.org/RePEc:oup:rfinst:v:32:y:2019:i:1:p:180-227.)) ~
- **Products.** SVXY returned 10.2% a year and SVIX 9.2%, against 22.6% and 23.0% for an S&P 500 position leveraged to the same volatility. SVIX's figures depend heavily on the start month. [E] Own ✓n [C4]
  SVXY has targeted -0.5x since the close on 27 February 2018. It lists a 0.95% expense ratio, but that leaves out trading commissions and account fees; with them it was 1.18% in 2025.
  ([ProShares](https://www.proshares.com/our-etfs/strategic/svxy)) ✓n [C24] SVXY held only when three-month VIX was above VIX did worse still: 6.4% a year against 21.4%. [E] Own ~
- **5 February 2018.** The front future went from 15.62 to 33.23 in one session, about $17,600 on one short contract. A study of XIV and SVXY puts their one-day loss at more than 90%; the BIS puts XIV's at 84%.
  [E] Own and [Augustin, Cheng and Van den Bergen](https://rpc.cfainstitute.org/research/financial-analysts-journal/2021/volmageddon-failure-short-volatility-products) ✓n [C5]
  The BIS names the products' own end-of-day rebalancing as a key cause. [E] ([BIS](https://www.bis.org/publ/qtrpdf/r_qt1803t.htm)) ~
- **The best remaining published result** compares VIX futures with values implied by S&P options. Its Sharpe ratio after the bid-ask spread was 0.62 in 2004-2018 in the December 2020 version, down from 0.73 in the 2019 draft. Neither mentions commissions.
  [E] ([2020 version](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr953.pdf), [2019 draft](https://aeaweb.org/conference/2020/preliminary/paper/BNtnQeRe)) ✓n [C21] No test after 2018 was found, which is when the simpler rule stopped.

**"Shorting VIX futures in contango is a durable edge": not supported.** The simple versions trailed the mix over 2010-2026, and the refined version stopped in 2018.

## 2. Skew and term structure
- **The skew premium is real but it is the volatility premium again.** Kozhan, Neuberger and Schneider find it survives bid-ask costs on its own (1996-2012). Once variance and
  market risk are both hedged, only an insignificant 0.216% a month is left. [E] ([paper](https://openaccess.city.ac.uk/id/eprint/15209/1/RFS%20Skew%20Risk%20Premium%20with%20Kozhan%20and%20Schneider.pdf)) ✓n [C7]
- **The tradable record agrees.** RXM's alpha was 0.4% a year since 2010 (t 0.3), before costs. ✓ [C6] Selling a 5% out-of-the-money put alone made 5.0% a year against 6.5% for the mix. [E] Own ~
- **Vasquez's stock result is thin.** 19.6% a month fell to 5.5% after quoted spreads and was not significant at 1.25 times the spread. Only a secondary summary could be read.
  [E] ([Alpha Architect](https://alphaarchitect.com/2014/01/equity-term-structure-and-option-returns/)) ✓ [C8]
- **Calendars.** No study of index or stock option calendars after costs was found. The futures version, short the first and long the fourth VIX contract at 25% of capital each, made 4.4% a year against 11.1% for the mix. [E] Own ✓n [C9]
- **Earnings.** In a self-published study of 36 large caps, both buying and selling every earnings straddle lost after the spread, and a cheap-or-rich signal lost 0.8% out-of-sample (not significantly different from zero).
  [E] ([earnings-move-checker](https://raw.githubusercontent.com/ridders77/earnings-move-checker/main/README.md)) ✓ [C10] This tempers the vendor result in an earlier run (+36.7% for the cheapest fifth).

**"Expensive index skew is a tradable premium": half right.** You are paid for holding it, but no more than stock exposure pays.

## 3. Dispersion and correlation
- **The premium looks smaller, but the decline is not proven.** The open-code study puts implied minus realised correlation at 0.169 in 1996-1999 and 0.027 since 2020, and the latest interval includes zero. A 2026 preprint,
  read only as an abstract, finds a fall from 3.7 to 0.6 points that is not significant. [E] ([open-code study](https://raw.githubusercontent.com/petersifter/correlation-risk-premium/main/README.md), [preprint abstract](https://mail.scholarbro.com/p/338120-one-premium-in-four-disguises-volatility-arbitrage-implied-correlati)) ✓n [C13]
- **Own check, same direction.** Cboe's one-month index exceeded later realised correlation by 10.9 points in 2006-2011, 3.1 in 2012-2019 and -1.1 in 2020-2026. Only the first is significant. ✓n [C23] The basket is
  equal-weighted and made of today's survivors. The preprint says equal weighting alone can make the recent figure look negative, so read this as "near zero".
- **Costs.** Driessen, Maenhout and Vilkov already said in 2009 that the premium cannot be exploited with realistic frictions. [E] ([abstract](https://econpapers.repec.org/RePEc:bla:jfinan:v:64:y:2009:i:3:p:1377-1406)) ✓ [C12]
- **Can an individual do it?** The orders are possible; the size is the problem. With index and stock volatility exposure matched, one straddle in each of 50 large stocks needs about $1.3 million of short S&P notional.
  A five-stock version (AAPL, AMZN, GOOGL, GS, IBM) needs five or six XSP straddles, about $371,000 to $445,000. [E] Own ✓n [C22]
  That version made about $437 a month before costs, with a worst month of about -$26,700. [E] Own ~
- **Cheaper forms.** Five stocks earned 0.47 points a month before costs, not significant (t 1.5). ✓ [C14] No launched dispersion future and no US dispersion or correlation ETF was found. Cboe had only planned a future as of 2024. ~
  Absence from searches is not proof. No sector-ETF test was found.

**"Dispersion is only for institutions": right about size, but it misses the main point.** That study's trade lost money after quoted spreads from 2015 even at full size.

## 4. Cross-sectional and cross-asset signals
- **Costs decide.** Option momentum is not profitable at the full quoted spread. Versions built to save costs are profitable when only part of the spread is paid, but not significantly
  so at the full spread. Before costs, margin cuts the returns by 50% to 55% (1996 to June 2019).
  [E] ([Heston et al.](https://www.acem.sjtu.edu.cn/sffs/2021w/pdfs/3.pdf)) ✓n [C16]
- **The liquid names are the weak ones.** Among delta-hedged calls on S&P 500 stocks, 1996 to August 2023, 18 anomalies averaged -0.10% a month before costs and 4 of 18 were significant. [E] ([Garcia-Ares and Muravyev](https://fmai.memberclicks.net/assets/docs/Derivatives2025/GarciaAres.pdf)) ✓n [C17]
- **What retail pays.** Quoted spreads averaged 12.6% and effective spreads 6.6% on retail trades in options under a week to expiry (November 2019 to June 2021, so not a current figure). [E] ([Bryzgalova et al.](https://lbsresearch.london.edu/id/eprint/2827/1/The%20Journal%20of%20Finance%20-%202023%20-%20BRYZGALOVA%20-%20Retail%20Trading%20in%20Options%20and%20the%20Rise%20of%20the%20Big%20Three%20Wholesalers.pdf)) ✓ [C20]
- **Some published results used information not available at the time.** [E] ([Rice Business on Duarte et al.](https://www.business.rice.edu/wisdom/when-research-promises-impossible-investors-pay-price)) ~
- **Across markets.** Selling the two richest and buying the two cheapest of up to eight markets made 1.18 points a month before costs, with a Sharpe ratio of 0.40 against 0.85. [E] Own ✓n [C19]
  Silver and gold-miner volatility data are missing from early 2022 to 2025, so 42 of 187 months used six or seven markets, and the worst month (February 2022) used stale entries for those two.
  Selling the two richest without buying anything had a Sharpe ratio of 0.99 before costs, but that is outright option selling (R08's subject) and lost 71 points in its worst month. Own ~
- **The one lead.** Selling S&P 500 variance and buying Nasdaq-100 variance made 0.70 points a month before costs (t 3.6), Sharpe 0.96 against 0.92. In 2015-2019 it averaged 0.37 points and was not significant. [E] Own ✓ [C18]
  Three cautions: a cost of 0.03 points a month is enough to lose the tie with the mix; it was picked from more than a dozen trades; and index-level variance cannot be bought with one straddle. Its low stock beta is the
  attraction: alpha was 0.75 points a month (t 2.9), which is the cost budget a real test would have. ~

**"Most published option anomalies survive costs": not supported.**

## 5. What changes with account size
| | $25,000 | $100,000 | $500,000 |
|---|---|---|---|
| VIX futures | Mini contract (VXM, $100 a point) fits; exchange margin was $888, against $8,880 for VX ✓ [C25] | VXM or one VX | VX |
| One day like 5 Feb 2018, 25% short | About -$7,000 | About -$28,000 | About -$141,000 |
| XSP pair (skew or S&P against Nasdaq) | Defined-risk spreads only in practice [O] | One pair, on margin | Several |
| Dispersion | Not feasible beyond one or two stocks | Too small for one lot in five stocks [O] | Five stocks possible; 50 is not |
| Portfolio margin (R02) | No | No, starts at $110,000 to $125,000 | Yes, but not in an IRA |

The 2018 row is Own ~: a 28.2% loss of capital for a short front position of 25% notional.

## Where sources disagree
| Question | Position A | Position B | When each holds |
|---|---|---|---|
| Is VIX futures pricing exploitable? | Simon and Campasano; Van Tassel: yes, after spread | Aragon, Mehra and Wahal: VIX futures "are themselves unpredictable" ([abstract](https://ideas.repec.org/p/nbr/nberwo/24575.html)) ~ | Yes on data ending 2011 to 2018 with a basis or option-implied signal. Own results since 2018 side with B |
| Does dispersion pay after costs? | Schneider and Stubinger, 2000-2017: 14.5% a year hedged, 26.5% unhedged ✓n [C15] | Open-code study and Driessen et al.: no | A assumes 10 basis points per straddle and 2.5 per stock hedge. B charges quoted spreads |
| Is the correlation premium gone? | Bawa 2026: -1.86 points in 2022-2026 ✗ | 2026 preprint: near zero, decline not significant | Depends on how realised correlation is weighted. Neither finds a reliable premium since 2020 |
| Do option anomalies survive costs? | Zhan et al.: Sharpe above 2 after costs ✗ | O'Donovan and Yu: none of 24 | A was read only in a search summary, and its cost level was not checked |

## Outdated or superseded material
- Anything treating SVXY as a -1x fund: -0.5x since February 2018. XIV was closed after 5 February 2018.
- Simon and Campasano's profits (2007-2011): no longer present in 2018-2026.
- Dispersion returns quoted from the 1990s: the open-code study finds a clear after-cost profit only before 2005.

## Method and limitations
- Six `researcher` agents (four, then two), one brief review, five claim-verifier batches, 11 claims supported, 14 narrowed, 0 rejected. The run was paused by the user and restarted on 2026-12-30.
- **Own option results use Cboe volatility indexes, not option quotes.** They ignore spreads and assume variance can be traded at the index level. That flatters the seller. Real quotes (ORATS, see R03) are the next step.
- **Own VIX futures costs are an assumption** (0.03 points a side). It fits a median spread of one tick, $50 a contract, reported for data to 2018 ([Van Tassel 2020](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr953.pdf)) ~. At 0.06 every VIX futures trade here looks worse.
- **Crash exposure.** With a separate slope for falling markets, RXM and put selling show positive alpha (t 2.5 and 3.0 since 2010). That means they lose more in falls than their average beta suggests. It is not a gain the trader
  can lock in, because hedging those falls costs premium. Own ~
- **Not tested against the mix:** trades known only from papers without a daily series. That covers stock-option signals, skew swaps, option calendars and earnings trades.
- **Selection.** Many trades were tried, so the best one is flattered. That applies most to the Nasdaq pair.
- **Blocked or thin:** nber.org, jpm.pm-research.com, asu.elsevierpure.com, papers.ssrn.com, spglobal.com, press.spglobal.com, bloomberg.com, repec.cepr.org, cnbc.com, etfexpress.com, github.com pages (raw files worked), msbfile03.usc.edu, run.unl.pt, cboeoptions.com,
  some cdn.cboe.com methodology files, and the issuer pages for VXX and SVIX. Effects: Vasquez and Aragon et al. were not read in full, and listed fees for SVIX (1.47%), UVIX (2.19%) and VXX (0.89%) come from a third-party site ~.
- **Not searched or not found:** single-stock skew trades, Bali and Murray, Faria et al. after costs, sector-ETF dispersion, retail spreads on VXM.

## Open questions
- Does the S&P 500 against Nasdaq-100 trade keep any of its 0.75 points a month after real bid-ask quotes? A test on ORATS data would settle it.
- Why did the VIX basis rule stop in 2018: fewer short-volatility products, or more traders using it?
- Do option calendars earn anything after costs? No study was found.
