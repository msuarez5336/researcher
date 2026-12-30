"""Own measurements for run R15: what breaking a backtest rule does, on data already held. Needs numpy, pandas; about a minute.
Usage: python3 backtest_calc.py DATA_DIR [OUT_DIR]   (DATA_DIR is filled by ../../2026-12-29-qd-vol-relative-value/calc/fetch_data.py)
Writes crash_free.csv, windows.csv, leverage.csv, modelled_put.csv, overlap.csv, power.csv, trials.csv, walkforward.csv."""
import sys, itertools, math, numpy as np, pandas as pd
from statistics import NormalDist
H = sys.path[0] + "/../../2026-12-29-qd-vol-relative-value/calc/rv_calc.py"; OUT = sys.argv[2] if len(sys.argv) > 2 else "."
sys.argv = [sys.argv[0], sys.argv[1], OUT]; exec(open(H).read().split("T = {")[0])          # loaders, contract panel, run(), test()
Z = NormalDist(); r1 = lambda x: x.pct_change().dropna(); sh = lambda m: m.mean() / m.std() * 12 ** .5
exc = lambda s: (mon(r1(s)) - rf).dropna()                                                   # monthly return above T-bills
def psr(m, sr0=0.):
    """Bailey and Lopez de Prado: probability that the true monthly Sharpe ratio exceeds sr0, and its standard error"""
    s = m.mean() / m.std(); g3, g4 = m.skew(), m.kurt() + 3; se = ((1 - g3 * s + (g4 - 1) / 4 * s * s) / (len(m) - 1)) ** .5; return Z.cdf((s - sr0) / se), se
put, bxm, sv, vpd = (cboe(x) for x in ("PUT", "BXM", "SHORTVOL", "VPD"))
fr = run([(1, -1)], .25, .03); fm = mon(fr); eb = (mb - rf).dropna()

# 1. leave the crash out: same strategy, sample stopped just before and just after it
rows = []
for n, m, cuts in [("Short front VIX future, 25% of capital, after costs", fm, [("2010-01", "2018-01"), ("2010-01", "2018-02"), ("2010-01", "2020-01"), ("2010-01", "2020-03"), ("2010-01", "2026-12")]), ("Cboe SHORTVOL", exc(sv), [("2010-01", "2018-01"), ("2010-01", "2018-02"), ("2010-01", "2026-12")]),
                   ("Cboe PUT", exc(put), [("2010-01", "2020-01"), ("2010-01", "2020-03"), ("2010-01", "2026-12")]), ("Cboe BXM", exc(bxm), [("2003-01", "2007-12"), ("2003-01", "2008-12")])]:
    for a, b in cuts:
        x = m[a:b]; B = eb.reindex(x.index); c, T, _ = ols(x, [B]); rows.append(dict(strategy=n, start=a, end=b, months=len(x), sharpe=sh(x), spx_sharpe=sh(B), t=x.mean() / x.std() * len(x) ** .5, alpha=c[0] * 12, t_alpha=T[0], skew=x.skew(), worst_month=x.min(), psr=psr(x)[0]))
pd.DataFrame(rows).round(3).to_csv(f"{OUT}/crash_free.csv", index=False)
# 2. how often a short sample hides the worst loss: share of rolling windows whose worst month is under half the full-sample worst month
rows = []
for n, m in [("Short front VIX future, 25% of capital", fm), ("Cboe SHORTVOL", exc(sv)), ("Cboe PUT", exc(put)["2007-01":]), ("Cboe BXM", exc(bxm)["2007-01":]), ("S&P 500", eb["2007-01":])]:
    for y in (3, 5, 10):
        w = [m.iloc[i:i + 12 * y] for i in range(len(m) - 12 * y + 1)]; s = np.array([sh(x) for x in w]); rows.append(dict(strategy=n, first=str(m.index[0]), months=len(m), window_years=y, windows=len(w), full_worst=m.min(), share_hiding=np.mean([x.min() > m.min() / 2 for x in w]), full_sharpe=sh(m), sharpe_p10=np.quantile(s, .1), sharpe_p90=np.quantile(s, .9)))
