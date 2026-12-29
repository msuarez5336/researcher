"""Own measurements for run R08. Usage: python3 vrp_calc.py DATA_DIR [OUT_DIR]   (needs numpy, pandas)
Data: fetch_data.py. All series cut at 2026-12-28. Indexes are theoretical (no trading costs);
fund prices are dividend-adjusted closes, so net of fund fees and fund trading costs, before the holder's own costs and tax.
Writes vrp.csv, vrp_beta.csv, strategies.csv, events.csv, funds.csv, premium_sold.csv."""
import json, sys, numpy as np, pandas as pd
D = sys.argv[1]; O = sys.argv[2] if len(sys.argv) > 2 else "."
END = "2026-12-28"
def cboe(s):
    d = pd.read_csv(f"{D}/{s}.csv"); d.index = pd.to_datetime(d.DATE)
    x = d.iloc[:, -1].astype(float); return x[x > 0][:END]
def yh(s, adj=True):
    r = json.load(open(f"{D}/y_{s}.json"))["chart"]["result"][0]
    q = r["indicators"]; v = q["adjclose"][0]["adjclose"] if adj else q["quote"][0]["close"]
    t = pd.to_datetime(r["timestamp"], unit="s").normalize()
    x = pd.Series(v, t, dtype=float).dropna(); return x[~x.index.duplicated(keep="last")][:END]
def ols(y, X, lag):
    X = np.column_stack([np.ones(len(y))] + X); b, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ b; XtX = np.linalg.inv(X.T @ X); u = X * e[:, None]; S = u.T @ u
    for l in range(1, lag + 1):
        G = u[l:].T @ u[:-l]; S += (1 - l / (lag + 1)) * (G + G.T)
    r2 = 1 - e.var() / y.var() if y.var() > 0 else np.nan
    return b, b / np.sqrt(np.diag(XtX @ S @ XtX)), r2

# ---------- A. implied minus realised ----------
def vrp(iv, px, days):
    """Implied vol index (points) against close-to-close realised vol over the next `days` calendar days.
    Variance annualised on calendar time (365/days), as the Cboe indexes do; days=1 means next trading day, x252."""
    lr2 = np.log(px / px.shift(1)) ** 2; c = lr2.cumsum(); rows = []
    for t in iv.index:
        if t not in c.index: continue
        if days == 1:
            i = c.index.get_loc(t)
            if i + 1 >= len(c): continue
            e = c.index[i + 1]; rv = lr2.iloc[i + 1] * 252
        else:
            e = t + pd.Timedelta(days=days)
            if e > px.index[-1]: continue
            e = c.index[c.index.searchsorted(e, side="right") - 1]; rv = (c[e] - c[t]) * 365 / days
        rows.append((t, iv[t], np.sqrt(rv) * 100, px[e] / px[t] - 1))
    return pd.DataFrame(rows, columns=["t", "iv", "rv", "ret"]).set_index("t")
def summ(d, days, **k):
    v = d.iv - d.rv; lag = max(1, int(days * 1.5 * 252 / 365))
    pay = 1 - (d.rv / d.iv) ** 2
    return dict(k, start=str(d.index[0])[:10], end=str(d.index[-1])[:10], n_days=len(d), iv_mean=d.iv.mean(), rv_mean=d.rv.mean(),
        vrp_volpts_mean=v.mean(), t_hac=ols(v.values, [], lag)[1][0], vrp_volpts_median=v.median(), share_days_iv_above_rv=(v > 0).mean(),
        vrp_varpts_mean=(d.iv ** 2 - d.rv ** 2).mean(), short_var_payoff_mean=pay.mean(), t_payoff=ols(pay.values, [], lag)[1][0],
        ratio_sum_rv2_iv2=(d.rv ** 2).sum() / (d.iv ** 2).sum(), worst_payoff=pay.min(), worst_date=str(pay.idxmin())[:10])
