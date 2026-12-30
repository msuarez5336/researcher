"""Statistical gates of the R15 standard applied to the candidate R09 left open. Usage: python3 apply_standard.py DATA_DIR [OUT_DIR]. Writes apply_standard.csv. About 15 seconds.
Reruns R09's rv_calc.py into a temporary folder, then tests short S&P 500 / long Nasdaq-100 variance (monthly, before costs)."""
import sys, tempfile, numpy as np, pandas as pd
from statistics import NormalDist
H = sys.path[0] + "/../../2026-12-29-qd-vol-relative-value/calc/rv_calc.py"; OUT = sys.argv[2] if len(sys.argv) > 2 else "."; tmp = tempfile.mkdtemp()
sys.argv = [sys.argv[0], sys.argv[1], tmp]; sys.path[0] = H.rsplit("/", 1)[0]; exec(open(H).read()); Z = NormalDist(); G_ = .5772156649
ca = pd.read_csv(f"{tmp}/cross_asset.csv"); md = pd.read_csv(f"{tmp}/mini_dispersion.csv")
PTS = A; A = ca[(ca.window == "2011-04") & (ca.end == "2026-10")]; B_ = ca[(ca.window == "2010-01") & (ca.end == "2026-10") & ca.trade.isin(["Short SPX, long NDX", "Short RUT, long SPX"])]; C_ = md[md.end == "2026-10"].drop_duplicates("trade")
S = pd.concat([A, B_, C_]).sharpe.values / 12 ** .5; N1 = len(S); sd = S.std(ddof=1); S2 = S[S > -.8 / 12 ** .5]; rows = []
def psr(x, ref): s = x.mean() / x.std(); se = ((1 - x.skew() * s + (x.kurt() + 2) / 4 * s * s) / (len(x) - 1)) ** .5; return Z.cdf((s - ref) / se), se, s
for a, b in [("2010-01", "2026-10"), ("2010-01", "2019-12"), ("2020-01", "2026-10")]:
    x = (G.SPX - G.NDX)[a:b].dropna(); row = ca[(ca.trade == "Short SPX, long NDX") & (ca.window == a) & (ca.end == b)]; ref = (float(row.spx_sharpe.iloc[0]) if len(row) else np.nan) / 12 ** .5; p0, se, s = psr(x, 0)
    for N_, sd, nt in ((len(S2), S2.std(ddof=1), "without the long-only single-stock leg"), (N1, S.std(ddof=1), "all trades tried"), (2 * N1, S.std(ddof=1), "both directions counted")):
        e0 = sd * ((1 - G_) * Z.inv_cdf(1 - 1 / N_) + G_ * Z.inv_cdf(1 - 1 / (N_ * np.e))); d = psr(x, e0)[0]
        rows.append(dict(trade="Short SPX, long NDX", start=a, end=b, months=len(x), sharpe=s * 12 ** .5, skew=x.skew(), kurtosis=x.kurt() + 3, psr_above_zero=p0, trials=N_, trials_counted=nt, sharpe_expected_by_luck=e0 * 12 ** .5, deflated_sharpe=d, psr_above_spx=psr(x, ref)[0], min_track_record_years=(1 + (1 - x.skew() * s + (x.kurt() + 2) / 4 * s * s) * (Z.inv_cdf(.95) / (s - e0)) ** 2) / 12 if s > e0 else np.inf))
pd.DataFrame(rows).round(3).to_csv(f"{OUT}/apply_standard.csv", index=False); print(N1, sorted((S * 12 ** .5).round(2)))
# second luck test: joint block bootstrap of every trade tried, each shifted to a zero mean, so correlation, skew and fat tails stay (after White's reality check)
a, b = "2011-04", "2026-10"; X8 = ["SPX", "GLD", "USO", "TLT", "SLV", "GDX", "EEM", "EWZ"]; P8 = PTS.loc[a:b]; Q8 = R.reindex(P8.index)[X8].where(P8[X8].notna()); V8 = P8[X8].where(Q8.notna()); rk = Q8.rank(axis=1); n8 = V8.notna().sum(axis=1)
hi, lo = V8.where(rk.gt(n8 - 2, axis=0)).mean(axis=1), V8.where(rk <= 2).mean(axis=1); s5 = P8[S5].mean(axis=1)
M = pd.DataFrame({"richest-cheapest": hi - lo, "richest": hi, "all": V8.mean(axis=1), "SPX-GLD": P8.SPX - P8.GLD, "SPX-TLT": P8.SPX - P8.TLT, "USO-SPX": P8.USO - P8.SPX, "SPX-EEM": P8.SPX - P8.EEM, "SPX-NDX": P8.SPX - P8.NDX, "RUT-SPX": P8.RUT - P8.SPX,
    "SPX": P8.SPX, "dispersion": P8.SPX - s5, "half dispersion": P8.SPX - .5 * s5, "long singles": -s5}).dropna(); sr = lambda Y: Y.mean(axis=0) / Y.std(axis=0) * 12 ** .5
W_ = M.values; W0 = W_ - W_.mean(axis=0); obs = sr(W_); n_ = len(W_); rng = np.random.default_rng(3); rows = []
for bl in (1, 6, 12):
    st = rng.integers(0, n_, (5000, n_ // bl + 1)); ix = ((st[:, :, None] + np.arange(bl)) % n_).reshape(5000, -1)[:, :n_]; mx1 = np.array([sr(W0[i]).max() for i in ix]); mx2 = np.array([abs(sr(W0[i])).max() for i in ix]); k = list(M.columns).index("SPX-NDX")
    for nm, mx in (("one direction each", mx1), ("both directions", mx2)): rows.append(dict(trade="Short SPX, long NDX", start=a, end=b, months=n_, trials=len(obs), block_months=bl, directions=nm, sharpe=obs[k], best_by_luck_95pct=np.quantile(mx, .95), chance_luck_beats_it=(mx >= obs[k]).mean()))
pd.DataFrame(rows).round(3).to_csv(f"{OUT}/reality_check.csv", index=False); print(M.shape, dict(zip(M.columns, obs.round(2))))
