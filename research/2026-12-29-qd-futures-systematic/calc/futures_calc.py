"""Own measurements for run R10. Usage: python3 futures_calc.py DATA_DIR OUT_DIR  (needs numpy, pandas, openpyxl)
DATA_DIR holds AQR's monthly factor files (gross of costs), Kenneth French's market factor and T-bill rate, and Yahoo dividend-adjusted
daily fund prices (net of fund fees). See fetch notes at the bottom.
Writes factors.csv, blocks.csv, funds.csv, blend.csv, events.csv."""
import warnings; warnings.filterwarnings("ignore")
import sys, json, datetime as dt, numpy as np, pandas as pd, openpyxl
D, O = sys.argv[1], sys.argv[2]
def sheet(f, header_row, names=None):
    ws = openpyxl.load_workbook(f"{D}/{f}", read_only=True, data_only=True); s = ws[ws.sheetnames[0]]
    rows = list(s.iter_rows(values_only=True)); h = names or list(rows[header_row]); out = {}
    for r in rows[header_row + 1:]:
        d = r[0]
        if d is None: continue
        if isinstance(d, str):
            try: d = dt.datetime.strptime(d, "%m/%d/%Y") if "/" in d else dt.datetime.strptime(d[:10], "%Y-%m-%d")
            except ValueError: continue
        out[pd.Period(d, "M")] = [x if isinstance(x, (int, float)) else np.nan for x in r[1:len(h)]]
    return pd.DataFrame.from_dict(out, orient="index", columns=h[1:]).astype(float)
ts = sheet("Time-Series-Momentum-Factors-Monthly.xlsx", 17, ["Date", "Trend all", "Trend commodities", "Trend equity indices", "Trend bonds", "Trend currencies"])
ce = sheet("Century-of-Factor-Premia-Monthly.xlsx", 18)
ce = ce.loc[:, [c for c in ce.columns if c]]
car = ce[["All Macro Carry", "Equity indices Carry", "Fixed income Carry", "Currencies Carry", "Commodities Carry", "Commodities Momentum", "Commodities Value", "All Macro Momentum", "Commodities Market"]]
# AQR's file shows the bond MARKET at -13.4% in 2025-05, a data error (IEF, a 7-10 year Treasury ETF, moved about -1%). That month is dropped from every series containing bonds.
car = car.copy(); car.loc[pd.Period("2025-05", "M"), ["All Macro Carry", "Fixed income Carry", "All Macro Momentum"]] = np.nan
rows = {}
for l in open(f"{D}/ff/F-F_Research_Data_Factors.csv"):
    p = [x.strip() for x in l.split(",")]
    if len(p) == 5 and len(p[0]) == 6 and p[0].isdigit(): rows[pd.Period(p[0], "M")] = [float(p[1]) / 100, float(p[4]) / 100]
ff = pd.DataFrame.from_dict(rows, orient="index", columns=["mkt", "rf"])
F = pd.concat([ts, car, ff], axis=1).sort_index()
def ols(y, x, lag=3):
    X = np.column_stack([np.ones(len(y)), x]); b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b
    I = np.linalg.inv(X.T @ X); u = X * e[:, None]; S = u.T @ u
    for l in range(1, lag + 1):
        G = u[l:].T @ u[:-l]; S += (1 - l / (lag + 1)) * (G + G.T)
    return b, b / np.sqrt(np.diag(I @ S @ I))
