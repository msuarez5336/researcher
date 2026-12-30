"""Own measurements for run R09. Usage: python3 rv_calc.py DATA_DIR [OUT_DIR]   (needs numpy, pandas; under a minute)
Data: fetch_data.py, all series cut at 2026-12-28. Every trade is tested against an S&P 500 total-return and T-bill mix with the same monthly volatility.
Because that mix has the S&P 500's Sharpe ratio at any weight, beating it is the same as having a higher Sharpe ratio.
Writes vx_trades.csv, vx_maturity.csv, products.csv, crash_days.csv, skew.csv, correlation.csv, mini_dispersion.csv, cross_asset.csv."""
import glob, json, re, sys, numpy as np, pandas as pd
D = sys.argv[1]; O = sys.argv[2] if len(sys.argv) > 2 else "."; END = "2026-12-28"
def cboe(s):
    d = pd.read_csv(f"{D}/{s}.csv"); d.index = pd.to_datetime(d.iloc[:, 0]); x = pd.to_numeric(d.iloc[:, -1], errors="coerce"); return x[x > 0].sort_index()[:END]
def yh(s):
    r = json.load(open(f"{D}/y_{s}.json"))["chart"]["result"][0]
    x = pd.Series(r["indicators"]["adjclose"][0]["adjclose"], pd.to_datetime(r["timestamp"], unit="s").normalize(), dtype=float).dropna()
    return x[~x.index.duplicated(keep="last")][:END]
def ols(y, X, lag=3):
    y = np.asarray(y, float); X = np.column_stack([np.ones(len(y))] + [np.asarray(x, float) for x in X]); b = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ b; A = np.linalg.inv(X.T @ X); u = X * e[:, None]; S = u.T @ u
    for l in range(1, lag + 1): G = u[l:].T @ u[:-l]; S += (1 - l / (lag + 1)) * (G + G.T)
    return b, b / np.sqrt(np.diag(A @ S @ A)), 1 - e.var() / y.var()
tr = yh("SP500TR"); irx = yh("IRX"); vix = cboe("VIX"); v3 = cboe("VIX3M")
mon = lambda r: (1 + r).groupby(r.index.to_period("M")).prod() - 1        # daily returns to monthly
rf = (irx.groupby(irx.index.to_period("M")).last() / 100 / 12).shift(1); mb = mon(tr.pct_change().dropna())
def mdd(r): x = (1 + r).cumprod(); return (x / x.cummax().clip(lower=1) - 1).min()
def test(r, a, b="2026-12", total=True, **k):
    """r: daily returns. total=False means r is a futures profit on capital, so T-bills are added."""
    m = mon(r[a:b]); f = pd.concat([m, mb, rf], axis=1, keys=list("xbf")).dropna()
    if not total: f.x = f.x + f.f
    n = len(f) / 12; g = lambda z: (1 + z).prod() ** (1 / n) - 1; ex, eb = f.x - f.f, f.b - f.f; w = ex.std() / eb.std(); sh = lambda z: z.mean() / z.std() * 12 ** .5
    B, T, _ = ols(ex, [eb]); Bd, Td, _ = ols(ex, [eb, np.minimum(eb, 0)]); j = ex - w * eb
    return dict(k, start=str(f.index[0]), end=str(f.index[-1]), months=len(f), cagr=g(f.x), mix_cagr=g(f.f + w * eb), vol=ex.std() * 12 ** .5, sharpe=sh(ex), spx_sharpe=sh(eb), beta=B[1], alpha=B[0] * 12, t_alpha=T[0],
        alpha_down=Bd[0] * 12, t_alpha_down=Td[0], down_beta=Bd[1] + Bd[2], t_minus_mix=ols(j, [])[1][0], maxdd=mdd(r[a:b]), worst_month=f.x.min(), worst_day=r[a:b].min())

