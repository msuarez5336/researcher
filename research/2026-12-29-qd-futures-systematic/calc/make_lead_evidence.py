"""Writes evidence/LEAD.jsonl. Own calculations quote the CSV row they come from, so check_quotes.py can check them."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = []
A = "https://www.aqr.com/Insights/Datasets/"; TS = A + "Time-Series-Momentum-Factors-Monthly"; CE = A + "Century-of-Factor-Premia-Monthly"; Y = "https://finance.yahoo.com/quote/%s/history/"
def row(f, *k):
    for l in open(f"{R}/calc/{f}.csv"):
        if all(x in l for x in k): return l.strip()
    raise SystemExit((f, k))
def own(i, claim, f, k, url, src):
    out.append(dict(id=f"LEAD-{i}", sq="LEAD", claim=claim, quote=row(f, *k), url=url, title=f"Own calculation, calc/{f}.csv from {src}", date="2026-12-28", grade="B", kind="evidence", stance="neutral", verified=True, page=f"{R}/calc/{f}.csv"))
q, y, m = "AQR monthly factors, gross", "Yahoo adjusted closes", "Equal mix of 7 funds"
own(1, "AQR's diversified 12-month trend series, 1985-2009: excess return and Sharpe ratio before costs.", "factors", ["Trend all,1985-2009"], TS, q)
own(2, "The same series, January 2010 to May 2026.", "factors", ["Trend all,2010-2026"], TS, q)
for i, n in ((3, "commodities"), (4, "equity indices"), (5, "bonds"), (6, "currencies")): own(i, f"Trend in {n}, January 2010 to May 2026, gross.", "factors", [f"Trend {n},2010-2026"], TS, q)
own(7, "AQR all-macro carry, 1985-2009, gross.", "factors", ["All Macro Carry,1985-2009"], CE, q)
own(8, "AQR all-macro carry, 2010 to February 2026, gross, without May 2025 (data error).", "factors", ["All Macro Carry,2010-2026"], CE, q)
for i, n in ((9, "Equity indices"), (10, "Fixed income"), (11, "Currencies"), (12, "Commodities")): own(i, f"{n} carry, 2010 to February 2026, gross.", "factors", [f"{n} Carry,2010-2026"], CE, q)
own(13, "Commodity carry 1985-2009, gross.", "factors", ["Commodities Carry,1985-2009"], CE, q)
own(14, "Commodity cross-sectional momentum, 2010 to February 2026, gross.", "factors", ["Commodities Momentum,2010-2026"], CE, q)
own(15, "Trend and carry combined 50/50 at equal risk, 2010 to February 2026, gross.", "blocks", ["Trend+carry 50/50,2010"], CE, q)
own(16, "Trend alone scaled the same way, 2010 to February 2026, gross.", "blocks", ["Trend scaled,2010"], TS, q)
own(17, "Seven surviving trend funds, equal mix, 2015 to 2026-12-28, net of fund fees, against an equal-volatility S&P 500 and T-bill mix.", "funds", [m, "2015-2026"], Y % "AQMIX", y)
own(18, "80% S&P 500 with 20% T-bills, 2015-2026.", "blend", [m, "2015-2026", "T-bills"], Y % "%5ESP500TR", y)
own(19, "80% S&P 500 with 20% in the seven-fund mix, 2015-2026.", "blend", [m, "2015-2026", "20% fund"], Y % "AQMIX", y)
own(20, "DBMF since launch, net.", "funds", ["DBMF,all"], Y % "DBMF", y); own(21, "DBMF 2023-2026.", "funds", ["DBMF,2023-2026"], Y % "DBMF", y)
own(22, "KMLM since launch.", "funds", ["KMLM,all"], Y % "KMLM", y); own(23, "CTA since launch.", "funds", ["CTA,all"], Y % "CTA", y)
Z = "https://www.ampfutures.com/trading-info/contract-specifications"; z = "Yahoo futures prices and AMP contract sizes"
for i, a in ((24, "25000.00"), (25, "100000.00"), (26, "500000.00")): own(i, f"Micro markets that fit USD {a[:-3]} at a 10% volatility target with at least one contract at an average signal.", "sizing", ["10.00," + a], Z, z)
own(27, "Trend, 2008 crisis (Nov 2007 to Feb 2009), gross excess return.", "events", ["2008 crisis,Trend all"], TS, q); own(28, "Trend, 2022, gross excess return.", "events", ["2022,Trend all"], TS, q)
own(29, "Commodity carry, first quarter of 2020, gross.", "events", ["2020 Q1,Commodities Carry"], CE, q)
own(30, "DBMF with 80% stocks since May 2019.", "blend", ["DBMF,all", "20% fund"], Y % "DBMF", y)
for i, a in ((31, "100000.00"), (32, "500000.00"), (33, "25000.00")): own(i, f"Micro markets that fit USD {a[:-3]} at a 20% volatility target.", "sizing", ["20.00," + a], Z, z)
JFE = "https://research-api.cbs.dk/ws/files/57294842/lasse_heje_pedersen_et_al_carry_acceptedmanuscript.pdf"
def src(i, claim, quote):
    out.append(dict(id=f"LEAD-{i}", sq="LEAD", claim=claim, quote=quote, url=JFE, title="Koijen, Moskowitz, Pedersen, Vrugt: Carry (accepted manuscript, JFE 2018)", date="2018", grade="A", kind="evidence", stance="neutral", verified=True))
src(34, "Published version: carry diversified across asset classes had a Sharpe ratio of 1.20 before costs (replaces the 1.49 of the 2012 draft).", "the diversified carry trade portfolio has a Sharpe ratio of 1.20 per annum")
src(35, "Published version: the three biggest carry drawdowns were 1972-1975, 1980-1982 and 2008-2009.", "The three biggest global carry drawdowns are August 1972 to September 1975, March 1980 to June 1982, and August 2008 to February 2009.")
src(36, "Published version: with estimated trading costs, carry returns stayed positive and significant in equities, bonds, Treasuries, commodities and currencies.", "show that our carry strategy net returns are still positive and significant for global equities, global fixed income")
open(f"{R}/evidence/LEAD.jsonl", "w").write("\n".join(map(json.dumps, out)) + "\n")
