"""How often a deflated Sharpe ratio above 0.95 passes a strategy with no edge, and one with a real edge. Usage: python3 dsr_power.py [OUT_DIR]. Seconds. Writes dsr_power.csv.
N independent rules, one of them with the given true yearly Sharpe ratio, the rest zero; daily Normal returns, so estimated Sharpe ratios are Normal around the truth."""
import sys, numpy as np, pandas as pd
from statistics import NormalDist
Z = NormalDist(); g = .5772156649; rng = np.random.default_rng(7); Q = 20000; rows = []
for N in (1, 10, 50, 118):
    for Y in (5, 10, 17):
        T = 252 * Y
        null = (rng.standard_normal((Q, N)) / T ** .5).max(axis=1); cut = np.quantile(null, .95)          # threshold with an exact 5% error rate
        for s in (0, .5, 1, 1.5, 2):
            mu = np.zeros(N); mu[0] = s / 252 ** .5; e = rng.standard_normal((Q, N)) * ((1 + mu ** 2 / 2) / T) ** .5 + mu; j = e.argmax(axis=1); m = e.max(axis=1)
            e0 = e.std(axis=1, ddof=1) * ((1 - g) * Z.inv_cdf(1 - 1 / N) + g * Z.inv_cdf(1 - 1 / (N * np.e))) if N > 1 else 0
            ok = (m - e0) / ((1 + m * m / 2) / (T - 1)) ** .5 > 1.645; right = (j == 0) if s else True
            rows.append(dict(rules=N, years=Y, true_sharpe=s, share_passing_dsr=(ok & right).mean(), share_passing_exact_5pct=((m > cut) & right).mean()))
pd.DataFrame(rows).round(3).to_csv(f"{sys.argv[1] if len(sys.argv) > 1 else '.'}/dsr_power.csv", index=False)
