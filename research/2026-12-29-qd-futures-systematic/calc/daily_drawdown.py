"""Daily-data drawdowns of 80/20 mixes (monthly rebalanced). Usage: python3 daily_drawdown.py DATA_DIR OUT_DIR"""
import sys, json, numpy as np, pandas as pd
D, O = sys.argv[1:3]
def px(t):
    r = json.load(open(f"{D}/y_{t}.json"))["chart"]["result"][0]
    x = pd.Series(r["indicators"]["adjclose"][0]["adjclose"], pd.to_datetime(r["timestamp"], unit="s").normalize(), dtype=float).dropna(); return x[~x.index.duplicated()][:"2026-12-28"]
sp = px("%5ESP500TR"); irx = px("%5EIRX"); F = ["AQMIX", "ASFYX", "WTMF", "ABYIX", "PQTAX", "RYMFX", "MFTFX"]
R = pd.DataFrame({t: px(t).pct_change() for t in F + ["DBMF"]}).reindex(sp.index)
days = pd.Series(sp.index, sp.index).diff().dt.days; tb = irx.reindex(sp.index).ffill().shift() / 100 * days / 360
R["sp"] = sp.pct_change(); R["tb"] = tb; R["Seven-fund mix"] = R[F].mean(axis=1, skipna=False)
def blend(a, b, w):
    g = lambda x: x.groupby(x.index.to_period("M"))
    v = 1.0; out = []
    for _, m in g(pd.DataFrame({"a": a, "b": b})): 
        c = v * (w * (1 + m.a).cumprod() + (1 - w) * (1 + m.b).cumprod()); out.append(c); v = c.iloc[-1]
    return pd.concat(out)
rows = []
for f, s in (("Seven-fund mix", "2015-01-01"), ("DBMF", "2019-05-09")):
    X = R.loc[s:, [f, "sp", "tb"]].dropna()
    for n, b in (("80% stocks 20% T-bills", X.tb), (f"80% stocks 20% trend", X[f])):
        v = blend(X.sp, b, .8); dd = lambda z: (z / z.cummax().clip(lower=1) - 1).min() * 100; y = len(X) / 252
        w = lambda a, e: (v[:e].iloc[-1] / v[:a].iloc[-1] - 1) * 100
        rows.append(dict(fund=f, mix=n, start=X.index[0].date(), ret_pct=(v.iloc[-1] ** (1 / y) - 1) * 100, maxdd_daily_pct=dd(v), maxdd_monthend_pct=dd(v.groupby(v.index.to_period("M")).last()),
            fall_2020_pct=w("2020-02-19", "2020-03-23"), fall_2022_pct=w("2022-01-03", "2022-10-12"), year_2022_pct=w("2021-12-31", "2022-12-30")))
r = pd.DataFrame(rows); r.to_csv(f"{O}/daily_drawdown.csv", index=False, float_format="%.2f"); print(r.round(2).to_string())