spx = cboe("SPX"); M = {}
for name, iv, px, days in [("S&P 500 30d (VIX)", "VIX", spx, 30), ("S&P 500 next day (VIX1D)", "VIX1D", spx, 1), ("S&P 500 9d (VIX9D)", "VIX9D", spx, 9),
        ("S&P 500 93d (VIX3M)", "VIX3M", spx, 93), ("S&P 500 184d (VIX6M)", "VIX6M", spx, 184)] + [(f"{a} 30d ({i})", i, yh(a), 30) for a, i in
        [("NDX", "VXN"), ("RUT", "RVX"), ("GLD", "GVZ"), ("USO", "OVX"), ("TLT", "VXTLT"), ("SLV", "VXSLV"), ("GDX", "VXGDX"), ("EEM", "VXEEM"), ("EWZ", "VXEWZ"),
         ("AAPL", "VXAPL"), ("AMZN", "VXAZN"), ("GOOGL", "VXGOG"), ("GS", "VXGS"), ("IBM", "VXIBM")]]:
    M[name] = (vrp(cboe(iv), px, days), days)
rows = []; PER = [("1990", "1999"), ("2000", "2009"), ("2010", "2019"), ("2020", "2026"), ("1990", "2009"), ("2010", "2026"), ("2022-05-13", "2026"), ("2023", "2026")]
for n, (d, days) in M.items():
    rows.append(summ(d, days, market=n, period="all"))
    for a, b in PER:
        s = d[a:b]
        if n.startswith("S&P") and len(s) > 200 and s.index[0] <= pd.Timestamp(a) + pd.Timedelta(days=15): rows.append(summ(s, days, market=n, period=f"{a}-{b}"))
    s = d["2011-03-16":]
    if d.index[0] <= pd.Timestamp("2011-03-16"): rows.append(summ(s, days, market=n, period="common 2011-03-16 on"))
pd.DataFrame(rows).round(3).to_csv(f"{O}/vrp.csv", index=False)

# short-variance payoff regressed on the S&P 500 return over the same 30 days, month-end observations
d = M["S&P 500 30d (VIX)"][0]; m = d.groupby(d.index.to_period("M")).tail(1); rows = []
for a, b in [("1990", "2026"), ("1990", "2009"), ("2010", "2026"), ("2010", "2019"), ("2020", "2026")]:
    s = m[a:b]; y = (1 - (s.rv / s.iv) ** 2).values; r = s.ret.values
    b0, t0, _ = ols(y, [], 3); b1, t1, r1 = ols(y, [r], 3); b2, t2, r2 = ols(y, [r, np.minimum(r, 0)], 3)
    rows.append(dict(period=f"{a}-{b}", n=len(s), mean=b0[0], t_mean=t0[0], sharpe_ann=y.mean() / y.std(ddof=1) * 12 ** .5, beta=b1[1], alpha_linear=b1[0], t_alpha=t1[0], r2=r1,
        share_from_beta=1 - b1[0] / b0[0], alpha_with_downside=b2[0], t_alpha_down=t2[0], beta_down_extra=b2[2], r2_down=r2))
pd.DataFrame(rows).round(3).to_csv(f"{O}/vrp_beta.csv", index=False)
rows = []   # same regression with the unscaled gap VIX^2 - RV^2 (variance points), the form Dew-Becker and Giglio use
for a, b in [("1990", "2009"), ("2010", "2022"), ("2010", "2026"), ("2010", "2019"), ("2023", "2026"), ("2010", "2026 without 2020-02-28")]:
    s = m[a:b[:4]]; s = s[s.index != "2020-02-28"] if "without" in b else s; r = s.ret.values
    for nm, y in [("gap VIX2-RV2", (s.iv ** 2 - s.rv ** 2).values), ("payoff 1-RV2/VIX2", (1 - (s.rv / s.iv) ** 2).values)]:
        b0, t0, _ = ols(y, [], 3); b1, t1, r1 = ols(y, [r], 3); e = y - b1[0] - b1[1] * r
        rows.append(dict(period=f"{a}-{b}", measure=nm, n=len(s), mean=b0[0], t_mean=t0[0], beta=b1[1], alpha=b1[0], t_alpha=t1[0], info_ratio_ann=b1[0] / e.std(ddof=2) * 12 ** .5, share_from_beta=1 - b1[0] / b0[0]))
pd.DataFrame(rows).round(3).to_csv(f"{O}/vrp_beta_gap.csv", index=False)

# ---------- B. strategies against the S&P 500 at equal risk ----------
tr, irx = yh("SP500TR"), yh("IRX")
def mret(x): return x.groupby(x.index.to_period("M")).last().pct_change().dropna()
rf = (irx.groupby(irx.index.to_period("M")).last() / 100 / 12).shift(1)
def mdd(x):
    dd = x / x.cummax() - 1; lo = dd.idxmin(); pk = x[:lo].idxmax(); rec = x[lo:][x[lo:] >= x[pk]]
    return dd.min(), pk, lo, (rec.index[0] if len(rec) else None)
