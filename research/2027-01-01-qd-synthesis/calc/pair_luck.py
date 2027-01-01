"""Luck test of short S&P 500 / long Nasdaq-100 variance after R16's costs, and index-level premiums on gold, oil and Treasuries. Usage: python3 pair_luck.py DATA_DIR OUT_DIR. About 40 seconds.
Joint block bootstrap (six-month blocks, 4,000 draws) of the 13 trades tried in R09, each with its own average (or alpha) removed. A constant cost lowers the pair's result but not the luck threshold.
Statistic 1: Sharpe ratio. Statistic 2: t-value of alpha to the S&P 500 (plain standard errors in both the data and the draws). Data: R09's files. Writes pair_luck.csv and premium_by_asset.csv."""
import sys, os, tempfile, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); D_, O_ = sys.argv[1:3]; src = open(f"{H}/../../2026-12-30-qd-backtesting/calc/apply_standard.py").read()
src = src.replace("H = sys.path[0] + ", f"H = {H!r} + ").replace('"/../../2026', '"/../../2026'); src = src[:src.index("rows = []\nfor bl in")]
sys.argv = ["x", D_, tempfile.mkdtemp()]; exec(src)
k = list(M.columns).index("SPX-NDX"); F = fx.reindex(M.index); ok = F.notna().values; Y = W_[ok]; f = F.values[ok]; n = len(f); q = Y[:, k]
def al(Y, f):
    fc = f - f.mean(); b = (fc @ Y) / (fc @ fc); a = Y.mean(0) - b * f.mean(); e = Y - a - np.outer(f, b); return a, a / np.sqrt((e ** 2).sum(0) / (n - 2) * (1 / n + f.mean() ** 2 / (fc @ fc)))
a0, t0 = al(Y, f); se = a0[k] / t0[k]; YA = Y - a0; YS = Y - Y.mean(0); g = np.random.default_rng(3); st = g.integers(0, n, (4000, n // 6 + 1)); ix = ((st[:, :, None] + np.arange(6)) % n).reshape(4000, -1)[:, :n]
TS = np.array([YS[i].mean(0) / YS[i].std(0, ddof=1) for i in ix]) * 12 ** .5; TA = np.array([al(YA[i], f[i])[1] for i in ix]); cols = list(M.columns); outright = ["richest", "all", "SPX", "long singles"]; out = []
for nm, s in (("all 13 trades", range(13)), ("9 hedged trades", [i for i, c in enumerate(cols) if c not in outright]), ("this trade alone", [k])):
    s = list(s); mS, mA = TS[:, s].max(1), TA[:, s].max(1)
    for lab, c in (("none", 0), ("patient orders, normal spreads", .106), ("trading at once, normal spreads", .163), ("trading at once, Nov-Dec 2026 spreads", .407)):
        so = (q.mean() - c) / q.std(ddof=1) * 12 ** .5; to = (a0[k] - c) / se
        out.append(dict(trades_counted=nm, cost_case=lab, cost_pts_month=c, start=str(M.index[ok][0]), end=str(M.index[ok][-1]), months=n, sharpe=so, chance_of_luck_sharpe=(mS >= so).mean(), t_alpha=to, chance_of_luck_alpha=(mA >= to).mean()))
r = pd.DataFrame(out); r.to_csv(f"{O_}/pair_luck.csv", index=False, float_format="%.3f"); print(r.drop(columns=["start", "end"]).round(3).to_string())
out = []
for nm in ("SPX", "GLD", "USO", "TLT"):
    for a in ("2010-01", "2018-01"): v = vtest(PTS[nm][a:"2026-12"].dropna(), trade=f"Short {nm} 30-day variance, before costs", window=a); out.append({c: v[c] for c in ("trade", "start", "end", "n", "mean_pts", "sharpe", "spx_sharpe", "alpha_pts", "t_alpha", "worst", "worst_month")})
r = pd.DataFrame(out); r.to_csv(f"{O_}/premium_by_asset.csv", index=False, float_format="%.3f"); print(r.round(2).to_string())
