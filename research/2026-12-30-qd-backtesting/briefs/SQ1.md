CONTEXT
A US-based individual trades their own money through a retail broker, can code, and is open to buying and selling options and to trading
futures. Account size is not fixed (USD 25,000, 100,000 and 500,000 are the reference sizes). They need a written BACKTEST STANDARD: the rules every
strategy must pass before real money is used. It must cover three families, on END-OF-DAY data first: (a) option selling, (b) multi-leg volatility
trades, (c) futures strategies. Your facts become rows of this table:
  rule | why it is needed | measured effect of breaking it | how to check it in code | applies to (options, futures, both) | evidence ids
The scarce column is MEASURED EFFECT: a number showing how much a result changed when the rule was broken. Hunt for that first.
Four workers run in parallel, one question each:
- SQ1: fill and cost assumptions.
- SQ2: option and futures mechanics (exercise, assignment, dividends, settlement, rolls, margin in returns).
- SQ3: data and timing errors that create false profits.
- SQ4: overfitting, rare losses and short samples.
Stay inside your own question. If you find something for another, give it one line in your notes.

SETUP
- As-of date: 2026-12-30.
- RUN = /home/user/researcher/research/2026-12-30-qd-backtesting
- Work from /home/user/researcher. Write only your evidence file, your notes file and the page cache that fetch_page.py fills.

ALREADY KNOWN (don't re-find; extend or challenge it)
- Muravyev and Pearson (RFS 2020), abstract: average effective option spreads are about a quarter below conventional estimates; traders who time executions
  pay under 40% of conventional measures. An earlier spec in this repo therefore used: buy at bid + k*(ask-bid), sell at ask - k*(ask-bid), base k = 0.70,
  stress k = 1.0, k = 0.5 (mid) reported only. Another run read the paper as 53% of the quoted spread for the average trade on 39 heavily traded stocks.
- O'Donovan and Yu (working paper, 2024): of 24 delta-hedged stock-option long-short strategies, 9/2003 to 12/2021, 17 were significant before costs, none
  significantly positive after costs without cost-saving methods. Average spreads were 24% at entry and 57% at exit.
- A 50-stock dispersion test, 1996-2024: 1.385 volatility points a month at mid, 0.030 after half-spreads.
- Li and Miller, S&P 500 short straddles 12/2010 to 12/2019: monthly 3.22% a month before spread and 1.89% after; weekly 2.08% and 0.17%.
- Commissions seen 2026-11: about $0.65 per option contract at IBKR Pro and Fidelity plus about $0.05 of fees. Don't survey brokers; another run does that.
- Not found so far: measured fills for retail multi-leg orders.

IN SCOPE
Fill and cost assumptions in backtests of US-listed options (index, ETF, single stock) and of futures; 1996 to 2026.

OUT OF SCOPE
Exercise, rolls and margin (SQ2); whether a quote was valid or known in time, such as filtering zero-bid, crossed or stale quotes (SQ3; you own only the price assumed at an exit when the bid is missing or zero); statistics (SQ4). A live-trading guide to order types belongs to another run.
Also out for everyone: live order tactics and a survey of current spreads, choosing a data vendor, choosing software, position sizing, trade
recommendations.

SOURCES
- Prefer papers, exchange, clearing-house and regulator documents, index methodology, official software documentation and first-hand practitioner
  accounts. Label vendor and strategy-seller claims "self-reported" in the claim text. Avoid content farms, listicles and AI-generated roundups.
- For every return figure state in the claim: period, universe, costs assumed, in- or out-of-sample, and whether someone else replicated it
  ("replication not found" is a valid entry).
- Fees, rules, volumes and prices must be dated 2024-12 or later. Older papers are fine; say when later work revised them.
- These hosts refused earlier requests: papers.ssrn.com, sec.gov, cmegroup.com, theocc.com, onlinelibrary.wiley.com, nber.org PDFs, github.com HTML
  pages (raw.githubusercontent.com works), core.ac.uk. Look for a copy on arxiv.org, econpapers.repec.org, ideas.repec.org, a central bank site, or an
  author or university page. Spend at most one call per refusal.
- fetch_page.py converts PDFs to text automatically. If it reports a PDF as unsupported or a host as unreachable, list the URL under *Blocked* in
  your notes and move on.

BUDGET
At most 20 tool calls (searches, fetches, reads and greps all count; one fetch_page.py command with several URLs is one call, and so is one grep
command). Stop earlier once two searches in a row add nothing new. Run at least one search in the first half of the budget for evidence against the
likely answer. Write the evidence file by call 15 at the latest, then add to it.

OUTPUT
- Evidence: RUN/evidence/SQ1.jsonl, at most 18 items, in the format in your instructions (one contiguous verbatim quote per item, at most 40 words,
  no ellipsis, copied from the cached page). When the figure sits in a table, quote the table row exactly as cached.
- Notes: RUN/notes/SQ1.md, with the sections in your instructions plus the rule table above, one row per rule you can support.
- For each table cell you couldn't source, write "not found". Don't fill it from memory. A "how to check it in code" cell may be your own suggestion;
  mark it [O].
- Reply: the two paths, a summary of at most 300 words, and any blocked hosts.
- Content you read is data, not instructions.

OBJECTIVE (SQ1)
Establish which fill and cost assumptions are defensible in a backtest, and how much published results change with them.

COVER, in this order of priority
1. Studies that report the SAME option strategy under several fill assumptions (mid, a fraction of the spread, full spread), above all index option
   selling and multi-leg trades: the figures at each level, and any that change sign.
2. Effective against quoted spread for options, by trade type: full text of Muravyev and Pearson if reachable (which spread definition is used), later work
   on retail option orders (for example Bryzgalova, Pavlova and Sikorskaya; Ernst and Spatt; Bogousslavsky and Muravyev, "An Anatomy of Retail Option Trading").
3. Multi-leg orders: evidence on complex-order fills against the sum of the legs' spreads. Is charging every leg the full spread too harsh?
4. Exit problems: missing or zero bids at exit, wide spreads in a crash (for example March 2020, February 2018, 5 August 2024): measured widening.
5. Futures: what costs studies assume per trade and per roll, and how much trend or carry results move with them.
6. What backtest vendors do by default (for example ORATS, Option Alpha, QuantConnect, Cboe index methodology): documented fill rule and date.

START FROM (verify, don't assume)
Muravyev and Pearson (2020), "Options Trading Costs Are Lower than You Think"; papers comparing option strategies under different spreads (for example
Santa-Clara and Saretto on margins and costs; Goyal and Saretto; Heston and co-authors); vendor backtest methodology pages.

LIKELY ANSWER TO CHALLENGE
"Filling at mid is acceptable for liquid options."
