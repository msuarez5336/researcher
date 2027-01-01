"""Estimated effective bid-ask spread of futures from one-minute bars (Yahoo, last 7 days), by two published estimators:
EDGE (Ardia, Guidotti, Kroencke 2024; package `bidask`) and Roll (1984) on one-minute closes. Main US hours only, bars with trades only.
Usage: python3 futures_spreads.py DATA_DIR OUT_DIR"""
import sys, json, glob, os, numpy as np, pandas as pd
from bidask import edge
D, O = sys.argv[1:3]
# multiplier in dollars per price unit as Yahoo quotes it; tick in the same unit; session in New York time; parent contract
S = {}
def add(names, mult, tick, a, b, group):
    for n, m, t in zip(names.split(), mult, tick): S[n] = (m, t, a, b, group)
add("ES MES", (50, 5), (.25, .25), "09:30", "16:00", "stock"); add("NQ MNQ", (20, 2), (.25, .25), "09:30", "16:00", "stock"); add("ZN", (1000,), (1 / 64,), "08:20", "15:00", "bond")
add("CL MCL", (1000, 100), (.01, .01), "09:00", "14:30", "energy"); add("NG MNG", (10000, 1000), (.001, .001), "09:00", "14:30", "energy"); add("HO RB", (42000, 42000), (.0001, .0001), "09:00", "14:30", "energy")
add("GC MGC", (100, 10), (.1, .1), "08:20", "13:30", "metal"); add("SI SIL", (5000, 1000), (.005, .005), "08:20", "13:30", "metal"); add("HG MHG", (25000, 2500), (.0005, .0005), "08:20", "13:30", "metal"); add("PL", (50,), (.1,), "08:20", "13:30", "metal")
add("ZC MZC", (50, 5), (.25, .5), "09:30", "14:20", "grain"); add("ZW MZW", (50, 5), (.25, .5), "09:30", "14:20", "grain"); add("ZS MZS", (50, 5), (.25, .5), "09:30", "14:20", "grain"); add("KE", (50,), (.25,), "09:30", "14:20", "grain")
add("ZL MZL", (600, 60), (.01, .02), "09:30", "14:20", "grain"); add("ZM MZM", (100, 10), (.1, .2), "09:30", "14:20", "grain")
add("LE HE GF", (400, 400, 500), (.025, .025, .025), "09:30", "14:05", "livestock"); add("SB KC CC CT", (1120, 375, 10, 500), (.01, .05, 1, .01), "09:00", "13:00", "soft")
rows = []
for n, (m, t, a, b, g) in S.items():
    r = json.load(open(f"{D}/fut_{n}_1m.json")); q = r["indicators"]["quote"][0]
    x = pd.DataFrame({k: q[k] for k in ("open", "high", "low", "close", "volume")}, index=pd.to_datetime(r["timestamp"], unit="s", utc=True).tz_convert("America/New_York")).astype(float)
    x = x.between_time(a, b, inclusive="left"); x = x[x.index.dayofweek < 5]; allbars = len(x); days = x.index.normalize().nunique(); vol = x.volume.sum() / days
    x = x[(x.volume > 0)].dropna()
    E, Rl = [], []
    for _, d in x.groupby(x.index.normalize()):
        if len(d) < 40: continue
        e = edge(d.open.values, d.high.values, d.low.values, d.close.values, sign=True); E.append(e)
        c = np.log(d.close).diff().dropna(); k = np.cov(c[1:], c[:-1])[0, 1]; Rl.append(np.sign(-k) * 2 * abs(k) ** .5)
    p = x.close.median(); s2 = lambda v: np.sign(np.mean(np.sign(v) * np.square(v))) * abs(np.mean(np.sign(v) * np.square(v))) ** .5 if len(v) else np.nan    # average the squared spreads, then take the root
    e, rl = s2(np.array(E)), s2(np.array(Rl))
    rows.append(dict(contract=n, group=g, price=p, contract_value_usd=p * m, tick_usd=t * m, one_tick_bp=t / p * 1e4, days=len(E), traded_minutes_pct=100 * len(x) / allbars, session_volume_per_day=vol,
        edge_bp=e * 1e4, edge_ticks=e * p / t, roll_ticks=rl * p / t, edge_spread_usd=e * p * m, first=str(x.index[0].date()), last=str(x.index[-1].date())))
r = pd.DataFrame(rows); r.to_csv(f"{O}/futures_spreads.csv", index=False, float_format="%.4g"); print(r.round(2).to_string())