def stat(x, bench, a, b):
    ix = x.index.intersection(bench.index); x, bn = x[ix], bench[ix]   # returns first, then the window, so its first month counts
    f = pd.concat([mret(x), mret(bn), rf], axis=1, keys=list("xbf")).dropna()[a[:7]:b]; x, bn = x[a:b], bn[a:b]; yrs = len(f) / 12
    cagr = lambda r: (1 + r).prod() ** (1 / yrs) - 1
    ex, eb = f.x - f.f, f.b - f.f; B, T, r2 = ols(ex.values, [eb.values], 3); Bd, Td, _ = ols(ex.values, [eb.values, np.minimum(eb.values, 0)], 3)
    w = f.x.std() / f.b.std(); D1, p, l, r = mdd(x); 
    lo, hi = 0.0, 3.0   # benchmark weight (rest in bills, monthly rebalanced) with the same monthly drawdown
    mm = lambda r: ((1 + r).cumprod() / (1 + r).cumprod().cummax().clip(lower=1) - 1).min()
    for _ in range(40):
        mid = (lo + hi) / 2
        if mm(f.f + mid * eb) > mm(f.x): lo = mid
        else: hi = mid
    return dict(start=str(f.index[0]), end=str(f.index[-1]), cagr=cagr(f.x), vol=f.x.std() * 12 ** .5, sharpe=ex.mean() / ex.std() * 12 ** .5, bench_cagr=cagr(f.b), bench_vol=f.b.std() * 12 ** .5,
        bench_sharpe=eb.mean() / eb.std() * 12 ** .5, beta=B[1], alpha_ann=B[0] * 12, t_alpha=T[0], alpha_down_ann=Bd[0] * 12, t_alpha_down=Td[0], up_beta=Bd[1], down_beta=Bd[1] + Bd[2],
        equal_vol_weight=w, bench_cagr_equal_vol=cagr(f.f + w * eb), bench_cagr_equal_beta=cagr(f.f + B[1] * eb), equal_dd_weight=mid, bench_cagr_equal_dd=cagr(f.f + mid * eb),
        maxdd=D1, dd_peak=str(p)[:10], dd_trough=str(l)[:10], dd_recovered=str(r)[:10], bench_maxdd=mdd(bn)[0], skew=f.x.skew(), worst_month=f.x.min())
IDX = "PUT BXM BXMD PUTY WPUT CNDR BFLY CMBO CLL PPUT VXTH".split(); rows = []
for s in IDX:
    x = cboe(s)
    if s == "PUT": x = x["2007":]
    for a, b in [("1988-01", "2026"), ("1988-01", "2009"), ("2007-01", "2026"), ("2010-01", "2026"), ("2010-01", "2019"), ("2020-01", "2026")]:
        if x.index[0] <= pd.Timestamp(a) + pd.Timedelta(days=10): rows.append(dict(index=s, window=f"{a} to {b}", **stat(x, tr, a, b)))
pd.DataFrame(rows).round(4).to_csv(f"{O}/strategies.csv", index=False)
rows = []
for s, bn in [("WTPI", "SPY"), ("XYLD", "SPY"), ("JEPI", "SPY"), ("SPYI", "SPY"), ("XDTE", "SPY"), ("GATEX", "SPY"), ("JHEQX", "SPY"), ("QYLD", "QQQ"), ("JEPQ", "QQQ"), ("RYLD", "SPY"), ("SVOL", "SPY"), ("TAIL", "SPY"), ("CAOS", "SPY")]:
    rows.append(dict(fund=s, bench=bn, **stat(yh(s), yh(bn), "1980", "2026")))
rows.append(dict(fund="GATEX 2010 on", bench="SPY", **stat(yh("GATEX"), yh("SPY"), "2010-01", "2026")))
pd.DataFrame(rows).round(4).to_csv(f"{O}/funds.csv", index=False)

# ---------- C. crash events: fall from the pre-event high, and calendar days from that high to recovery ----------
EV = [("Oct 1987", "1987-08-01", "1988-01-31"), ("2007-09", "2007-07-01", "2009-06-30"), ("Feb 2018", "2018-01-15", "2018-03-15"), ("Mar 2020", "2020-02-01", "2020-04-30"),
      ("2022", "2021-12-15", "2022-12-31"), ("Aug 2024", "2024-07-10", "2024-08-31"), ("Apr 2025", "2025-02-10", "2025-05-15")]
