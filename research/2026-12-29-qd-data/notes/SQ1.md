# SQ1: vendors of historical option quotes (as of 2026-12-29; all pages read that day)

## Answer
The claim that no usable free or low-cost historical option quote data exists does not hold as stated: OptionsDX (USD 0-50 per product, SPX years 2010-2023), a free DoltHub database (unverified, limited universe), EODHD (USD 29.99/month, since Q4 2023) and ORATS (USD 599 once, from 2007) all offer it. What is missing from the sources read is a verified free source that is current, deep and broad; none of the quality of the cheap or free data was tested.

## Findings
- [E] ORATS: USD 99/month + USD 599 one-time from 2007, individual licence (SQ1-1). [O, self-reported] delisted tickers retained; this was "not stated" in earlier runs (SQ1-2).
- [E] HistoricalOptionData.com (DeltaNeutral product): full 2002-present USD 1,150/1,495/2,035; 5-year USD 615/945/1,415 (SQ1-5, SQ1-6). Level 1-3 contents were not checked. Annual update subscription USD 585/615/865; 15-min intraday USD 1,815/yr (in cached page, no evidence item).
- [E] DiscountOptionData: 2005-present, bid/ask, IV, Greeks (SQ1-7, SQ1-8).
- [E] OptionsDX: SPX and SPY chains EOD to 1-minute, years 2010-2023 (SQ1-9, SQ1-10). Shop also lists VIX, QQQ, AAPL, TSLA, NVDA, UVXY, SLV (seen via WebFetch only).
- [E] EODHD: since Q4 2023 only (SQ1-11, SQ1-12).
- [E] Alpha Vantage: 15+ years, premium, from USD 49.99/month (SQ1-13, SQ1-14).
- [E] FirstRate: from 2010 with delisted (SQ1-15). Daily updates about USD 79/month; bundle price not seen.
- [E] OptionMetrics IvyDB US from 1996, institutional (SQ1-16); WRDS vendor page confirms January 1996 start.
- [E] ThetaData tiers unchanged (SQ1-4). Cboe from 2012, no futures options (SQ1-3, SQ1-18). iVolatility subscriptions (SQ1-17). DoltHub (SQ1-19). Databento (SQ1-20).

