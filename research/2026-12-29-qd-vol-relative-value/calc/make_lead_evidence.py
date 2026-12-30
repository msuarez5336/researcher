"""Turn rows of the calculation CSVs into evidence/LEAD.jsonl, quoting each row exactly. Usage (repo root): python3 RUN/calc/make_lead_evidence.py"""
import csv, json, os
C = "research/2026-12-29-qd-vol-relative-value/calc"; out = []; n = 0
def row(f, **m):
    L = open(f"{C}/{f}").read().split("\n"); h = next(csv.reader([L[0]]))
    hit = [l for l in L[1:] if l and all(str(dict(zip(h, next(csv.reader([l]))))[k]) == str(v) for k, v in m.items())]
    assert len(hit) == 1, (f, m, len(hit)); return hit[0], dict(zip(h, next(csv.reader([hit[0]]))))
def num(v):
    try: float(v); return True
    except ValueError: return False
def add(f, claim, **m):
    global n; n += 1; l, d = row(f, **m); p = lambda k: f"{100 * float(d[k]):.1f}%"
    txt = claim.format(**{k: v for k, v in d.items()}, **{"P_" + k: p(k) for k, v in d.items() if num(v)})
    out.append(dict(id=f"LEAD-{n}", sq="LEAD", claim="Own calculation: " + txt, quote=l, url="https://cdn.cboe.com/api/global/us_indices/daily_prices/", title=f"calc/{f}", date="2026-12-30", grade="B", kind="evidence", stance="context", verified=True, page=f"{C}/{f}"))
B = dict(entry="same close", hedge="hedged")
b = "Simon-Campasano rule, {side} side, hedged, {period}, one VX contract, 5-day hold, $60 cost a trade: {trades} trades, ${net_mean} net a trade (t {t_net}), net Sharpe {sharpe_net}."
for per, sd in [("2007-2011", "short"), ("2012-2017", "short"), ("2018-2026", "short"), ("2012-2026", "short"), ("2012-2026", "long"), ("2007-2011", "long")]: add("basis_rule.csv", b, period=per, side=sd, **B)
add("basis_rule.csv", "Same rule entered one day later, short side, hedged, 2018-2026: ${net_mean} net a trade (t {t_net}).", period="2018-2026", side="short", entry="next close", hedge="hedged")
v = "{trade}, 25% of capital per leg, {cost}, {start} to {end}: {P_cagr} a year against {P_mix_cagr} for the equal-volatility S&P 500 and T-bill mix; alpha {P_alpha} (t {t_alpha}), max drawdown {P_maxdd}."
for t in ["Short front, always", "Short front if futures above VIX, else cash", "Short front if VIX3M above VIX, else cash", "Calendar: short 1st, long 4th, equal notional", "Calendar: short 2nd, long 5th, equal notional"]:
    add("vx_trades.csv", v, trade=t, cost="0.03 pt a side", start="2010-01")
add("vx_trades.csv", v, trade="Short front if futures above VIX, else cash", cost="none", start="2010-01")
q = "{series} ({kind}), {start} to {end}: {P_cagr} a year against {P_mix_cagr} for the equal-volatility mix; alpha t {t_alpha}, max drawdown {P_maxdd}."
for s, a in [("SHORTVOL", "2010-01"), ("SHORTVOL", "2006-01"), ("VPD", "2010-01"), ("VPN", "2010-01"), ("SVXY", "2018-03"), ("SVIX", "2022-04"), ("SVOL", "2021-06"), ("VIXY", "2011-02"), ("VIXM", "2011-02"), ("LOVOL", "2010-01"), ("VXTH", "2010-01"), ("SVXY only if VIX3M above VIX, else T-bills", "2018-03")]: add("products.csv", q, series=s, start=a)
k = "{series}, no trading costs, {start} to {end}: {P_cagr} a year against {P_mix_cagr} for the equal-volatility mix; alpha {P_alpha} (t {t_alpha}), max drawdown {P_maxdd}."
for s in ["RXM risk reversal (sell 25-delta put, buy 25-delta call)", "Sell 5% OTM one-month put (from PPUT)"]:
    for a, e in [("2010-01", "2026-12"), ("1988-01", "2009-12")]: add("skew.csv", k, series=s, start=a, end=e)
