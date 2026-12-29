# Map of quant derivatives trading (set run R01)

*Research run `research/2026-12-26-qd-landscape/` · as of 2026-12-29 · tier: STANDARD*

**For:** a US individual trading their own money through a retail broker, able to code, open to buying
and selling options and trading futures. **Decides:** which of runs R02 to R19 to keep, drop or reorder.

Tags: [E] measured result or documented rule · [O] opinion or judgement · ✓ checked by an independent
claim-verifier · • quote matched to the original page, not independently verified · ~ unverified.
Rs 1 lakh = 100,000 rupees; Rs 1 crore = 10 million rupees. FY26 is the Indian fiscal year to March 2026.

## Answer
Individuals lose on average in every market where we found measured results. The large, steady profits
found belong to firms that win on speed and volume. No strategy family in this map has clean,
recent, after-cost evidence of beating a plain index holding for an individual. Three are still worth
deeper work: **option selling (R08), systematic futures (R10) and, with less evidence so far,
volatility relative value (R09)**. Costs (R16), testing (R15) and loss control (R18) matter at least as
much as the choice of strategy. Rates and credit (R12) and crypto (R13) can be dropped for now. [O]

## Top findings
1. **Most individual derivatives traders lose, and options are worse than futures.** In India in FY26,
   87.7% of individuals lost money after costs: 87.7% in options and 66.0% in futures. [E] ✓
   ([SEBI](https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233506209.pdf))
2. **Option sellers lose less often but much bigger.** In a SEBI sample, 43.8% of 105 mainly-selling
   traders lost money against 89.9% of 4,634 pure buyers. Yet sellers averaged a net result of about
   -Rs 51.7 lakh each, against -Rs 1.28 lakh for buyers. The seller group is small. [E] ✓
   ([SEBI, Table 5](https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233601328.pdf))