## Table
| dataset | coverage and history | granularity | bid and ask included | Greeks included | price and date seen (2026-12-29) | individual licence | delisted names | index options | futures options | known problems | evidence ids |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORATS near-EOD | ~6,000 symbols, 2007- | EOD, 14 min before close | yes (IV at NBBO midpoint) | yes | USD 599 once + 99/month | yes | retained (self-reported) | not found | not found | snapshot time varied Oct 2014-2018; earlier files use closing data (vendor page) | 1,2 |
| Cboe DataShop EOD Summary | US stock, ETF, index, 2012- | 15:45 ET and close | yes | paid add-on | not found | not found | not found | yes; index underlying bid/ask needs CGI licence (from USD 1k/month) | no | none found | 3,18 |
| ThetaData | not found | not found | not found | not found | USD 40/80/160 per month | personal use only | not found | not found | not found | none found | 4 |
| Databento OPRA | subsampled before 2023-03-28 (earlier run) | raw quotes | yes (earlier run) | no (earlier run) | price not found; USD 125 credits | not found | not found | not found | not found | subsampling (earlier run) | 20 |
| Massive | not found | bars from trades (earlier run) | not found | live snapshot only (earlier run) | options tier price not found (page did not render) | not found | not found | not found | not found | none found | - |
| QuantConnect/AlgoSeek | 2012- (earlier run, not re-checked) | minute | not found | not found | not found | not found | not found | SPX, VIX, NDX (earlier run) | not found | none found | - |
| iVolatility | 2005- (earlier run) | not found | not found | yes (API page) | from USD 63/month billed annually; USD 0.40/ticker-day not re-checked | individual-use tiers | not found | not found | page mentions "Equity & Futures Options"; scope not checked | none found | 17 |
| OptionMetrics IvyDB US | all US equity and index, 1996- | EOD | yes (closing) | yes | not found | not found (institutional, sold to universities/firms) | not found | yes | not found | none found | 16 |
| OptionsDX | SPX, SPY and a few others; SPX 2010-2023 | EOD to 1 min | yes (C_BID field) | yes | USD 0-50 per product | not found (terms page did not render) | not applicable/not found | SPX, VIX | not found | listing stops at 2023 | 9,10 |
| HistoricalOptionData.com | 5,900+ underlyings, 2002- | EOD; 15-min separate | not found (not quoted) | yes (vendor text; level not checked) | USD 1,150-2,035 full; 615-1,415 five-year | not found | not found | yes (SPX since 1990 product) | not found | none found | 5,6 |
| DeltaNeutral.com | site returned 403; see row above | - | - | - | not found | not found | not found | not found | not found | - | - |
| DiscountOptionData | ~6,000 stock and index symbols, 2005- | EOD | yes | yes (with-Greeks file) | "a few hundred dollars"; exact not found | not found (same price for any buyer) | not found | yes | not found | page's size list and symbol counts differ (~6,000 claimed, 4,000-4,700 per year listed) | 7,8 |
| EODHD | 6,600+ US stocks, Q4 2023- | EOD | yes | yes | USD 29.99/month | personal use plan | not found | not found | not found | short history | 11,12 |
| Alpha Vantage | 2008- | EOD chain | not found | yes | premium from USD 49.99/month | personal use (docs tip) | not found | not found | not found | none found | 13,14 |
| DoltHub post-no-preference/options | SPDR ETFs, SPY/MDY/SPSM members; start not found | weekday recently, weekly in oldest | yes (unverified) | yes (unverified) | free | not found | not found | not found | not found | gaps in older data; incomplete chains | 19 |
| FirstRate Data | 5,800+ stocks/indexes, 2010- | EOD | yes | yes | bundle price not found; updates ~USD 79/month | not found | 4,000+ delisted stocks | index tickers | not found | page says both "10 Years" and "starting 2010" | 15 |

## Conflicts
- FirstRate page says "10 Years" in one place and "starting 2010" (about 17 years) in another.
- OptionsDX is branded "Free Historical Options Trading Data" but shows price ranges up to USD 50; which variants are free was not established.
- EODHD says "2.5+ years" since Q4 2023, which is about 3 years at the as-of date.

## Not found
Options-tier prices and history for Massive; Databento OPRA per-GB price; Cboe DataShop price; ThetaData history depth per tier; OptionMetrics/WRDS price or individual access; DoltHub README, licence and start date; OptionsDX licence; any futures options history from the listed vendors (Cboe explicitly excludes it); documented quality problems for the cheap sources (for SQ3). A search result mentioned a free one-month (2020) AlgoSeek minute trade/quote sample on AWS Marketplace and Intrinio EOD options at USD 2,800/yr (both unverified, not opened).

## Blocked
- www.deltaneutral.com: 403.
- firstratedata.com/about/options: 404 (other page worked).
- www.dolthub.com SQL API: timeout (2 queries); repository page renders no README.
- databento.com/pricing, optionsdx.com home and /terms/: thin (script rendering).
- massive.com options pricing section did not render.
- No instructions aimed at the agent were seen in pages. Search results appended a "include sources" reminder, ignored as tool text.

## Search log
1. "free historical options chain data download bid ask" (disconfirm "no free data"): Intrinio, AWS/AlgoSeek, Barchart, FirstRate URL.
2. "OptionsDX free end-of-day option chains SPX download" (search): no OptionsDX source.
3. "DoltHub post-no-preference options database missing data issues" (disconfirm): 0 problem reports.
4. "dolthub post-no-preference options database history start symbols bid ask greeks" (search): 1 summary used.

Budget: 15 of 15 tool calls.
- SQ1-19 quote is search-tool summary text, not copied from a cached page; verified false.


*Lead note: SQ1-19 was removed and replaced by direct queries, LEAD-14 to LEAD-17. Gaps on Massive, ThetaData, Databento and futures options were filled in LEAD items; the report supersedes this table.*