# ---------- A. VIX futures by contract ----------
K = {}
for p in sorted(glob.glob(f"{D}/vxa/*.csv")) + sorted(glob.glob(f"{D}/vx/*.csv")):
    ln = [l.split(",") for l in open(p, encoding="utf-8", errors="replace")]; s = {}
    for r in ln:
        if len(r) < 11 or not re.match(r"\d", r[0]): continue
        q = float(r[6] or 0) or float(r[5] or 0)
        if q > 0: s[pd.to_datetime(r[0])] = q
    if not s: continue
    m = re.search(r"(\d{4}-\d\d-\d\d)\.csv", p); e = pd.Timestamp(m[1]) if m else max(s)
    for o in [o for o in K if abs((o - e).days) <= 4]: s = {**K.pop(o), **s}
    K[e] = s
P = pd.DataFrame(K).sort_index().sort_index(axis=1)["2007-03-26":END]; P = P[P.notna().sum(axis=1) >= 3]; days = P.index
exps = np.array(P.columns); ed, dd = P.columns.values.astype("datetime64[D]"), days.values.astype("datetime64[D]"); bd = np.array([np.busday_count(d, ed) for d in dd]); V = P.values; N = len(days)
first = np.array([np.argmax(bd[i] >= 6) for i in range(N)])                # nearest contract with 6+ weekdays left
def leg(k):
    """price of the k-th contract held from day i, and its price on day i+1"""
    j = np.minimum(first + k - 1, len(exps) - 1); a = V[np.arange(N), j]; b = np.append(V[np.arange(1, N), j[:-1]], np.nan); return a, b, j
vi = vix.reindex(days).ffill().values; v3a = v3.reindex(days).ffill().values; spx = tr.pct_change().reindex(days).fillna(0).values
rfd = (irx.reindex(days).ffill() / 100 / 252).shift(1).fillna(0).values
def run(legs, w, cost, lag=1, hedge=False):
    """legs: [(contract number, sign)]; w: notional per leg as a share of capital, scaled by the signal; signal known `lag` closes before entry.
    cost: points per contract per side, charged on opening, closing, rolling and resizing. Returns daily profit on capital."""
    w = np.nan_to_num(np.asarray(w, float) * np.ones(N)); w = np.concatenate([np.zeros(lag), w[:N - lag]]) if lag else w
    pnl = np.zeros(N)
    for k, sg in legs:
        a, b, j = leg(k); wk = np.where(np.isnan(a) | np.isnan(b), 0, w * sg); u = wk / np.where(np.isnan(a), 1, a)   # contracts per unit of capital
        g = u * (b - a); pnl[1:] += np.nan_to_num(g[:-1])
        same = np.append(False, j[1:] == j[:-1]); up = np.append(0, u[:-1]); pnl -= cost * np.where(same, abs(u - up), abs(u) + abs(up))
    s = pd.Series(pnl, days)
    if hedge:                                                               # S&P 500 hedge, beta from the previous 252 days only
        bs = pd.Series(spx - rfd, days); h = (s.rolling(252, min_periods=126).cov(bs) / bs.rolling(252, min_periods=126).var()).shift(1).fillna(0); s = s - h * bs
    return s
F1, _, _ = leg(1); F2, _, _ = leg(2); dte = bd[np.arange(N), first]; roll = (F1 - vi) / dte   # Simon and Campasano's daily roll
con = (F1 > vi).astype(float); cv = np.where(np.isnan(v3a), F2 > F1, v3a > vi).astype(float)
W = .25; sc = np.where(roll > .10, -1., np.where(roll < -.10, 1., 0.))
T = {"Short front, always": ([(1, -1)], W, False), "Short front if futures above VIX, else cash": ([(1, -1)], W * con, False), "Short front if VIX3M above VIX, else cash": ([(1, -1)], W * cv, False),
     "Short front if futures above VIX, S&P hedged": ([(1, -1)], W * con, True), "Basis rule: short if roll>0.10, long if <-0.10": ([(1, 1)], W * sc, False),
     "Basis rule, S&P hedged": ([(1, 1)], W * sc, True), "Basis rule, long side only": ([(1, 1)], W * np.maximum(sc, 0), False), "Basis rule, short side only": ([(1, 1)], W * np.minimum(sc, 0), False),
     "Calendar: short 1st, long 4th, equal notional": ([(1, -1), (4, 1)], W, False), "Calendar: short 1st, long 2x 4th": ([(1, -1), (4, 2)], W, False),
     "Calendar: short 1st, long 2x 4th, only if futures above VIX": ([(1, -1), (4, 2)], W * con, False), "Calendar: short 2nd, long 5th, equal notional": ([(2, -1), (5, 1)], W, False),
     "Long front, always": ([(1, 1)], W, False), "Long 4th, always": ([(4, 1)], W, False)}
