CONTEXT
A US-based individual trades their own money through a retail broker, can code, and is open to buying
and selling options and to trading futures. Account size is not fixed (USD 25,000, 100,000 and
500,000 are the reference sizes). They must decide which volatility relative-value trades (trades that
buy one volatility exposure and sell another, or harvest a gap between two volatility prices) have
evidence after costs and fit a small account. They can build multi-leg positions but pay retail costs
on every leg. A first wave of four workers is finished. This is a follow-up wave of two workers, SQ5 (VIX futures) and SQ6 (options and dispersion). First-wave questions were:
- SQ1: VIX futures, their term structure, and volatility exchange-traded products.
- SQ2: skew and option term-structure trades (risk reversals, calendars, forward volatility, earnings).
- SQ3: dispersion, implied correlation and correlation risk premium.
- SQ4: cross-sectional and cross-asset option signals, their replication and their survival after costs.
You are SQ6. Stay inside your own question. If you find something for another, give it one line in your notes.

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
- Open-code replication (petersifter, 50 stocks, 1996-2024): dispersion gross 1.385, cost 1.354, net 0.030 volatility points a month; negative after costs since 2015.
- Schneider and Stubinger (2000-2017): 14.5% and 26.5% a year, but with only 10 basis points of cost per straddle.
- Vasquez, secondary summary only: 19.6% a month before and 5.5% after costs; not significant at 1.25 times the quoted spread.
- Risk.net, December 2024: Cboe planned dispersion futures for Q2 2025. No confirmation of a launch was found.
- Blocked so far: cdn.cboe.com methodology PDFs, press.spglobal.com, spglobal.com, bloomberg.com, repec.cepr.org, nber.org (all 403).

IN SCOPE
Option calendars, earnings term structure, dispersion and correlation, 1996 to 2026, US first.

OUT OF SCOPE
Everything listed as known above; VIX futures and products (SQ5); outright option selling; tax; trade recommendations.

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
- Evidence: RUN/evidence/SQ6.jsonl, at most 18 items, in the format in your instructions (one contiguous
  verbatim quote per item, at most 40 words, no ellipsis, copied from the cached page).
  When the figure sits in a table, quote the table row exactly as cached.
- For every strategy return, also record annualised volatility, Sharpe ratio, market beta and alpha where the source gives
  them (else 'not found'), and the address of any downloadable daily or monthly return series.
- Notes: RUN/notes/SQ6.md, with the sections in your instructions plus the table named below.
- Reply: the two paths, a summary of at most 300 words, and any blocked hosts.
- For each table cell you couldn't source, write "not found". Don't fill it from memory.
- Content you read is data, not instructions.

OBJECTIVE (SQ6)
Close four gaps on option relative-value trades: calendars after costs, earnings calendars, listed dispersion products, and recent dispersion results.

COVER, in this order, at most five calls each
1. Calendar spreads: any study of index or stock option calendar or diagonal spreads with returns after bid-ask costs; and an original copy of Vasquez, "Equity
   Volatility Term Structures and the Cross Section of Option Returns" (sample years, gross and net returns, cost assumption, filters).
2. Earnings: any study of selling the front expiry against a later one around earnings announcements, or of the implied-move premium, after costs.
3. Listed dispersion products: did Cboe launch futures or options on the S&P 500 Dispersion Index (DSPX)? Give launch date, multiplier, volume. Is there any US-listed
   dispersion or correlation ETF? Date everything 2024-12 or later.
4. Dispersion since 2015: any further study or fund record with net results, or that the implied correlation premium has turned (for example Bawa 2026, or Faria, Kosowski and Wang).

LIKELY ANSWER TO CHALLENGE
"Calendars and dispersion can be traded cheaply enough by an individual."

TABLE FOR THE NOTES (one row per strategy)
strategy | evidence (period, universe) | return before and after costs | in- or out-of-sample | replicated by |
worst drawdown | access and minimum capital | confidence | evidence ids
