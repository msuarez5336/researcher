"""Simon and Campasano's published VIX futures basis rule, in their sample and after it. Usage: python3 basis_rule.py DATA_DIR [OUT_DIR]
Rule (their Table 4): front contract with 10+ business days to settlement; daily roll = (future - VIX) / business days left; short one contract if roll > 0.10,
buy one if roll < -0.10; hold 5 trading days; one position at a time; hedge with the S&P 500. $1,000 a point.
Differences from the paper: daily settlements, not bid and ask; hedge beta from an expanding regression of futures changes on S&P 500 returns,
re-estimated at each entry on earlier data only (minimum 126 days), without their time-to-settlement term. Signal and entry use the same close, as in the paper; lag=1 enters a day later.
Writes basis_rule.csv."""
import sys, numpy as np, pandas as pd
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "."]
src = open(sys.path[0] + "/rv_calc.py").read().split("def leg(k):")[0]; exec(src)     # reuse its loaders and the contract panel
vi = vix.reindex(days).ffill().values; px = cboe("SPX").reindex(days).ffill(); sr = px.pct_change().fillna(0).values; rows = []; allt = []
j10 = np.array([np.argmax(bd[i] >= 10) for i in range(N)]); F = V[np.arange(N), j10]; n10 = bd[np.arange(N), j10]; roll = (F - vi) / n10
d1 = np.array([V[i + 1, j10[i]] - V[i, j10[i]] if i + 1 < N else np.nan for i in range(N)]); nx = np.append(sr[1:], np.nan)
for lag in (0, 1):
    i = 126; tr_ = []
    while i + 5 + lag < N:
        s = -1 if roll[i] > .10 else 1 if roll[i] < -.10 else 0
        if not s or np.isnan(roll[i]): i += 1; continue
        a = i + lag; j = j10[a]; z = ~np.isnan(d1[:i - 1]); beta = np.cov(d1[:i - 1][z], nx[:i - 1][z])[0, 1] / nx[:i - 1][z].var(ddof=1)
        p = s * (V[a + 5, j] - V[a, j]) * 1000; h = -s * beta * (px.iloc[a + 5] / px.iloc[a] - 1) * 1000
        tr_.append((days[a], s, p, h, V[a, j])); i = a + 5
    t = pd.DataFrame(tr_, columns=["t", "side", "fut", "hedge", "price"]).set_index("t"); t["lag"] = lag; allt.append(t)
    for a, b in [("2007", "2026"), ("2007", "2011"), ("2012", "2026"), ("2012", "2017"), ("2018", "2026")]:
        for sd, nm in [(-1, "short"), (1, "long"), (0, "both")]:
            x = t[a:b]; x = x if sd == 0 else x[x.side == sd]; yrs = {"2007": 19.25 if b == "2026" else 4.25, "2012": 15.0 if b == "2026" else 6.0, "2018": 9.0}[a]
            for hn, q in [("hedged", x.fut + x.hedge), ("unhedged", x.fut)]:
                n = q - 60; rows.append(dict(entry="same close" if lag == 0 else "next close", period=f"{a}-{b}", side=nm, hedge=hn, trades=len(q), gross_mean=q.mean(), net_mean=n.mean(), t_net=n.mean() / n.std() * len(n) ** .5, win=(n > 0).mean(), p10=n.quantile(.1), worst=n.min(),
                    worst_date=str(n.idxmin())[:10], sharpe_net=n.mean() / n.std() * (len(n) / yrs) ** .5, pct_of_price=(n / (x.price * 1000)).mean() * 100))
pd.DataFrame(rows).round(3).to_csv(f"{O}/basis_rule.csv", index=False)