rows = []; WIN = [("2007-04", "2026-12"), ("2007-04", "2011-12"), ("2010-01", "2026-12"), ("2012-01", "2026-12"), ("2018-03", "2026-12"), ("2020-04", "2026-12")]
for n, (L, w, h) in T.items():
    for c, cn in [(0, "none"), (.03, "0.03 pt a side"), (.06, "0.06 pt a side")]:
        s = run(L, w, c, hedge=h)
        for a, b in WIN: rows.append(test(s, a, b, total=False, trade=n, cost=cn))
vt = pd.DataFrame(rows); vt.round(4).to_csv(f"{O}/vx_trades.csv", index=False)
rows = []
for k in range(1, 8):
    for a, b in WIN[:1] + WIN[2:5]: rows.append(test(run([(k, -1)], W, .03), a, b, total=False, trade=f"short contract {k}", cost="0.03 pt a side"))
pd.DataFrame(rows).round(4).to_csv(f"{O}/vx_maturity.csv", index=False)

# ---------- B. indexes and live products ----------
rows = []; r1 = lambda x: x.pct_change().dropna()
for s, w in [("SHORTVOL", ["2006-01", "2010-01", "2018-03"]), ("LONGVOL", ["2006-01", "2010-01"]), ("VPD", ["2008-01", "2010-01", "2018-03"]), ("VPN", ["2008-07", "2010-01", "2018-03"]), ("VXTH", ["2006-04", "2010-01"]), ("LOVOL", ["2006-04", "2010-01"])]:
    for a in w: rows.append(test(r1(cboe(s)), a, series=s, kind="Cboe index, no trading costs"))
for s, a, b in [("SVXY", "2011-11", "2018-02"), ("SVXY", "2011-11", "2018-01"), ("SVXY", "2018-03", "2026-12"), ("SVIX", "2022-04", "2026-12"), ("SVOL", "2021-06", "2026-12"), ("VIXY", "2011-02", "2026-12"), ("VIXM", "2011-02", "2026-12"), ("UVXY", "2011-11", "2026-12"), ("VXX", "2018-02", "2026-12"), ("UVIX", "2022-04", "2026-12")]:
    rows.append(test(r1(yh(s)), a, b, series=s, kind="fund, after fund costs"))
sv = r1(cboe("SHORTVOL")); q = .25 * sv + .75 * (irx.reindex(sv.index).ffill() / 100 / 252)
for a in ["2006-01", "2010-01", "2018-03"]: rows.append(test(q, a, series="25% SHORTVOL + 75% T-bills", kind="daily rebalanced, no trading costs"))
s = r1(yh("SVXY"))["2018-03":]; sig = (v3 > vix.reindex(v3.index)).astype(float).shift(2)      # signal two closes earlier: decided at close t-2, traded at close t-1
for nm, z in [("SVXY only if VIX3M above VIX, else T-bills", s * sig.reindex(s.index).fillna(0) + (1 - sig.reindex(s.index).fillna(0)) * (irx.reindex(s.index).ffill() / 100 / 252))]: rows.append(test(z, "2018-03", series=nm, kind="fund, before trader's costs"))
pd.DataFrame(rows).round(4).to_csv(f"{O}/products.csv", index=False)
KD = ["2008-10-15", "2011-08-08", "2015-08-24", "2018-02-05", "2018-02-06", "2020-03-16", "2024-08-05", "2025-04-04"]; rows = []
Z = {"S&P 500 TR": r1(tr), "SHORTVOL": sv, "SVXY": r1(yh("SVXY")), "SVIX": r1(yh("SVIX")), "SVOL": r1(yh("SVOL")), "VIX close change": r1(vix), **{n: run(T[n][0], T[n][1], .03, hedge=T[n][2]) for n in list(T)[:5] + list(T)[8:10]}}
for n, x in Z.items(): rows.append({"series": n, **{d: x.get(pd.Timestamp(d), np.nan) for d in KD}})
pd.DataFrame(rows).round(4).to_csv(f"{O}/crash_days.csv", index=False)

