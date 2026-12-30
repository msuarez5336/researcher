"""Smallest workable size of each trade at 2026-12-28 prices, and S&P 500 Sharpe ratios for basis_rule.py's periods. Usage: python3 sizing.py DATA_DIR [OUT_DIR]
Straddle vega is the Black-Scholes at-the-money approximation, 30 days: 2 x price x sqrt(T) x 0.3989 x 1% x 100 shares. Contract sizes: XSP = SPX/10 x 100, VX $1,000 a point, VXM $100 a point."""
import sys, numpy as np, pandas as pd
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "."]
exec(open(sys.path[0] + "/rv_calc.py").read().split("def run(legs")[0])
def raw(s):
    r = json.load(open(f"{D}/y_{s}.json"))["chart"]["result"][0]; x = pd.Series(r["indicators"]["quote"][0]["close"], pd.to_datetime(r["timestamp"], unit="s").normalize()).dropna(); return x[:END].iloc[-1]
veg = lambda p: 2 * p * (30 / 365) ** .5 * .3989 * .01 * 100
R = []; add = lambda k, v: R.append((k, round(float(v), 2)))
xsp = cboe("SPX").iloc[-1] / 10; add("XSP level", xsp); add("XSP notional $", xsp * 100); add("XSP straddle vega $ per vol point", veg(xsp)); add("SPX straddle vega $ per vol point", veg(xsp * 10))
S5 = {s: raw(s) for s in ["AAPL", "AMZN", "GOOGL", "GS", "IBM"]}; [add(f"{s} price", p) for s, p in S5.items()]
mx = max(veg(p) for p in S5.values()); add("5-stock dispersion: vega per stock set by largest one-lot $", mx); add("5-stock dispersion: XSP straddles needed", 5 * mx / veg(xsp)); add("5-stock dispersion: short index notional $", 5 * mx / veg(xsp) * xsp * 100)
nc = 2 * sum(round(mx / veg(p)) for p in S5.values()) + 2 * round(5 * mx / veg(xsp)); add("5-stock dispersion: option contracts opened a month", nc); add("commission at $0.65 a contract, opened and held to expiry $", nc * .65)
md = pd.read_csv(f"{O}/mini_dispersion.csv"); g = md[(md.trade == "Mini dispersion, equal vega")].iloc[0]
add("5-stock dispersion: gross profit a month $ (mean points x vega)", g.mean_pts * 5 * mx); add("5-stock dispersion: worst month $", g.worst * 5 * mx)
ps = []
for s in open(sys.path[0] + "/fetch_data.py").read().split('BIG = ("')[1].split('").split')[0].replace('"', " ").split(): ps.append(raw(s))
v50 = sum(veg(p) for p in ps[:50]); add("50 one-lot stock straddles: total vega $", v50); add("50-stock dispersion: short index notional needed $ (one lot each)", v50 / veg(xsp) * xsp * 100); add("50-stock dispersion: contracts a month", 100 + 2 * round(v50 / veg(xsp * 10)))
d = pd.Timestamp("2018-02-05"); i = days.get_loc(d); f = [(V[i - 1, first[i - 1]], V[i, first[i - 1]])][0]; add("Front VX (6+ days left) 2018-02-02", f[0]); add("same contract 2018-02-05", f[1]); add("loss per short VX that day $", (f[1] - f[0]) * 1000)
add("Front VX 2026-12-28", leg(1)[0][-1]); d = pd.Timestamp("2024-08-05"); i = days.get_loc(d); add("loss per short VX 2024-08-05 $", (V[i, first[i - 1]] - V[i - 1, first[i - 1]]) * 1000)
for a, b in [("2007-04", "2011-12"), ("2012-01", "2017-12"), ("2018-01", "2026-12"), ("2012-01", "2026-12")]:
    e = (mb - rf)[a:b].dropna(); add(f"S&P 500 Sharpe {a} to {b}", e.mean() / e.std() * 12 ** .5)
pd.DataFrame(R, columns=["item", "value"]).to_csv(f"{O}/sizing.csv", index=False); print(open(f"{O}/sizing.csv").read())