3. **Selling index puts has trailed simply holding the index.** From January 2007 to November 2026 the
   Cboe PutWrite index returned 7.0% a year with a Sharpe ratio of 0.5, against 10.6% and 0.59 for the
   S&P 500. Its worst drawdown was smaller: -32.7% against -50.9%. In 2016 to 2025 it won only in
   2022. The index is theoretical and may omit trading costs. [E] ✓
   ([Cboe factsheet](https://cdn.cboe.com/resources/indices/factsheet/CboeGlobalIndices_PUT-Index.pdf))
4. **The extra return from selling index options faded after about 2010.** Index option alphas became
   indistinguishable from zero between about 2010 and the end of the data in December 2022. The authors
   say a premium for variance risk remains, but no larger than its market exposure implies. [E] ✓ (narrowed)
   ([Dew-Becker and Giglio, 2025](https://www.chicagofed.org/-/media/publications/working-papers/2025/wp2025-17.pdf))
5. **Trend following is alive but very uneven.** The SG Trend Index fell 20.4% from May 2024 through May
   2025, its second-largest drawdown since 2000. Its trailing 12-month return was +24.37% by April 2026. [E] ✓
   ([Cambridge Associates](https://www.cambridgeassociates.com/insight/does-trend-followings-recent-struggle-signal-that-the-strategy-is-structurally-broken/),
   [Top Traders Unplugged](https://www.toptradersunplugged.com/trend-following-performance-report-april-2026/))
6. **OTC swaps are effectively closed to this trader.** Below the eligible contract participant level
   (for an individual, generally more than USD 10 million in discretionary investments, or USD 5 million
   when managing a risk), swaps may be entered only on a designated contract market. [E] ✓
   ([7 U.S.C. 2(e)](https://www.law.cornell.edu/uscode/text/7/2), [1a](https://www.law.cornell.edu/uscode/text/7/1a))

## Who makes and loses money

| Participant | Market and period | Measured result | Paid for, or loses on |
|---|---|---|---|
| Individuals, India | Equity derivatives, FY26 | 87.7% lost; Rs 91,685 crore net loss as a group [E] ✓ share, • amount | Buying options and paying costs |
| Option sellers, India | SEBI sample, FY26 | 43.8% lost, but large average net loss [E] ✓ | Collect premium; hit by rare large losses |
| Retail, US futures | One large broker, 36,538 accounts, Feb 2021 to Nov 2022 | Median loss roughly USD 100 to 200 per trading event; 60th percentile about broke even [E] ✓ (narrowed) | Not established |
| Retail, Brazil index futures | Starters 2013 to 2015 who lasted 300+ days | 97% lost [E] ✓ | Not established |
| Retail, S&P 500 same-day options | Feb 2021 to Sep 2023 | Lost overall. Single-leg, upfront-premium and high-volatility trades drove it; multi-leg and premium-collecting trades did better, though multi-leg still lost in aggregate [E] ✓ (narrowed) | About 60% of daily losses were transaction costs • |
| Proprietary firms, India | FY26 | Rs 44,483 crore gross; the top 10 earned 74.5% of it [E] • | Source of edge not established |
| Option market makers, Korea | KOSPI 200, Jan 2010 to Jun 2014 | Profitable on 74% of days; average Sharpe ratio 5.8 to 11.3 depending on method [E] ✓ | Many small trades, fast inventory turnover; kept about 12% of the half-spread |
| High-frequency firms | E-mini S&P 500, two years from Aug 2010 | Median Sharpe ratio 4.3, revenue concentrated in a few firms [E] ✓ | Speed |

Sources, in row order: SEBI (above) · SEBI (above) ·
[CFTC staff](https://www.cftc.gov/sites/default/files/2024-02/Retail_Traders_Futures_V2_website_ada.pdf) ·
[Chague and co-authors](https://econpapers.repec.org/paper/spawpaper/2019wpecon47.htm) ·
[Münster study](https://wp.lancs.ac.uk/fofi2024/files/2024/04/FoFI-2024-146-Leander-Gayda.pdf) · SEBI (above) ·
[Korean market makers](https://fmai.memberclicks.net/assets/docs/Derivatives2025/Muravyev.pdf) ·
[Baron, Brogaard and Kirilenko](https://www.cftc.gov/idc/groups/public/@economicanalysis/documents/file/oce_riskandreturn0414.pdf).

What this means [O]: the intermediaries' edge comes from speed and thousands of small trades, which
this trader can't copy. India's figures come from a different market with different rules, so use
them as a warning about payoff shape, not as a US loss rate.

## Strategy families and the state of the evidence

| Family | What was found | Verdict for this trader [O] | Run |
|---|---|---|---|
| Selling options | Findings 2 to 4. From 1986 to 2015 PutWrite slightly beat the S&P 500 (10.13% against 9.85% a year) • ([Cboe](https://ir.cboe.com/news/news-details/2016/New-Study-On-Weekly-Monthly-SP-500-PutWrite-Indexes-Released-01-27-2016/default.aspx)), but not since 2007 ✓ | Reachable, contested, loss control decides it | R08 |
| Volatility relative value | Only a second-hand claim that dispersion returns fell after 2000 ~ | Evidence not established here | R09 |
| Futures trend | Finding 5. AQR reports consistent profits back to 1880 • (it runs such strategies) ([AQR](https://www.aqr.com/insights/research/journal-article/a-century-of-evidence-on-trend-following-investing)). A critique finds little evidence contract by contract • (read second-hand) | Reachable through small contracts; long bad spells | R10 |
| Futures carry | Predicts returns across many asset classes; bad periods coincide with global recessions • ([Koijen and co-authors](https://www.nber.org/papers/w19325)) | Worth testing alongside trend | R10 |
| Stock-option return prediction | Best model 0.50% a month at the full quoted spread with hedging costs; 0.35% and not statistically significant once margin is added ✓ (corrected) ([working paper](https://libra.unine.ch/server/api/core/bitstreams/22f02a64-96bf-4bdb-801d-6734fce4f7c7/content)) | Too thin for retail costs unless execution is good | R09, R14 |
| Order-flow and dealer-hedging signals | Statistically real in the studies, but reported before costs • ([flow](https://ar5iv.labs.arxiv.org/html/2201.09319), [gamma](https://www.alexandria.unisg.ch/server/api/core/bitstreams/5a99db31-0d37-4f86-9502-8cb0f3bff4fe/content)) | Context, not a stand-alone strategy | R11 |
| Market making, fast arbitrage | Table above. The arbitrage window studied fell from 97 to 7 milliseconds in 2005 to 2011 while its profitability held • ([Richmond Fed](https://www.richmondfed.org/publications/research/econ_focus/2015/q3/research_spotlight)) | Not available | R11 |
| Crypto carry | Up to 60% a year at times ([BIS](https://www.bis.org/publ/work1087.htm)); 4.1% to 5.1% on 25 Nov 2026 ✓, which the source calls close to a Treasury bill ([KuCoin](https://www.kucoin.com/blog/us-treasury-yields-surpass-bitcoin-futures-yields-as-btc-basis-trade-loses-appeal-in-november-2026), an exchange quoting a data firm) | Little reward for the risk now | R13 |
| Machine learning | For stock strategies, costs, fading and recent markets cut performance about 57% on average; the best models stayed profitable • ([AEA 2025 paper](https://www.aeaweb.org/conference/2025/program/paper/TihddefB)) | A tool, not a source of return | R14 |

## Products: size and access
Sizes use different measures, so compare only within a row's own measure.

| Product | Size | Open to this trader? |
|---|---|---|
| US listed options | 15.2 billion contracts in 2025 • ([Cboe](https://www.cboe.com/insights/posts/the-state-of-the-options-industry-2025)) | Yes, once the broker approves the account for a specific options level • ([FINRA](https://www.finra.org/investors/investing/investment-products/options)) |
| SPX options; VIX options | 970.6 million; 215.6 million contracts in 2025 • ([Cboe](https://ir.cboe.com/news/news-details/2026/Cboe-Global-Markets-Reports-Trading-Volume-for-December-and-Full-Year-2025/default.aspx)) | As above; product-level rules not checked |
| Listed futures and options worldwide | 119.29 billion contracts in 2025, down 42.2%, mostly from equity contracts • ([FIA](https://www.fia.org/fia/articles/etd-volume-december-2025)) | US-listed futures: yes in practice, since 36,538 retail accounts appear in the CFTC study; formal rules left to R02 |
| Bitcoin perpetuals | Not found for US venues | Newly possible: the CFTC let Kalshi list one as a futures contract in May 2026 • ([law-firm summary](https://www.troutmanfinancialservices.com/2026/06/cftc-clears-a-path-for-onshore-crypto-perpetual-futures/)) |
| Single-stock perpetuals | Not found | Permitted from November 2026; trading not confirmed • ([CFTC](https://www.cftc.gov/PressRoom/PressReleases/9319-26)) |
| Event contracts | More than 300,000 contract prices studied | Open, but the average return on Kalshi was -22% after fees, in data to April 2025 ✓ ([study](https://www.ifo.de/DocDL/cesifo1_wp12122.pdf)) |
| OTC derivatives | USD 844.6 trillion notional at end-2025, of which rates USD 669.5 trillion • ([ISDA, from BIS data](https://www.isda.org/a/rGkiE/Key-Trends-in-the-Size-and-Composition-of-OTC-Derivatives-Markets-in-the-Second-Half-of-2025.pdf)) | Effectively no (finding 6). Retail currency contracts have their own exception • |

## What to do with the run list [O]

| Run | Verdict | Reason |
|---|---|---|
| R02 market structure | Weight heavily | Access, margin and assignment decide what is possible; not answered here |
| R03 data | Normal | Needed before any test |
| R04 pricing models | Normal, keep it short | Nothing here suggests model choice is the constraint |
| R05 surface | Normal | Needed only if R09 proceeds |
| R06 volatility forecasting | Normal | Matters if selling is made conditional on a forecast |
| R07 hedging | Normal | Same condition as R05 |
| R08 option selling | **Weight heavily** | Most reachable and most contested (findings 2 to 4) |
| R09 relative value | Normal | Evidence gap here is large |
| R10 systematic futures | **Weight heavily** | Reachable; long record; live index data exist |
| R11 flow and market making | Discount | Explains the counterparty; not a strategy for this trader |
| R12 rates and credit | **Drop for now** | OTC closed; listed rate futures fit in R10 |
| R13 crypto | **Drop for now** | Carry near Treasury-bill levels; revisit if it widens |
| R14 machine learning | Discount | After-cost results are thin; do it after R08 to R10 |
| R15 backtesting | **Weight heavily** | Results flip with cost and margin assumptions |
| R16 execution costs | **Weight heavily** | About 60% of retail same-day option losses were costs |
| R17 tech stack | Normal, last | Depends on what survives |
| R18 risk and capital | **Weight heavily** | Seller losses are rare and large (finding 2) |
| R19 synthesis | Keep | |

No extra run is needed. Cross-sectional stock-option strategies had no named home in the plan, but the R09
and R14 prompts already cover them. Currency options are the one uncovered product and look low priority.

**Suggested order:** R02, R03, R08, R10 and R16 first; then R15 and R18; then the rest that survive.

**Account size:** this run found nothing that separates USD 25,000, 100,000 and 500,000. R02, R10 and
R18 must answer it.

## Where sources disagree
| Question | Position A | Position B | When each holds |
|---|---|---|---|
| Does put selling beat the index? | Slightly, 1986 to 2015, with lower volatility (Cboe) | No on return or Sharpe ratio, 2007 to 2026 (same provider) | Depends on the period. The later one is dominated by a strong bull market |
| Is the volatility premium gone? | Alpha near zero, about 2010 to 2022 | A premium remains (same authors) | Both: what remains is payment for market risk, which an index fund also earns |
| Do retail sellers win? | Win more often (SEBI); premium-collecting trades do better (Münster) | Lose more in total (SEBI) | Win rate against size of loss |
| How bad are US retail option losses? | 5% to 9% around earnings • ([MIT Sloan](https://mitsloan.mit.edu/ideas-made-to-matter/retail-investors-lose-big-options-markets-research-shows)) | "Relatively small" in a trader-level study ~ | Event trades against all trades |
| Does trend work? | Long backtests and live indexes | Weak contract by contract | Portfolio against single market |

## Outdated or superseded material
- "Perpetual futures are unavailable to US residents": no longer true since May 2026.
- The Brazilian, Korean and E-mini results use data from 2010 to 2015 or so. Treat them as structure, not current levels.
- A widely quoted 0.67% a month for machine-learning option trading appears in that paper's
  introduction, but not in its results table. The November report on long-dated options also used it.

## Method and limitations
- 3 researchers at 15 calls each, 3 claim-verifiers, and about 45 further page fetches and searches by the orchestrator.
- 15 key claims were checked: 11 supported, 3 narrowed, 1 contradicted and corrected.
- SEBI's prose disagrees with its own table: it calls Rs 51.7 lakh a loss "per loss-making trader" and
  gives a sellers' total ten times the table's. The arithmetic supports the table, which is used here.
- Not reachable: ssrn.com, sec.gov, cmegroup.com, theocc.com, Wiley, hkubs.hku.hk, repository.hku.hk and
  iris.unibs.it. So the "relatively small" US loss result, a Taiwan futures study and the dispersion claim are unverified.
- Not found: US market-maker or wholesaler profits, account-level returns of US option sellers, the
  cost of protection to institutions, and a review of the cross-section of option returns.
- Most evidence is from working papers, and index returns are not investable results.

## Open questions
- Can option selling beat the index after costs if sized for the worst case, or sold only when a forecast says so? (R06, R08, R18)
- What is the smallest account that can run a diversified futures program? (R10)
- What do US option sellers actually earn, by account? No data found.