# ---------- C. skew ----------
rows = []; pp, t1 = r1(cboe("PPUT")), r1(tr); wing = (pp - t1).dropna(); sk = cboe("SKEW")
for a, b in [("1988-01", "2026-12"), ("1988-01", "2009-12"), ("2010-01", "2026-12"), ("2018-03", "2026-12")]:
    rows.append(test(r1(cboe("RXM")), a, b, series="RXM risk reversal (sell 25-delta put, buy 25-delta call)"))
    rows.append(test(-wing, a, b, total=False, series="Sell 5% OTM one-month put (from PPUT)"))
    m = pd.concat([mon(-wing), mb - rf, mon(r1(cboe("PUTY"))) - rf], axis=1).dropna()[a:b]; B, t, r2 = ols(m.iloc[:, 0], [m.iloc[:, 1], m.iloc[:, 2]])
    rows.append(dict(series="Sell 5% OTM put, net of market and 2% OTM put-write", start=a, end=b, months=len(m), alpha=B[0] * 12, t_alpha=t[0], beta=B[1]))
    for nm, x in [("RXM", mon(r1(cboe("RXM"))) - rf)]:                       # split by the SKEW index at the previous month end, against its own past median
        ms = sk.groupby(sk.index.to_period("M")).last(); hi = (ms > ms.expanding(24).median()).shift(1); g = pd.concat([x, mb - rf, hi], axis=1, keys=["x", "b", "h"]).dropna()[a:b]
        for v in (True, False):
            z = g[g.h.astype(bool) == v]; B, t, _ = ols(z.x, [z.b], 0); rows.append(dict(series=f"{nm} after {'high' if v else 'low'} SKEW", start=a, end=b, months=len(z), beta=B[1], alpha=B[0] * 12, t_alpha=t[0]))
pd.DataFrame(rows).round(4).to_csv(f"{O}/skew.csv", index=False)

# ---------- D. correlation ----------
BIG = [s for s in open(sys.path[0] + "/fetch_data.py").read().split('BIG = ("')[1].split('").split')[0].replace('"', " ").split()]
lr = pd.DataFrame({s: np.log(yh(s)).diff() for s in BIG})["2005-06":]; lr = lr.loc[:, lr["2006":].notna().mean() > .9]; si = np.log(cboe("SPX")).diff().reindex(lr.index)
rows = []; obs = []
for nm, h in [("COR1M", 21), ("COR3M", 63)]:
    c = cboe(nm); me = [g[-1] for _, g in lr.groupby(lr.index.to_period("M")).groups.items()]
    for d in me:
        i = lr.index.get_loc(d)
        if d not in c.index or i + h >= len(lr) or d < pd.Timestamp("2006-01-01"): continue
        x = lr.iloc[i + 1:i + 1 + h].dropna(axis=1); q = x.corr().values; k = len(q); pw = (q.sum() - k) / (k * (k - 1))
        av = x.std(); z = si.iloc[i + 1:i + 1 + h]; ra = (z.var() - (av ** 2).sum() / k ** 2) / (av.mean() ** 2 - (av ** 2).sum() / k ** 2)
        obs.append(dict(index=nm, t=d, implied=c[d], pairwise=pw * 100, from_index=ra * 100, spx=tr.iloc[min(tr.index.get_loc(lr.index[i + h]), len(tr) - 1)] / tr[d] - 1, n=k))