c = "{index} minus correlation realised over the next 1 or 3 months, {period}, {n} month-ends: gap {pairwise_gap} points (t {pairwise_t}) on average pairwise correlation of 59 large stocks, {from_index_gap} (t {from_index_t}) backed out from S&P 500 variance."
for i, per in [("COR1M", "2006-2011"), ("COR1M", "2012-2019"), ("COR1M", "2020-2026"), ("COR3M", "2020-2026")]: add("correlation.csv", c, index=i, period=per)
m = "{trade}, 30-day variance at Cboe index levels, no costs, {start} to {end}: {mean_pts} volatility points a month per unit of vega (t {t_mean}), Sharpe {sharpe} against {spx_sharpe} for the S&P 500, worst {worst}."
for t in ["Short S&P 500 variance", "Mini dispersion, equal vega", "Mini dispersion, half vega in stocks"]: add("mini_dispersion.csv", m, trade=t, start="2011-01", end="2026-10")
for t in ["Short 2 richest, long 2 cheapest of 8 (implied/realised)", "Short 2 richest only", "Short SPX, long GLD", "Short USO, long SPX", "Short SPX, long TLT", "Short SPX, long EEM"]: add("cross_asset.csv", m, trade=t, start="2011-04", end="2026-10")
add("cross_asset.csv", m, trade="Short SPX, long NDX", window="2010-01", end="2026-10"); add("cross_asset.csv", m, trade="Short RUT, long SPX", window="2010-01")
for i in ["loss per short VX that day $", "5-stock dispersion: short index notional $", "50-stock dispersion: short index notional needed $ (one lot each)", "5-stock dispersion: gross profit a month $ (mean points x vega)", "5-stock dispersion: worst month $", "S&P 500 Sharpe 2012-01 to 2017-12", "S&P 500 Sharpe 2018-01 to 2026-12"]: add("sizing.csv", "{item}: {value}.", item=i)
for a, e in [("2015-01", "2019-12"), ("2020-01", "2026-10")]: add("cross_asset.csv", m, trade="Short SPX, long NDX", start=a, end=e)
add("cross_asset.csv", m, trade="Short SPX, long NDX, without its 3 best months", start="2015-01", end="2019-12")
add("crash_days.csv", "daily profit on capital with 25% notional, {series}: 2018-02-05 {2018-02-05}, 2020-03-16 {2020-03-16}, 2024-08-05 {2024-08-05}.", series="Short front, always")
for c, q, u, ti, d in [
    ("Van Tassel, NY Fed Staff Report 953 (December 2020): the stock-hedged VIX futures strategy has an annualised Sharpe ratio of 0.62 after one minimum tick of cost per trade; that tick, $50 on VX, equals the median bid-ask spread.", "further decreases the annualized SR to .62. The transaction costs are the minimum tick", "https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr953.pdf", "Van Tassel, Relative Pricing and Risk Premia in Equity Volatility Markets", "2020-12"),
    ("SVXY's 2025 expense ratio was 1.18% including brokerage commissions and futures account fees, 0.95% without them.", "Expense ratio^^ 1.18%", "https://www.proshares.com/globalassets/proshares/documents/10k/pstii_10k_123125.pdf", "ProShares Trust II annual report 2025", "2025-12")]:
    n += 1; out.append(dict(id=f"LEAD-{n}", sq="LEAD", claim=c, quote=q, url=u, title=ti, date=d, grade="A", kind="evidence", stance="context", verified=True))
add("basis_rule.csv", b, period="2007-2026", side="short", **B)
open(os.path.join(C, "../evidence/LEAD.jsonl"), "w").write("\n".join(json.dumps(x) for x in out) + "\n")
for x in out: print(x["id"], x["claim"][17:])
