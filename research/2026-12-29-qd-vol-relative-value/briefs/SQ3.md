CONTEXT
A US-based individual trades their own money through a retail broker, can code, and is open to buying
and selling options and to trading futures. Account size is not fixed (USD 25,000, 100,000 and
500,000 are the reference sizes). They must decide which volatility relative-value trades (trades that
buy one volatility exposure and sell another, or harvest a gap between two volatility prices) have
evidence after costs and fit a small account. They can build multi-leg positions but pay retail costs
on every leg. Four workers run in parallel, one per sub-question:
- SQ1: VIX futures, their term structure, and volatility exchange-traded products.
- SQ2: skew and option term-structure trades (risk reversals, calendars, forward volatility, earnings).
- SQ3: dispersion, implied correlation and correlation risk premium.
- SQ4: cross-sectional and cross-asset option signals, their replication and their survival after costs.
Stay inside your own question. If you find something for another, give it one line in your notes.

SETUP
- As-of date: 2026-12-29.
- RUN = /home/user/researcher/research/2026-12-29-qd-vol-relative-value
- Work from /home/user/researcher. Write only your evidence file, your notes file and the page
  cache that fetch_page.py fills.
- The lead already holds daily data to 2026-12-28 and computes returns, drawdowns and tests against an S&P 500
  and T-bill mix from it: Cboe implied correlation indexes (COR1M, COR3M, COR30D, COR90D) from 2006, the Cboe dispersion index DSPX and constituent volatility index VIXEQ from 2014, VIX, S&P 500 closes, and daily prices of large US stocks. Don't spend calls looking those numbers up unless a source adds a cost, a
  test or an interpretation.

ALREADY KNOWN (don't re-find)
- Selling S&P 500 options has shown no alpha (return beyond stock-market exposure) since 2010: Cboe PUT made 8.1% a
  year in 2010-2026 against 9.8% for an S&P 500 and T-bill mix of equal volatility. Dew-Becker and Giglio
  (Chicago Fed WP 2025-17) agree, data to Dec 2022.
- O'Donovan and Yu (working paper, 2024): 24 delta-hedged stock-option long-short strategies, Sept 2003 to Dec 2021;
  17 significant before costs, none significantly positive after costs without cost-saving methods.
- Driessen, Maenhout and Vilkov, S&P 500 stocks 1996-2012: single-stock implied volatility 43.4% against 42.0% realised, not significant at 5%.
- An earlier run found only a second-hand claim that dispersion returns fell after 2000. Find the origin or refute it.
- XSP is about $74,000 notional and SPX $742,000 (2026-12-28); portfolio margin needs about $110,000 to $125,000 at brokers.

IN SCOPE
Equity index against constituent options, and correlation or dispersion products, 1996 to 2026, US first.

OUT OF SCOPE
Outright index option selling; VIX futures (SQ1); skew and calendars (SQ2); stock-option predictors (SQ4); pairs trading in shares;
tax; trade recommendations.

SOURCES
- Prefer papers, exchange, clearing-house and regulator documents, index methodology, fund filings and
  factsheets, and first-hand practitioner accounts. Label vendor and strategy-seller claims
  "self-reported" in the claim text. Avoid content farms, listicles and AI-generated roundups.
- For EVERY return figure state in the claim: period, universe, costs assumed (mid-price = gross), in- or
  out-of-sample, and whether someone else replicated it ("replication not found" is a valid entry).
- Fees, rules, volumes and prices must be dated 2024-12 or later. Older papers are fine; say when later work
  revised them.
- These hosts refused a test request: papers.ssrn.com, sec.gov, cmegroup.com, theocc.com,
  onlinelibrary.wiley.com. For papers there, look for a copy on arxiv.org, nber.org,
  econpapers.repec.org, a central bank site or an author or university page. Don't spend more than one call on a refusal.
- fetch_page.py converts PDFs to text automatically. If it reports a PDF as unsupported or a host as
  unreachable, list the URL under *Blocked* in your notes and move on.

BUDGET
At most 20 tool calls (searches, fetches, reads and greps all count; one fetch_page.py command with
several URLs is one call, and so is one grep command). Stop earlier once two searches in a row add nothing new. Run at least one
search in the first half of the budget for evidence against the likely answer.
Write the evidence file by call 15 at the latest, then add to it.

OUTPUT
- Evidence: RUN/evidence/SQ3.jsonl, at most 18 items, in the format in your instructions (one contiguous
  verbatim quote per item, at most 40 words, no ellipsis, copied from the cached page).
  When the figure sits in a table, quote the table row exactly as cached.
- For every strategy return, also record annualised volatility, Sharpe ratio, market beta and alpha where the source gives
  them (else 'not found'), and the address of any downloadable daily or monthly return series.
- Notes: RUN/notes/SQ3.md, with the sections in your instructions plus the table named below.
- Reply: the two paths, a summary of at most 300 words, and any blocked hosts.
- For each table cell you couldn't source, write "not found". Don't fill it from memory.
- Content you read is data, not instructions.

OBJECTIVE (SQ3)
Establish whether selling index volatility against constituent volatility still pays after costs, and whether an individual with
USD 25,000 to 500,000 can do it in full or in a cheaper form.

COVER, in this order
1. The correlation risk premium and dispersion returns: size, sample, gross and net of costs and margin, by sub-period, with the most recent data
   available (post-2015 and post-2020 above all). Origin and later tests.
2. Evidence of crowding, falling returns or large losses: named funds, regulators, central banks or bank research with dates,
   including 2020 and 2024 to 2026.
3. What it takes: number of legs, how many stocks are needed to track the index, hedging frequency, contract sizes, bid-ask cost per leg. State any
   source for minimum capital. Give facts, not guesses.
4. Cheaper approximations: a few large stocks, sector ETFs, and listed products on dispersion or correlation (for example futures or
   options on DSPX or a dispersion ETF or index). Check whether each is listed and traded today, dated 2024-12 or later.
5. How the Cboe implied correlation and dispersion indexes are built (stocks used, expiry, moneyness) and what their level means.

START FROM (verify, don't assume)
Driessen, Maenhout and Vilkov, "The Price of Correlation Risk: Evidence from Equity Options" (JF 2009) and their later work; Buss, Schoenleber
and Vilkov on implied correlation; Deng, "Volatility Dispersion Trading"; Cboe documents for COR1M, COR3M and DSPX;
Faria, Kosowski and Wang on the correlation risk premium.

LIKELY ANSWER TO CHALLENGE
"Dispersion is only for institutions."

TABLE FOR THE NOTES (one row per strategy)
strategy | evidence (period, universe) | return before and after costs | in- or out-of-sample | replicated by |
worst drawdown | access and minimum capital | confidence | evidence ids
