"""Live after-cost records for run R19. Usage: python3 live_funds.py DATA_DIR OUT_DIR. About 10 seconds. Needs numpy, pandas.
DATA_DIR holds Yahoo daily chart files s_TICKER.json (dividend-adjusted closes), fetched from
https://query1.finance.yahoo.com/v8/finance/chart/TICKER?period1=1230768000&period2=1798761600&interval=1d&events=div
1) option_income.csv: funds and notes that sell calls on gold, silver, oil and long Treasuries, against the asset they hold, alone and mixed with T-bills.
2) trend_sleeve.csv: alpha of trend funds to the S&P 500, and a block bootstrap of the Sharpe ratio gain from putting 20% into them in place of T-bills."""
import sys, json, numpy as np, pandas as pd
D, O = sys.argv[1:3]; END = "2026-12-31"
def px(t):
    r = json.load(open(f"{D}/s_{t}.json"))["chart"]["result"][0]
    x = pd.Series(r["indicators"]["adjclose"][0]["adjclose"], pd.to_datetime(r["timestamp"], unit="s").normalize(), dtype=float).dropna(); return x[~x.index.duplicated()][:END]
mon = lambda x: x.groupby(x.index.to_period("M")).last().pct_change().dropna()      # first, partial month is dropped
irx = px("%5EIRX"); rf = (irx.groupby(irx.index.to_period("M")).last() / 1200).shift(1); sp = mon(px("%5ESP500TR"))
def ols(y, X, lag=3):                                                                # Newey-West t-values
    y = np.asarray(y, float); X = np.column_stack([np.ones(len(y))] + [np.asarray(x, float) for x in X]); b = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ b; A = np.linalg.inv(X.T @ X); u = X * e[:, None]; S = u.T @ u
    for l in range(1, lag + 1): G = u[l:].T @ u[:-l]; S += (1 - l / (lag + 1)) * (G + G.T)
    return b, b / np.sqrt(np.diag(A @ S @ A))
sh = lambda z: z.mean() / z.std() * 12 ** .5; cg = lambda z: ((1 + z).prod() ** (12 / len(z)) - 1) * 100
dd = lambda z: ((1 + z).cumprod() / (1 + z).cumprod().cummax().clip(lower=1) - 1).min() * 100
rows = []
for f, a, n in (("GLDI", "GLD", "gold"), ("IGLD", "GLD", "gold"), ("SLVO", "SLV", "silver"), ("USOI", "USO", "oil"), ("TLTW", "TLT", "long Treasuries")):
    d = pd.concat([mon(px(f)), mon(px(a)), sp, rf], axis=1, keys=list("fasr")).dropna(); ex, ea, es = d.f - d.r, d.a - d.r, d.s - d.r; w = ex.std() / ea.std(); mix = d.r + w * ea
    b, t = ols(ex, [ea]); b2, t2 = ols(ex, [ea, es])
    rows.append(dict(fund=f, sells_calls_on=n, start=str(d.index[0]), end=str(d.index[-1]), months=len(d), fund_pct_yr=cg(d.f), asset_pct_yr=cg(d.a), asset_tbill_mix_pct_yr=cg(mix), fund_sharpe=sh(ex), asset_sharpe=sh(ea), sp500_sharpe=sh(es),
        beta_to_asset=b[1], alpha_pct_yr=b[0] * 1200, t_alpha=t[0], alpha_two_factor_pct_yr=b2[0] * 1200, t_alpha_two_factor=t2[0], fund_maxdd_monthly_pct=dd(d.f), mix_maxdd_monthly_pct=dd(mix)))
r = pd.DataFrame(rows); r.to_csv(f"{O}/option_income.csv", index=False, float_format="%.2f"); print(r.round(2).T.to_string())
F = ["AQMIX", "ASFYX", "WTMF", "ABYIX", "PQTAX", "RYMFX", "MFTFX"]; M = pd.DataFrame({k: mon(px(k)) for k in F + ["DBMF", "KMLM", "CTA"]}); M["Seven-fund mix"] = M[F].mean(axis=1, skipna=False); rng = np.random.default_rng(1); rows = []
for k, s in (("Seven-fund mix", "2015-01"), ("DBMF", "2019-06"), ("KMLM", "2021-01"), ("CTA", "2022-04")):
    d = pd.concat([M[k], sp, rf], axis=1, keys=list("fsr")).loc[s:].dropna(); ex, es = (d.f - d.r).values, (d.s - d.r).values; n = len(d); b, t = ols(ex, [es]); mixx = .8 * es + .2 * ex
    st = rng.integers(0, n, (10000, n // 6 + 1)); ix = ((st[:, :, None] + np.arange(6)) % n).reshape(10000, -1)[:, :n]; S = lambda z: z.mean(1) / z.std(1, ddof=1) * 12 ** .5; g = S(mixx[ix]) - S(es[ix]); g0 = sh(pd.Series(mixx)) - sh(pd.Series(es))
    rows.append(dict(fund=k, start=str(d.index[0]), end=str(d.index[-1]), months=n, fund_sharpe=sh(pd.Series(ex)), sp500_sharpe=sh(pd.Series(es)), corr=np.corrcoef(ex, es)[0, 1], beta=b[1], alpha_pct_yr=b[0] * 1200, t_alpha=t[0], years_for_t2=n / 12 * (2 / t[0]) ** 2,
        sharpe_80_20_trend=sh(pd.Series(mixx)), sharpe_gain=g0, gain_5pct=np.quantile(g, .05), gain_95pct=np.quantile(g, .95), chance_gain_is_zero_or_less=(g <= 0).mean()))
r = pd.DataFrame(rows); r.to_csv(f"{O}/trend_sleeve.csv", index=False, float_format="%.3f"); print(r.round(3).T.to_string())