pd.DataFrame(rows).round(3).to_csv(f"{OUT}/windows.csv", index=False)
# 3. the return denominator: the same put-write trade on full collateral and on a fraction of it (daily rebalanced, T-bill financing, no costs)
rows = []; pd_ = r1(put); rd = (irx.reindex(pd_.index).ffill() / 100 / 252).shift(1).fillna(0)
for L in (1, 2, 3, 5):
    for a in ("2010-01", "2007-01"):
        x = (rd + L * (pd_ - rd))[a:]; e = (1 + x).cumprod(); m = mon(x); rows.append(dict(strategy="Cboe PUT", start=a, exposure_to_capital=L, cagr=e.iloc[-1] ** (252 / len(x)) - 1, sharpe=sh((m - rf).dropna()), maxdd=mdd(x), worst_day=x.min(), mean_month_simple=m.mean()))
    x = pd_["2010-01":]; q = (put["2010-01":] / put["2010-01":].iloc[0])
pd.DataFrame(rows).round(4).to_csv(f"{OUT}/leverage.csv", index=False)
# 4. modelled prices: sell a one-month at-the-money S&P 500 put priced by Black-Scholes at the VIX, against Cboe PUT, which used real quotes
spc = cboe("SPX"); vx_ = vix.reindex(spc.index).ffill(); ir = irx.reindex(spc.index).ffill() / 100; qy = 0.019
f3 = [d for d in pd.date_range("2006-12-01", END, freq="WOM-3FRI")]; f3 = [spc.index[spc.index <= d][-1] for d in f3 if d >= spc.index[0]]; rows = []; mod = {}
def bsput(S, K, T, s, r): d1 = (math.log(S / K) + (r - qy + s * s / 2) * T) / (s * T ** .5); return K * math.exp(-r * T) * Z.cdf(-d1 + s * T ** .5) - S * math.exp(-qy * T) * Z.cdf(-d1)
for adj in (0, -2, -4):
    r_ = {}
    for a, b in zip(f3[:-1], f3[1:]):
        S = spc[a]; T = (b - a).days / 365; p = bsput(S, S, T, max(vx_[a] + adj, 5) / 100, ir[a]); r_[b] = ((S + p) * math.exp(ir[a] * T) - max(S - spc[b], 0)) / S - 1
    mod[adj] = pd.Series(r_)
act = pd.Series({b: put[:b].iloc[-1] / put[:a].iloc[-1] - 1 for a, b in zip(f3[:-1], f3[1:])}); tb = pd.Series({b: math.exp(ir[a] * (b - a).days / 365) - 1 for a, b in zip(f3[:-1], f3[1:])}); mk = pd.Series({b: tr[:b].iloc[-1] / tr[:a].iloc[-1] - 1 for a, b in zip(f3[:-1], f3[1:])})
for a0 in ("2007-02", "2010-01"):
    for n, x in [("Cboe PUT, real quotes", act)] + [(f"Model: at-the-money volatility = VIX{k:+d}" if k else "Model: at-the-money volatility = VIX", v) for k, v in mod.items()]:
        e = (x - tb)[a0:]; c, T, _ = ols(e, [(mk - tb)[a0:]]); y = len(e) / 12; rows.append(dict(series=n, start=a0, months=len(e), cagr=(1 + x[a0:]).prod() ** (1 / y) - 1, sharpe=sh(e), alpha=c[0] * 12, t_alpha=T[0], maxdd=mdd(x[a0:]), corr_with_put=x[a0:].corr(act[a0:])))