KEY = ["1987-10-19", "2008-10-15", "2018-02-05", "2020-03-16", "2024-08-05", "2025-04-04"]; rows = []
S = {s: cboe(s) for s in IDX}; S["PUT"] = S["PUT"]["2007":]; S["S&P 500 price"] = spx; S["S&P 500 TR"] = tr
for n, x in S.items():
    for (e, a, b), k in zip(EV, KEY[:4] + [None] + KEY[4:]):
        w = x[a:b]
        if len(w) < 20 or x.index[0] > pd.Timestamp(a): continue
        dd, pk, lo, _ = mdd(w); rec = x[lo:][x[lo:] >= x[pk]]; r1 = x.pct_change()
        rows.append(dict(event=e, series=n, peak=str(pk)[:10], trough=str(lo)[:10], fall=dd, recovered=str(rec.index[0])[:10] if len(rec) else "not yet",
            days_peak_to_recovery=(rec.index[0] - pk).days if len(rec) else None, key_day=k, key_day_return=r1.get(pd.Timestamp(k)) if k else None))
pd.DataFrame(rows).sort_values(["event", "series"]).round(4).to_csv(f"{O}/events.csv", index=False)

# ---------- D. size of the premium sold, to turn a cost per premium dollar into a yearly drag ----------
v = cboe("VIX"); rows = []
for a, b in [("1990", "2009"), ("2007", "2026"), ("2010", "2026"), ("2023", "2026")]:
    x = v[a:b].mean() / 100
    rows.append(dict(period=f"{a}-{b}", mean_vix=x * 100, atm_1m_premium_pct_spot=.4 * x * 12 ** -.5 * 100, premium_sold_per_year_pct=.4 * x * 12 ** -.5 * 1200,
        drag_if_cost_1pct_of_premium=.4 * x * 12 ** -.5 * 12, drag_if_cost_5pct=.4 * x * 12 ** -.5 * 60))
pd.DataFrame(rows).round(3).to_csv(f"{O}/premium_sold.csv", index=False)

# ---------- E. same calendar window, different expiries: payoff of selling variance held to expiry, non-overlapping ----------
rows = []
for n in ["S&P 500 next day (VIX1D)", "S&P 500 9d (VIX9D)", "S&P 500 30d (VIX)", "S&P 500 93d (VIX3M)"]:
    d, days = M[n]; d = d["2022-05-13":]; step = 1 if days == 1 else int(round(days * 252 / 365)); per = 252 / step
    A = []
    for o in range(step):   # average over all start offsets
        s = d.iloc[o::step]; p = 1 - (s.rv / s.iv) ** 2; g = (s.iv ** 2 - s.rv ** 2) * step / 252   # g: variance points actually accrued per trade
        b, _, _ = ols(p.values, [s.ret.values], 0) if len(p) > 5 else ([np.nan] * 2, 0, 0)
        A.append((p.mean(), p.mean() / p.std() * per ** .5, g.mean() / g.std() * per ** .5, p.min(), b[0] / b[1] if b[1] else np.nan, b[0]))
    a = np.nanmean(A, 0)
    rows.append(dict(market=n, start=str(d.index[0])[:10], trades_per_year=per, mean_payoff=a[0], sharpe_equal_premium=a[1], sharpe_equal_vega=a[2], avg_worst_payoff=a[3], beta_adjusted_payoff=a[5], iv_mean=d.iv.mean(), rv_mean=d.rv.mean()))
pd.DataFrame(rows).round(3).to_csv(f"{O}/horizon.csv", index=False)

# ---------- F. did the 30-day premium shrink? month-end observations, difference in means after 2010 and time trend ----------
rows = []
post = (m.index >= "2010").astype(float); yrs = (m.index - m.index[0]).days.values / 3652.5
for nm, y in [("vol points", (m.iv - m.rv).values), ("variance points", (m.iv ** 2 - m.rv ** 2).values), ("payoff 1-RV2/IV2", (1 - (m.rv / m.iv) ** 2).values), ("log(IV/RV)", np.log(m.iv / m.rv).values)]:
    b, t, _ = ols(y, [post], 6); c, tc, _ = ols(y, [yrs], 6)
    rows.append(dict(measure=nm, n=len(y), mean_1990_2009=b[0], change_after_2010=b[1], t_change=t[1], trend_per_decade=c[1], t_trend=tc[1]))
