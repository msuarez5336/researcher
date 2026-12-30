"""Own measurements for run R15, contract mechanics. Usage: python3 mechanics_calc.py DATA_DIR [OUT_DIR]. Writes mechanics.csv. Needs y_SPYD.json: Yahoo SPY daily bars with dividends.
1. Settlement: SPX monthly options settle on Friday's opening prints; how far is that from the closes a daily file offers? SPY open stands in for the opening settlement value.
2. Early assignment: short SPY calls priced by Black-Scholes at the VIX; what a backtest gains by never assigning a call whose same-strike put is worth less than the dividend.
3. Trend signal on a VIX futures series: spliced prices against the return of the contract held."""
import sys, json, math, re, numpy as np, pandas as pd
from statistics import NormalDist
H = sys.path[0] + "/../../2026-12-29-qd-vol-relative-value/calc/rv_calc.py"; OUT = sys.argv[2] if len(sys.argv) > 2 else "."
sys.argv = [sys.argv[0], sys.argv[1], OUT]; exec(open(H).read().split("def run(")[0]); Z = NormalDist().cdf; rows = []
r = json.load(open(f"{D}/y_SPYD.json"))["chart"]["result"][0]; q = r["indicators"]["quote"][0]; ix = pd.to_datetime(r["timestamp"], unit="s").normalize()
o, c = pd.Series(q["open"], ix, dtype=float)["2010":END], pd.Series(q["close"], ix, dtype=float)["2010":END]                    # split-adjusted, not dividend-adjusted
dv = pd.Series({pd.Timestamp(int(k), unit="s").normalize(): v["amount"] for k, v in r["events"]["dividends"].items()}).sort_index()["2010":END]
f3 = [d for d in pd.date_range("2010-01-01", END, freq="WOM-3FRI") if d in c.index]; f = lambda s: dict(mean_abs_pct=s.abs().mean() * 100, p95_abs_pct=s.abs().quantile(.95) * 100, worst_pct=s.abs().max() * 100, n=len(s))
x = pd.Series({d: o[d] / c[d] - 1 for d in f3}); y = pd.Series({d: o[d] / c[:d].iloc[-2] - 1 for d in f3})
rows += [dict(item="Friday open against Friday close, monthly expiry days", **f(x)), dict(item="Friday open against Thursday close, monthly expiry days", **f(y))]
sg = vix.reindex(c.index).ffill() / 100; rt = irx.reindex(c.index).ffill() / 100
def bs(S, K, T, s, r_, call): d1 = (math.log(S / K) + (r_ + s * s / 2) * T) / (s * T ** .5); d2 = d1 - s * T ** .5; return S * Z(d1) - K * math.exp(-r_ * T) * Z(d2) if call else K * math.exp(-r_ * T) * Z(-d2) - S * Z(-d1)
for nm, m in [("at the money", 1.0), ("5% in the money", .95), ("5% out of the money", 1.05)]:
    g = []; hit = 0; prem = []
    for e in dv.index:                                                        # call sold 30 days before each ex-dividend date, expiring 30 days after it
        i = c.index.get_indexer([e])[0]; j = i - 21
        if i < 22: continue
        K = c.iloc[j] * m; p = c.iloc[i - 1]; prem.append(bs(c.iloc[j], K, 60 / 365, sg.iloc[j], rt.iloc[j], True) / c.iloc[j]); a = 0.
        if p > K:
            put = bs(p - dv[e], K, 30 / 365, sg.iloc[i - 1], rt.iloc[i - 1], False)
            if put < dv[e]: hit += 1; a = (p - K) - bs(p - dv[e], K, 30 / 365, sg.iloc[i - 1], rt.iloc[i - 1], True)   # intrinsic owed on assignment less model value of the call after the dividend
        g.append(a / p)
    rows.append(dict(item=f"Short SPY call, {nm}, held across the ex-dividend date: false gain when assignment is ignored, % of notional a trade", mean_abs_pct=np.mean(g) * 100, p95_abs_pct=np.quantile(g, .95) * 100, worst_pct=max(g) * 100, n=len(g), share_assigned=hit / len(g), mean_premium_pct=np.mean(prem) * 100))
F1, nxt, _ = leg(1); held = pd.Series(np.append(0, (nxt / F1 - 1)[:-1]), days).fillna(0); sp = pd.Series(F1, days); true = (1 + held).cumprod()
for k in (60, 120, 250):
    s1, s2 = np.sign(sp / sp.shift(k) - 1), np.sign(true / true.shift(k) - 1); ok = s1.notna() & s2.notna(); r1_, r2_ = (s1.shift(1) * sp.pct_change())[ok], (s2.shift(1) * held)[ok]; rw = (s1.shift(1) * held)[ok]; S = lambda z: z.mean() / z.std() * 252 ** .5
    rows.append(dict(item=f"VIX futures {k}-day trend: share of days the spliced and held series give opposite signals", mean_abs_pct=(s1 != s2)[ok].mean() * 100, n=int(ok.sum()), sharpe_spliced_signal_and_return=S(r1_), sharpe_spliced_signal_held_return=S(rw), sharpe_held=S(r2_)))
pd.DataFrame(rows).round(3).to_csv(f"{OUT}/mechanics.csv", index=False)