ob = pd.DataFrame(obs)
for nm, lag in [("COR1M", 2), ("COR3M", 4)]:
    for a, b in [("2006", "2026"), ("2006", "2011"), ("2012", "2019"), ("2020", "2026"), ("2010", "2026"), ("2023", "2026")]:
        s = ob[ob["index"] == nm].set_index("t")[a:b]; r = dict(index=nm, period=f"{a}-{b}", n=len(s), stocks=s.n.median(), implied=s.implied.mean())
        for q in ("pairwise", "from_index"):
            g = s.implied - s[q]; B, t, _ = ols(g, [], lag); Bx, tx, r2 = ols(g, [s.spx], lag); r |= {f"{q}_realised": s[q].mean(), f"{q}_gap": B[0], f"{q}_t": t[0], f"{q}_beta_per_1pct": Bx[1] / 100, f"{q}_alpha": Bx[0], f"{q}_t_alpha": tx[0], f"{q}_share_positive": (g > 0).mean(), f"{q}_worst": g.min()}
        rows.append(r)
pd.DataFrame(rows).round(3).to_csv(f"{O}/correlation.csv", index=False)

# ---------- E. trades on 30-day variance at Cboe volatility-index levels, in volatility points per unit of vega ----------
def pts(iv, px, short=True):                                                 # profit of a short 30-day variance position held to expiry
    l2 = (np.log(px / px.shift(1)) ** 2).cumsum(); me = [g[-1] for _, g in iv.groupby(iv.index.to_period("M")).groups.items()]; r = {}
    for d in me:
        e = d + pd.Timedelta(days=30)
        if d not in l2.index or e > px.index[-1]: continue
        e = l2.index[l2.index.searchsorted(e, side="right") - 1]; rv2 = (l2[e] - l2[d]) * 365 / 30 * 1e4; r[d.to_period("M")] = (iv[d] ** 2 - rv2) / (2 * iv[d])
    return pd.Series(r)
sp = cboe("SPX"); A = {"SPX": pts(vix, sp)}; IV = {"SPX": vix}
for n, i, y in [("AAPL", "VXAPL", "AAPL"), ("AMZN", "VXAZN", "AMZN"), ("GOOGL", "VXGOG", "GOOGL"), ("GS", "VXGS", "GS"), ("IBM", "VXIBM", "IBM"), ("GLD", "GVZ", "GLD"), ("USO", "OVX", "USO"), ("TLT", "VXTLT", "TLT"), ("SLV", "VXSLV", "SLV"),
                ("GDX", "VXGDX", "GDX"), ("EEM", "VXEEM", "EEM"), ("EWZ", "VXEWZ", "EWZ"), ("NDX", "VXN", "NDX"), ("RUT", "RVX", "RUT")]:
    try: IV[n] = cboe(i); A[n] = pts(IV[n], yh(y))
    except Exception as e: print("skip", n, e)
A = pd.DataFrame(A); mr = {}
for d in [g[-1] for _, g in vix.groupby(vix.index.to_period("M")).groups.items()]:   # S&P 500 return over the same 30 days
    e = d + pd.Timedelta(days=30)
    if e <= tr.index[-1] and d >= tr.index[0]: mr[d.to_period("M")] = tr[:e].iloc[-1] / tr[:d].iloc[-1] - 1
mr = pd.Series(mr); fx = (mr - rf.shift(-1).reindex(mr.index)).dropna()
def vtest(x, **k):
    f = pd.concat([x, fx], axis=1, keys=list("xb")).dropna(); B, t, _ = ols(f.x, [f.b]); s = lambda z: z.mean() / z.std() * 12 ** .5
    return dict(k, start=str(f.index[0]), end=str(f.index[-1]), n=len(f), mean_pts=f.x.mean(), t_mean=ols(f.x, [])[1][0], median_pts=f.x.median(), sharpe=s(f.x), spx_sharpe=s(f.b), beta_per_1pct=B[1] / 100, alpha_pts=B[0], t_alpha=t[0], worst=f.x.min(), worst_month=str(f.x.idxmin()),
        points_to_match_mix=f.x.mean() - s(f.b) * f.x.std() / 12 ** .5)