def dd(r): w = np.r_[1, (1 + r).cumprod()]; return (w / np.maximum.accumulate(w) - 1).min()
def stat(x, m, **k):
    d = pd.concat([x, m], axis=1).dropna(); y, z = d.iloc[:, 0].values, d.iloc[:, 1].values
    b, t = ols(y, z); s = y.std(ddof=1) * 12 ** .5
    return dict(k, start=str(d.index[0]), end=str(d.index[-1]), months=len(d), mean_pct=y.mean() * 1200, vol_pct=s * 100, sharpe=y.mean() * 12 / s,
        t_mean=y.mean() / (y.std(ddof=1) / len(y) ** .5), stock_sharpe=z.mean() / z.std(ddof=1) * 12 ** .5, corr_stocks=np.corrcoef(y, z)[0, 1],
        alpha_pct=b[0] * 1200, t_alpha=t[0], beta=b[1], skew=pd.Series(y).skew(), maxdd_pct=dd(y) * 100, worst_month_pct=y.min() * 100, worst_month=str(d.index[y.argmin()]))
P = [("1985", "2026"), ("1985", "2009"), ("2010", "2026"), ("2015", "2026"), ("2022", "2026")]
out = [stat(F[c][a:b], F.mkt[a:b], series=c, period=f"{a}-{b}") for c in list(ts) + list(car) for a, b in P]
out += [stat(F[c][a:b], F.mkt[a:b], series=c, period=f"{a}-{b}") for c in car for a, b in [("1926", "1984")]]
pd.DataFrame(out).to_csv(f"{O}/factors.csv", index=False, float_format="%.3f")
# trend plus carry, each scaled to 10% volatility using the previous 36 months only
def sc(x): return x * (0.10 / (x.rolling(36, min_periods=30).std() * 12 ** .5)).shift(1)
T, C = sc(F["Trend all"]), sc(F["All Macro Carry"]); combo = ((T + C) / 2).rename("trend+carry")
bl = []
for a, b in [("1988", "2026-02"), ("1988", "2009"), ("2010", "2026-02")]:
    for n, x in [("Trend scaled", T), ("Carry scaled", C), ("Trend+carry 50/50", combo)]: bl.append(stat(x[a:b], F.mkt[a:b], series=n, period=f"{a}-{b}"))
    bl[-1]["corr_trend_carry"] = pd.concat([T, C], axis=1)[a:b].corr().iloc[0, 1]
pd.DataFrame(bl).to_csv(f"{O}/blocks.csv", index=False, float_format="%.3f")
ev = []
for n, a, b in [("2008 crisis", "2007-11", "2009-02"), ("2020 Q1", "2020-01", "2020-03"), ("2022", "2022-01", "2022-12"), ("2023", "2023-01", "2023-12"), ("2024", "2024-01", "2024-12"), ("2025", "2025-01", "2025-12"), ("2026 to May", "2026-01", "2026-05")]:
    for c in ["mkt", "Trend all", "All Macro Carry", "Commodities Carry", "Commodities Momentum"]:
        x = F[c][a:b].dropna(); ev.append(dict(event=n, series=c, months=len(x), excess_return_pct=((1 + x).prod() - 1) * 100 if len(x) else np.nan))
pd.DataFrame(ev).to_csv(f"{O}/events.csv", index=False, float_format="%.1f")
# ---------- live funds, daily, dividend-adjusted, against S&P 500 total return and T-bills ----------
def yh(s):
    r = json.load(open(f"{D}/y_{s}.json"))["chart"]["result"][0]; q = r["indicators"]
    v = q["adjclose"][0]["adjclose"] if "adjclose" in q else q["quote"][0]["close"]
    x = pd.Series(v, pd.to_datetime(r["timestamp"], unit="s").normalize(), dtype=float).dropna(); return x[~x.index.duplicated(keep="last")][:"2026-12-28"]
sp, irx = yh("%5ESP500TR"), yh("%5EIRX"); W = []; B = []
FUNDS = ["DBMF", "KMLM", "CTA", "AQMIX", "ASFYX", "PQTAX", "ABYIX", "WTMF", "RYMFX", "MFTFX"]
def prep(s):
    f = yh(s); d = pd.concat([f, sp, irx], axis=1, keys=["f", "s", "i"]).dropna(subset=["f", "s"]); d.i = d.i.ffill()
    days = pd.Series(d.index, d.index).diff().dt.days; rf = d.i.shift(1) / 100 * days / 360
    return pd.DataFrame({"f": d.f.pct_change(), "s": d.s.pct_change(), "rf": rf}).dropna()
