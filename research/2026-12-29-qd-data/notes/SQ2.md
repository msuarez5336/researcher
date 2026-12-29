# SQ2: futures, volatility indexes, rates, dividends, positioning (as of 2026-12-29)

## Answer
Free official sources cover CFTC positioning, VIX index history from 1990, VX futures data from 2013, and Treasury/H.15 rates. Multi-market futures history by contract, and deep dividend data, came from paid vendors, though most vendor prices could not be read from their own pages. On free continuous futures: one study found the roll-date rule immaterial for stock index futures returns, but that does not cover commodities, adjustment method or price-level signals.

## Findings
- [E] COT: Tuesday data, Friday 3:30 pm ET release (SQ2-1). Legacy from 1986 (SQ2-2); Disaggregated and TFF from Sept 2009 (SQ2-3). The publicreporting.cftc.gov page links API help for the COT datasets (cached, no item).
- [E] VIX daily closes 1990 onward (SQ2-4). The same page names VVIX, VIX9D, OVX and GVZ among other indices.
- [E] VX futures price/volume detail 2013 to current (SQ2-5); the page also links a 2004-2013 volume and open interest archive (not price).
- [E] Treasury par yields are from indicative quotes about 3:30 PM (SQ2-6); H.15 posts 4:15pm business days (SQ2-7).
- [E] Norgate: individual and continuous contracts, ~1980 on (SQ2-8, SQ2-9). Portara: four adjustment choices, individual contracts (SQ2-10).
- [E] Databento CME Standard USD 179/month as of April 2025 (SQ2-11); corporate actions from USD 299/month (SQ2-12), above the under-100 tier.
- [E] EODHD dividends to 1970 for long payers; free plan 1 year (SQ2-13, SQ2-14).
- [E] Roll date: no significant differences, stock index futures (SQ2-15). An unadjusted gap distorts P&L (SQ2-16).
- [O] Adjustment method has trade-offs; which to use depends on the task (SQ2-17).

Pitfalls (reasoning, not sourced beyond the items above): back-adjusted price levels are not traded prices, so level or percentage rules should be computed from individual contracts or a ratio-adjusted series.

## Conflicts
- SQ2-15 (roll date does not matter) applies only to stock index futures return series and roll-date criteria. SQ2-16/17 concern unadjusted gaps and adjustment method, which is a different choice. Not a direct contradiction.
- Norgate price: apis.io says about USD 270/year (SQ2-19); a search snippet of a NexusFi listing showed USD 30/month (not cached, unverified). The vendor page showed no price.

## Table
| dataset | what it covers and history | granularity | individual or continuous | free? price and date seen | licence limits | known problems | evidence ids |
|---|---|---|---|---|---|---|---|
| CFTC COT | positioning; legacy 1986+, Disaggregated/TFF Sept 2009+ | weekly | not applicable | free (official download), 2026-12-29 | not found | 3-day lag or more on holidays | SQ2-1,2,3 |
| Cboe VIX history | VIX 1990+; other vol indexes listed | daily close | index | free public page, 2026-12-29 | not found (page links "Use of Content" terms, not read) | not found | SQ2-4 |
| Cboe CFE VX | VX price/volume 2013+ | daily (not confirmed) | individual (not confirmed from cached text) | public page, 2026-12-29 | not found | pre-2013 price history not found | SQ2-5 |
| Treasury par curve | daily par yields; start year not found | daily | curve | free, 2026-12-29 | not found | indicative quotes, par not zero yields | SQ2-6 |
| Fed H.15 | selected rates; history depth not found | daily | series | free, 2026-12-29 | not found | not posted on holidays | SQ2-7 |
| Norgate futures | about 100 markets, 11 exchanges, ~1980+ | daily (settlement) | both | paid; vendor price not found; apis.io ~USD 270/12 months (third party), 2026-12-29 | not found | only arithmetic back-adjustment | SQ2-8,9,19 |
| Portara (CQG) | daily from 1899, intraday from about 1987 (self-reported) | daily, intraday, tick | both | paid; price not found | not found | not found | SQ2-10 |
| Databento GLBX.MDP3 | CME Globex; history start not found | intraday/tick (and history) | not found | USD 179/month Standard (2025 post); USD 125 new-user credit on dataset page, 2026-12-29 | live exchange licence fees passed through | CME only | SQ2-11 |
| Databento corporate actions | dividends, splits, etc. | event | not applicable | from USD 299/month | not found | not found | SQ2-12 |
| EODHD dividends/splits | to 1970 for long US payers | event | not applicable | free plan 1 year; paid plans list from USD 19.99/month on pricing page (which plan includes full dividend history not confirmed), 2026-12-29 | "Personal use" plans | not found | SQ2-13,14 |
| FirstRate Data | bundles include ES, NQ, CL, GC, ZN, VX futures | not found | not found | one-time price not found; updates about USD 79/month, 2026-12-29 | not found | not found | SQ2-18 |
| CSI Data | world markets "back to the first day of trading" (self-reported) | daily (not confirmed) | not found | home page shows USD 20 trial, "from USD 25/mo" and "USD 99/yr" for named products; which data each buys is unclear | not found | not found | none |
| Tick Data | futures, options, forex, stocks | tick/intraday | not found | price not found | not found | not found | none |
| QuantConnect futures / VIX futures | pages cached but content did not render | not found | not found | not found | not found | not found | none |

## Not found
- Measured effect of adjustment method (arithmetic vs ratio vs unadjusted) on strategy returns or signals; commodity roll-rule sensitivity study.
- Vendor-page prices for Norgate, Portara, Tick Data, FirstRate one-time purchase; current Databento pricing page.
- A free long-history dividend source.
- OptionMetrics-style or option-implied dividend sources (not searched).

## Blocked
- databento.com/pricing: thin (no content). firstratedata.com/b/4/futures and /b/2/futures: 404 (guessed category URLs, not a refusal). csidata.com/?page_id=20: 404.
- firstratedata.com/b/49 text was already in the shared page cache (fetched by another worker); used for SQ2-18.
- No page content contained instructions aimed at the agent that were acted on.

## Search log
1. continuous futures roll adjustment effect (disconfirm): Quantpedia, TradeStation, arXiv; no measurement.
2. free dividends / corporate actions API (search): EODHD, Databento, others.
3. Carchano Pardo / Masteika (disconfirm): 2 new papers.
4. commodity momentum sensitivity to roll construction (disconfirm): no direct study; an AUT working paper snippet reports no significant roll-day effect (not cached).
5. Norgate / Databento price (search): apis.io third-party price only.

Other sub-questions: firstratedata.com/b/49 is an options data bundle page (SQ1).
