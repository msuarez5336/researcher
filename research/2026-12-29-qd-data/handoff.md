# Handoff: R03 data (2026-12-29)

## Decision answer
Collect free official data now: Treasury, CFTC, Cboe volatility indexes and VIX futures by contract. Then buy ORATS
option history (USD 599 once) when R08 starts and Norgate futures (USD 270 a year) when R10 starts, USD 869 in all.
Buy intraday quotes (ThetaData, USD 80 a month) and options on futures (Databento, per GB) only when a strategy needs them.

## Findings
1. ORATS sells individuals US option quotes from 2007, with bid, ask, IV and Greeks, for USD 599 once, and says delisted
   names are kept. Vendor claim, quality untested. Verified. SQ1-1, SQ1-2
2. ORATS snapshots are 14 minutes before the close only from 2019; times varied from October 2014 through 2018, closing data before.
   Split tests there. Verified. LEAD-8
3. VIX futures, 2007-03-26 to 2026-12-28, no costs: an unadjusted front-month splice gains 33.5%; held and rolled loses 54.4% a year.
   Own calculation, not independently checked. LEAD-20, LEAD-21
4. Filters using later prices raised published option Sharpe ratios from about 0.5 to above 5, as reported by a later paper;
   original not read. Verified after narrowing. SQ3-7, LEAD-41
5. 24 delta-hedged option strategies, September 2003 to December 2021, in-sample: 17 significant before costs, none significantly
   positive after trading costs without cost-saving methods. Working paper. Verified after narrowing. LEAD-23

## Assumed from other runs
- Option selling and systematic futures are the priorities (R01). If not, the two purchases lose their order or their reason.
- US-listed futures and options are open to this trader (R02). If not, skip Norgate and Databento.
- End-of-day data is enough to test option selling (R08, R15). If not, ThetaData moves ahead of ORATS.
- Storage for about 500 GB of ORATS files is manageable (R17). If not, buy a smaller source.

## Open questions
- Quality of ORATS dead names and split handling. ThetaData rights after cancelling. Databento cost for one options-on-futures
  product. Difference- against ratio-adjusted futures on a real trend rule.

## Terms
- Snapshot: the time of day at which an end-of-day file records quotes.
- Roll jump: the price difference between the old and new futures contract on the day a series switches. It is not a return.
- Held-and-rolled return: the return of the contract actually owned each day.
- Later-information filter (look-ahead filter): a rule that drops trades using data not known at entry.
- NBBO: the best bid and offer across all US option exchanges.
- Delisted coverage: whether a vendor keeps options on companies that no longer trade.