pd.DataFrame(rows).round(3).to_csv(f"{O}/decay.csv", index=False)

# strategy alphas before and after 2010 (monthly, linear S&P 500 beta), with a test of the change
rows = []; eb = mret(tr) - rf
for s in "BXMD PUTY CNDR BFLY CMBO PPUT".split():
    f = pd.concat([mret(cboe(s)) - rf, eb], axis=1, keys=list("xb")).dropna()["1988-01":]; p = (f.index >= "2010-01").astype(float)
    b, t, _ = ols(f.x.values, [f.b.values, p, p * f.b.values], 3)
    rows.append(dict(index=s, alpha_1988_2009=b[0] * 12, t_pre=t[0], change_in_alpha=b[2] * 12, t_change=t[2]))
pd.DataFrame(rows).round(4).to_csv(f"{O}/alpha_change.csv", index=False)

# ---------- G. wings, from index records: selling one put with and without a long put 5% below the market ----------
# PPUT = S&P 500 plus a long 5% out-of-the-money one-month put, so (PPUT return - S&P 500 TR return) is the wing's return on S&P 500 notional.
wing = mret(cboe("PPUT")) - mret(tr); rows = []
for nm, s, a in [("at-the-money put (PUT)", "PUT", "2007-01"), ("at-the-money put (PUT)", "PUT", "2010-01"), ("2% OTM put (PUTY)", "PUTY", "1988-02"), ("2% OTM put (PUTY)", "PUTY", "1988-02/2009-12"), ("2% OTM put (PUTY)", "PUTY", "2010-01")]:
    lo, hi = (a.split("/") + ["2026-12"])[:2]; x = mret(cboe(s)["2007":] if s == "PUT" else cboe(s))
    f = pd.concat([x, wing, mret(tr), rf], axis=1, keys=list("xwbf")).dropna()[lo:hi]; n = len(f) / 12
    sp = f.x + f.w; g = lambda r: (1 + r).prod() ** (1 / n) - 1; dd = lambda r: ((1 + r).cumprod() / (1 + r).cumprod().cummax().clip(lower=1) - 1).min()
    ex, exs, eb_ = f.x - f.f, sp - f.f, f.b - f.f
    k = exs.std() / ex.std(); B, T, _ = ols(ex.values, [eb_.values], 3); Bs, Ts, _ = ols(exs.values, [eb_.values], 3)
    rows.append(dict(short_leg=nm, start=str(f.index[0]), end=str(f.index[-1]), naked_cagr=g(f.x), wing_return_ann=f.w.mean() * 12, naked_excess_ann=ex.mean() * 12, spread_excess_ann=exs.mean() * 12, share_of_excess_given_up=-f.w.mean() / ex.mean(),
        naked_vol=ex.std() * 12 ** .5, spread_vol=exs.std() * 12 ** .5, naked_sharpe=ex.mean() / ex.std() * 12 ** .5, spread_sharpe=exs.mean() / exs.std() * 12 ** .5, naked_alpha=B[0] * 12, t1=T[0], spread_alpha=Bs[0] * 12, t2=Ts[0], spread_beta=Bs[1],
        naked_mdd_monthly=dd(f.x), spread_mdd_monthly=dd(sp), naked_scaled_to_spread_vol_excess=k * ex.mean() * 12, naked_scaled_mdd=dd(f.f + k * ex), naked_worst=f.x.min(), spread_worst=sp.min(), naked_scaled_worst=(f.f + k * ex).min()))
pd.DataFrame(rows).round(4).T.to_csv(f"{O}/wings.csv", header=False)

# ---------- H. are the post-2010 index alphas driven by the Covid crash? ----------
rows = []
for s in IDX:
    x = cboe(s); x = x["2007":] if s == "PUT" else x
    f = pd.concat([mret(x) - rf, eb], axis=1, keys=list("xb")).dropna()["2010-01":]; g_ = f.drop([pd.Period("2020-02"), pd.Period("2020-03")])
    (b, t, _), (c, u, _) = (ols(q.x.values, [q.b.values], 3) for q in (f, g_))
    rows.append(dict(index=s, alpha_2010_on=b[0] * 12, t=t[0], alpha_without_feb_mar_2020=c[0] * 12, t_without=u[0]))
pd.DataFrame(rows).round(4).to_csv(f"{O}/alpha_ex_covid.csv", index=False)
