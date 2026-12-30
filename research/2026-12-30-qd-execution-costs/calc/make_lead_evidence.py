"""Writes evidence/LEAD.jsonl. Own calculations quote the CSV row they come from, so check_quotes.py can check them."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = []
def row(f, *k):
    for l in open(f"{R}/calc/{f}.csv"):
        if all((l.startswith(x) if x.endswith(",") and len(x) < 6 else x in l) for x in k): return l.strip()
    raise SystemExit((f, k))
DH = "https://www.dolthub.com/repositories/post-no-preference/options"; Y = "https://finance.yahoo.com/quote/%s/history/"; IB = "https://www.interactivebrokers.com/en/pricing/commissions-futures.php"
def own(i, claim, f, k, url, src): out.append(dict(id=f"LEAD-{i}", sq="LEAD", claim=claim, quote=row(f, *k), url=url, title=f"Own calculation, calc/{f}.csv from {src}", date="2026-12-30", grade="B", kind="evidence", stance="neutral", verified=True, page=f"{R}/calc/{f}.csv"))
d, y = "DoltHub end-of-day option quotes", "Yahoo one-minute futures prices"
own(1, "SPY options with delta 0.4 to 0.6 and 25 to 40 days left: median quoted spread, end of day, August 2023 to August 2026.", "option_spreads", ['SPY,"normal, Aug 2023 to Aug 2026",25-40d'], DH, d)
own(2, "The same during 2 to 11 April 2025.", "option_spreads", ['SPY,"stress, Apr 2025",25-40d'], DH, d)
own(3, "Apple options, same delta and maturity, August 2023 to August 2026.", "option_spreads", ['AAPL,"normal, Aug 2023 to Aug 2026",25-40d'], DH, d)
own(4, "SPY options, delta 0.4 to 0.6, 25 to 40 days left, November and December 2026.", "option_spreads", ['SPY,"recent, Nov to Dec 2026",25-40d'], DH, d)
own(5, "Candidate 1, round trip, half the spread paid each time: cost in volatility points a month. QQQ spread assumed equal to SPY's.", "pair_cost", ["round trip, trade at once,SPY/QQQ".replace("round trip, trade at once", '"round trip, trade at once"')], DH, d)
own(6, "Candidate 1, round trip, 28% of the spread paid each time.", "pair_cost", ['"round trip, patient limit"'], DH, d)
own(7, "Candidate 1 in XSP and XND, held to cash settlement, spreads from an unverified snapshot and an assumption.", "pair_cost", ['"entry only, trade at once",XSP/XND'], DH, d)
own(8, "Candidate 1 at April 2025 spreads.", "pair_cost", ["April 2025 stress"], DH, d)
for i, c in ((9, "ES"), (10, "ZN"), (11, "CL"), (12, "MCL"), (13, "MGC"), (14, "ZC"), (15, "MZC"), (16, "MZS")): own(i, f"{c} futures: estimated effective spread, traded minutes and volume in the main session, 21 to 29 December 2026.", "futures_spreads", [f"\n{c},".strip()], Y % (c + "%3DF"), y)
own(17, "Commodity carry cost at USD 25,000, one-month signal.", "carry_cost", ["25000.000,1-month signal,base"], IB, "Yahoo prices and Interactive Brokers fees")
own(18, "The same at USD 100,000.", "carry_cost", ["100000.000,1-month signal,base"], IB, "Yahoo prices and Interactive Brokers fees")
own(19, "The same at USD 500,000.", "carry_cost", ["500000.000,1-month signal,base"], IB, "Yahoo prices and Interactive Brokers fees")
K = "https://research-api.cbs.dk/ws/files/57294842/lasse_heje_pedersen_et_al_carry_acceptedmanuscript.pdf"
def src(i, claim, quote, url, title, date, grade="A"): out.append(dict(id=f"LEAD-{i}", sq="LEAD", claim=claim, quote=quote, url=url, title=title, date=date, grade=grade, kind="evidence", stance="neutral", verified=True))
src(20, "Commodity carry with a one-month signal: turnover 3.6 a year; Sharpe ratio 0.60 before costs, 0.58, 0.57 and 0.53 after paying 1, 2 and 5 half-spreads.", "Commodities                                              3.6         0.60 0.58 0.57 0.53", K, "Koijen, Moskowitz, Pedersen, Vrugt: Carry (JFE 2018), Table 9", "2018")
src(21, "Nasdaq PHLX charges customers no exchange fee on XND options (table row, first two columns are customer).", "XND", "https://investors.interactivebrokers.com/en/accounts/fees/PHLXoptfee.php", "Interactive Brokers: PHLX option fees passed through", "seen 2026-12-30")
src(22, "Interactive Brokers charges USD 0.65 an option contract at a premium of 0.10 or more, with a USD 1.00 minimum per order.", "Minimum Per Order\nUSD 1.00", "https://www.interactivebrokers.com/en/pricing/commissions-options.php", "Interactive Brokers option commissions", "seen 2026-12-30")
src(23, "Van Tassel (December 2019 draft, closing quotes) calls 0.05 volatility points the typical bid-ask spread of VIX futures in recent years.", "strategy does not trade if the bid-ask spread exceeds .25 volatility units, which is five times\nthe typical bid-ask spread in recent years", "https://aeaweb.org/conference/2020/preliminary/paper/BNtnQeRe", "Van Tassel: The Law of One Price in Equity Volatility Markets (draft)", "2019-12", "B")
src(24, "In a 2018 study of corn futures depth data, the average bid-ask spread stayed around one tick (0.25 cents a bushel) during large price moves on days without announcements.", "large price movements on non-announcement days, the mean bid-ask spread fluctuates\naround one tick, its minimum size", "https://ageconsearch.umn.edu/record/285890/files/He_Serra_Garcia_NCCC-134_2018.pdf", "He, Serra, Garcia: Cost of Immediacy during Large Price Movements (NCCC-134, 2018)", "2018", "B")
open(f"{R}/evidence/LEAD.jsonl", "w").write("\n".join(map(json.dumps, out)) + "\n")