rows = []; S5 = ["AAPL", "AMZN", "GOOGL", "GS", "IBM"]
for a, b in [("2011-01", "2026-12"), ("2011-01", "2019-12"), ("2020-01", "2026-12")]:
    G = A[a:b].dropna(subset=S5 + ["SPX"]); rows += [vtest(G.SPX, trade="Short S&P 500 variance", window=a), vtest(-G[S5].mean(axis=1), trade="Long 5 single-stock variances", window=a), vtest(G.SPX - G[S5].mean(axis=1), trade="Mini dispersion, equal vega", window=a),
        vtest(G.SPX - .5 * G[S5].mean(axis=1), trade="Mini dispersion, half vega in stocks", window=a)]
pd.DataFrame(rows).round(3).to_csv(f"{O}/mini_dispersion.csv", index=False)
rows = []; X = ["SPX", "GLD", "USO", "TLT", "SLV", "GDX", "EEM", "EWZ"]; X = [c for c in X if c in A]
sigr = {}                                                                    # signal: implied over realised of the previous 30 days, known at entry
for n in X:
    px = sp if n == "SPX" else yh(n); l = np.log(px / px.shift(1)) ** 2; rv = np.sqrt(l.rolling(21).mean() * 252) * 100; z = (IV[n] / rv.reindex(IV[n].index)).dropna(); sigr[n] = z.groupby(z.index.to_period("M")).last()
R = pd.DataFrame(sigr)
for a, b in [("2008-06", "2026-12"), ("2011-04", "2026-12"), ("2011-04", "2019-12"), ("2020-01", "2026-12")]:
    G, Q = A.loc[a:b, X], R.loc[a:b, X]; ix = G.index.intersection(Q.index); G, Q = G.loc[ix], Q.loc[ix]; G = G.where(Q.notna()); Q = Q.where(G.notna()); ok = G.notna().sum(axis=1) >= 6; G, Q = G[ok], Q[ok]
    if len(G) < 24: continue
    rk = Q.rank(axis=1); n = G.notna().sum(axis=1); hi = G.where(rk.gt(n - 2, axis=0)).mean(axis=1); lo = G.where(rk <= 2).mean(axis=1)
    rows += [vtest(hi - lo, trade="Short 2 richest, long 2 cheapest of 8 (implied/realised)", window=a), vtest(hi, trade="Short 2 richest only", window=a), vtest(G.mean(axis=1), trade="Short all, equal vega", window=a)]
    for u, v in [("SPX", "GLD"), ("SPX", "TLT"), ("USO", "SPX"), ("SPX", "EEM")]: rows.append(vtest((G[u] - G[v]).dropna(), trade=f"Short {u}, long {v}", window=a))
G = A[["NDX", "RUT", "SPX"]].dropna()
for a, b in [("2009-09", "2026-12"), ("2010-01", "2026-12"), ("2010-01", "2014-12"), ("2015-01", "2019-12"), ("2020-01", "2026-12")]:    # checked by period because it was picked from many pairs
    x = (G.SPX - G.NDX)[a:b]; rows.append(vtest(x, trade="Short SPX, long NDX", window=a)); w = x.drop(x.nlargest(3).index); rows.append(vtest(w, trade="Short SPX, long NDX, without its 3 best months", window=a))
for a in ["2004-02", "2010-01"]: rows += [vtest((G.NDX - G.SPX)[a:], trade="Short NDX, long SPX", window=a), vtest((G.RUT - G.SPX)[a:], trade="Short RUT, long SPX", window=a)]
pd.DataFrame(rows).round(3).to_csv(f"{O}/cross_asset.csv", index=False)