ann = lambda r, yrs: ((1 + r).prod() ** (1 / yrs) - 1) * 100
def fund(d, name, per):
    yrs = (d.index[-1] - d.index[0]).days / 365.25; m = (1 + d).groupby(d.index.to_period("M")).prod() - 1
    vf, vs = d.f.std(), d.s.std(); w = vf / vs; mix = w * d.s + (1 - w) * d.rf
    fx, sx = (m.f - m.rf).values, (m.s - m.rf).values; b, t = ols(fx, sx)
    return dict(fund=name, period=per, start=str(d.index[0])[:10], end=str(d.index[-1])[:10], years=yrs, ret_pct=ann(d.f, yrs), vol_pct=vf * 252 ** .5 * 100, sharpe=fx.mean() / fx.std(ddof=1) * 12 ** .5,
        tbill_pct=ann(d.rf, yrs), sp500_pct=ann(d.s, yrs), sp500_sharpe=sx.mean() / sx.std(ddof=1) * 12 ** .5, equalvol_mix_pct=ann(mix, yrs), stock_weight=w, corr=np.corrcoef(fx, sx)[0, 1], alpha_pct=b[0] * 1200, t_alpha=t[0], beta=b[1], maxdd_pct=dd(d.f.values) * 100)
def blend(d, name, per):
    yrs = (d.index[-1] - d.index[0]).days / 365.25
    m = (1 + d).groupby(d.index.to_period("M")).prod() - 1
    for lab, x in [("100% stocks", m.s), ("80% stocks 20% T-bills", .8 * m.s + .2 * m.rf), ("80% stocks 20% fund", .8 * m.s + .2 * m.f)]:
        e = x - m.rf; B.append(dict(fund=name, period=per, mix=lab, years=yrs, ret_pct=ann(x, len(m) / 12), vol_pct=x.std(ddof=1) * 12 ** .5 * 100, sharpe=e.mean() / e.std(ddof=1) * 12 ** .5, maxdd_monthly_pct=dd(x.values) * 100))
for s in FUNDS:
    d = prep(s); W.append(fund(d, s, "all")); blend(d, s, "all")
    for a, b in [("2015", "2026"), ("2019-05-09", "2026"), ("2022", "2022"), ("2023", "2026")]:
        x = d[a:b]
        if d.index[0] <= pd.Timestamp(a) + pd.Timedelta(days=10):
            W.append(fund(x, s, f"{a}-{b}"))
            if a in ("2015", "2019-05-09"): blend(x, s, f"{a}-{b}")
ew = [prep(s) for s in ["AQMIX", "ASFYX", "WTMF", "ABYIX", "PQTAX", "RYMFX", "MFTFX"]]; ix = ew[0].index
for e in ew[1:]: ix = ix.intersection(e.index)
g = ew[0].loc[ix].copy(); g["f"] = sum(e.f.loc[ix] for e in ew) / len(ew)
for a, b in [("2014-07", "2026"), ("2015", "2026")]: W.append(fund(g[a:b], "Equal mix of 7 funds", f"{a}-{b}")); blend(g[a:b], "Equal mix of 7 funds", f"{a}-{b}")
pd.DataFrame(W).to_csv(f"{O}/funds.csv", index=False, float_format="%.2f"); pd.DataFrame(B).to_csv(f"{O}/blend.csv", index=False, float_format="%.2f")
# Data: aqr.com/-/media/AQR/Documents/Insights/Data-Sets/{Time-Series-Momentum-Factors-Monthly,Century-of-Factor-Premia-Monthly}.xlsx;
# mba.tuck.dartmouth.edu/.../F-F_Research_Data_Factors_CSV.zip (unzipped in ff/); query1.finance.yahoo.com/v8/finance/chart/TICKER (y_TICKER.json). All fetched 2026-12-29.