pd.DataFrame(rows).round(3).to_csv(f"{OUT}/modelled_put.csv", index=False)
# 5. overlapping trades: VIX and VXN variance trades opened every day, each held 21 trading days
vxn = cboe("VXN"); ndx = yh("NDX"); idx = spc.index.intersection(ndx.index).intersection(vxn.index); idx = idx[idx >= "2010"]; rows = []
fv = lambda p: (np.log(p.reindex(idx)).diff() ** 2 * 252 * 1e4)[::-1].rolling(21).mean()[::-1].shift(-1)
g = lambda iv, p: (iv.reindex(idx) ** 2 - fv(p)) / (2 * iv.reindex(idx))
for n, x in [("Short S&P 500 variance", g(vix, spc)), ("Short S&P 500, long Nasdaq-100 variance", g(vix, spc) - g(vxn, ndx))]:
    x = x.dropna(); rows.append(dict(trade=n, daily_trades=len(x), mean=x.mean(), t_naive=x.mean() / x.std() * len(x) ** .5, t_hac42=ols(x, [], 42)[1][0], t_nonoverlap=np.mean([x.iloc[k::21].mean() / x.iloc[k::21].std() * len(x.iloc[k::21]) ** .5 for k in range(21)])))
pd.DataFrame(rows).round(3).to_csv(f"{OUT}/overlap.csv", index=False)
# 6. years of data needed for a given true Sharpe ratio to reach t = 2 or 3 on average, and with 80% power; skew and fat tails widen it
rows = []
for s, n in [(.27, "Commodity carry since 2010 (R10)"), (.40, "Trend since 2010 (R10)"), (.5, ""), (.71, "Cboe PUT 2010-2026 (R08)"), (1., ""), (1.5, "")]:
    rows.append(dict(sharpe=s, example=n, years_t2=(2 / s) ** 2, years_t3=(3 / s) ** 2, years_t2_80pct=((2 + .8416) / s) ** 2, years_t3_80pct=((3 + .8416) / s) ** 2))
pd.DataFrame(rows).round({"years_t2": 1, "years_t3": 1, "years_t2_80pct": 1, "years_t3_80pct": 1}).to_csv(f"{OUT}/power.csv", index=False)
# 7. trial counting on real data: 288 variants of one idea, shorting the front VIX future when a filter is met
F1p = pd.Series(F1, days); vs = pd.Series(vi, days); base = run([(1, -1)], 1.0, 0, lag=0); cfg = []; R = []
bas = F1p / vs - 1; ma = {k: vs.rolling(k).mean() for k in (5, 20, 60)}; con3 = pd.Series(v3a, days) / vs - 1
for b, l, m, h in itertools.product((-9, 0, .02, .04, .06, .08), (15, 20, 25, 99), (0, 5, 20, 60), (1, 5, 21)):
    on = (bas > b) & (vs < l) & (True if not m else vs < ma[m]); on = on.astype(float).rolling(h).max().fillna(0).values                 # stay in for h days after the last signal
    cfg.append((b, l, m, h)); R.append(run([(1, -1)], .25 * on, .03).values)
R = np.array(R).T[126:]; dy = days[126:]; keep = R.std(axis=0) > 0; R = R[:, keep]; cfg = [c for c, k in zip(cfg, keep) if k]; NN = R.shape[1]
S = lambda X: X.mean(axis=0) / np.where(X.std(axis=0) > 0, X.std(axis=0), np.inf) * 252 ** .5; I = lambda a, b: (dy >= a) & (dy <= b); spd = pd.Series(spx - rfd, days)[126:]
def cscv(X, blocks=12):
    """probability of backtest overfitting: how often the in-sample winner lands below the out-of-sample median"""
    B = np.array_split(np.arange(len(X)), blocks); m1 = np.array([X[b].sum(axis=0) for b in B]); m2 = np.array([(X[b] ** 2).sum(axis=0) for b in B]); n = np.array([len(b) for b in B]); lo = []; oo = []; ii = []
    def s(ix): k = n[ix].sum(); a = m1[ix].sum(axis=0) / k; v = m2[ix].sum(axis=0) / k - a * a; return np.where(v > 1e-16, a / np.sqrt(np.maximum(v, 1e-16)), 0) * 252 ** .5
    for c in itertools.combinations(range(blocks), blocks // 2):
        c = list(c); o = [k for k in range(blocks) if k not in c]; si, so = s(c), s(o); j = si.argmax(); lo.append((so < so[j]).mean() + .5 * ((so == so[j]).mean())); ii.append(si[j]); oo.append(so[j])
    return np.mean(np.array(lo) <= .5), np.mean(ii), np.mean(oo)
rows = []
for a, b, c, d in [("2007-09", "2011-12-31", "2012-01-01", "2026-12-31"), ("2007-09", "2017-12-31", "2018-01-01", "2026-12-31"), ("2012-01-01", "2017-12-31", "2018-01-01", "2026-12-31"), ("2007-09", "2019-12-31", "2020-01-01", "2026-12-31")]:
    si, so = S(R[I(a, b)]), S(R[I(c, d)]); j = si.argmax(); T = I(a, b).sum(); sd = si.std() / 252 ** .5; g_ = .5772156649; e0 = sd * ((1 - g_) * Z.inv_cdf(1 - 1 / NN) + g_ * Z.inv_cdf(1 - 1 / (NN * math.e)))
    x = pd.Series(R[I(a, b)][:, j]); s = x.mean() / x.std(); se = ((1 - x.skew() * s + (x.kurt() + 2) / 4 * s * s) / (len(x) - 1)) ** .5
    rows.append(dict(select=f"{a} to {b}", test=f"{c} to {d}", variants=NN, best_in_sample=si[j], same_variant_later=so[j], median_in_sample=np.median(si), median_later=np.median(so), later_rank_pct=(so < so[j]).mean(), spx_later=S(spd[I(c, d)].values[:, None])[0], rank_corr=pd.Series(si).rank().corr(pd.Series(so).rank()), psr_one_trial=Z.cdf(s / se), expected_max_if_no_edge=e0 * 252 ** .5, deflated_sharpe=Z.cdf((s - e0) / se), best=str(cfg[j])))
t = pd.DataFrame(rows); p, i_, o_ = cscv(R); t["pbo_all"] = p; t["cscv_in"] = i_; t["cscv_out"] = o_; t.round(3).to_csv(f"{OUT}/trials.csv", index=False)
# pure noise: the same number of strategies with no edge at all, independent, same length
rng = np.random.default_rng(1); mx = [S(rng.standard_normal((252 * 5, 100)))[None].max() for _ in range(200)]; mx10 = [S(rng.standard_normal((252 * 10, 100))).max() for _ in range(200)]
# 8. walk-forward on the same variants: each year pick the best variant of the previous k years
rows = []; yr = dy.year
for k in (1, 2, 3, 5):
    for crit in ("sharpe", "mean"):
        pick = np.full(len(dy), np.nan)
        for y in range(2008 + k, 2027):
            tr_ = (yr >= y - k) & (yr < y); sc_ = S(R[tr_]) if crit == "sharpe" else R[tr_].mean(axis=0); pick[yr == y] = R[yr == y][:, sc_.argmax()]
        w = pd.Series(pick, dy)
        for a, b in [("2013", "2017"), ("2018", "2026"), ("2013", "2026")]:
            z = w[a:b].dropna(); rows.append(dict(train_years=k, criterion=crit, period=f"{a}-{b}", sharpe=S(z.values[:, None])[0], spx=S(spd[a:b].values[:, None])[0], annual_excess=z.mean() * 252, maxdd=mdd(z)))
pd.DataFrame(rows).round(3).to_csv(f"{OUT}/walkforward.csv", index=False)
pd.DataFrame([dict(test="best of 100 strategies with zero true edge, 5 years of daily data", mean_best_sharpe=np.mean(mx), p95=np.quantile(mx, .95)), dict(test="best of 100 strategies with zero true edge, 10 years of daily data", mean_best_sharpe=np.mean(mx10), p95=np.quantile(mx10, .95))]).round(3).to_csv(f"{OUT}/noise.csv", index=False)
