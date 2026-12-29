"""How many micro futures markets fit an account at a volatility target. Usage: python3 sizing_calc.py DATA_DIR OUT_DIR
Prices: Yahoo front contract closes, last two years to 2026-12-28 (f_*.json); sizes: AMP Futures contract table.
Position at an AVERAGE signal = account x target x IDM / N / (contract value x annual vol). IDM = 1/sqrt(w'Rw), w equal, R = daily correlations floored at 0.
A market 'fits' if that is at least 1 contract. One contract at an average signal still cannot be scaled down, only switched on or off."""
import sys, json, itertools, numpy as np, pandas as pd
D, O = sys.argv[1:3]
C = {"MES S&P 500": ("ES", 5, "stock"), "MNQ Nasdaq 100": ("NQ", 2, "stock"), "M2K Russell 2000": ("RTY", 5, "stock"), "MTN 10-year Treasury": ("TN", 100, "bond"),
     "M6E euro": ("6E", 12500, "fx"), "M6A Australian dollar": ("6A", 10000, "fx"), "M6B British pound": ("6B", 6250, "fx"), "MJY yen": ("6J", 1250000, "fx"),
     "MGC gold": ("GC", 10, "metal"), "SIL silver": ("SI", 1000, "metal"), "MHG copper": ("HG", 2500, "metal"), "MCL crude oil": ("CL", 100, "energy"), "MNG natural gas": ("NG", 1000, "energy"),
     "MZC corn": ("ZC", 5, "grain"), "MZW wheat": ("ZW", 5, "grain"), "MZS soybeans": ("ZS", 5, "grain")}
P = {}
for k, (t, m, g) in C.items():
    r = json.load(open(f"{D}/f_{t}.json"))["chart"]["result"][0]; x = pd.Series(r["indicators"]["quote"][0]["close"], pd.to_datetime(r["timestamp"], unit="s").normalize(), dtype=float).dropna()
    P[k] = x[~x.index.duplicated()][:"2026-12-28"]
P = pd.DataFrame(P); R = P.pct_change(fill_method=None); s = R.std(); R = R.clip(-5 * s, 5 * s, axis=1); vol = R.std() * 252 ** .5
last = P.ffill().iloc[-1]; val = pd.Series({k: last[k] * C[k][1] for k in C}); usd = val * vol
t = pd.DataFrame({"group": {k: C[k][2] for k in C}, "contract_value_usd": val, "annual_vol_pct": vol * 100, "one_contract_annual_risk_usd": usd}).sort_values("one_contract_annual_risk_usd")
t.to_csv(f"{O}/contract_risk.csv", float_format="%.0f"); print(t.round(0).to_string()); print()
cor = R.corr().clip(lower=0)
def idm(S): w = np.ones(len(S)) / len(S); return 1 / np.sqrt(w @ cor.loc[S, S].values @ w)
rows = []
for tgt in (.10, .15, .20):
    for acct in (25e3, 50e3, 100e3, 250e3, 500e3):
        best = []
        for n in range(1, len(C) + 1):            # cheapest-risk markets first, but one per group before seconds
            order = t.assign(k=t.groupby("group").cumcount()).sort_values(["k", "one_contract_annual_risk_usd"]).index[:n].tolist()
            pos = acct * tgt * idm(order) / n / usd[order]
            if (pos >= 1).all(): best = (order, pos)
        S, pos = best if best else ([], pd.Series(dtype=float))
        allm = list(C); pa = acct * tgt * idm(allm) / len(allm) / usd[allm]
        rows.append(dict(target_vol_pct=tgt * 100, account=acct, markets_all_with_1plus=len(S), groups=len({C[k][2] for k in S}), median_contracts=pos.median() if len(S) else np.nan, markets=", ".join(k.split()[0] for k in S),
            of_all16_with_1plus=int((pa >= 1).sum()), of_all16_with_2plus=int((pa >= 2).sum()), mes_contracts=pa["MES S&P 500"]))
r = pd.DataFrame(rows); r.to_csv(f"{O}/sizing.csv", index=False, float_format="%.2f"); print(r.to_string())
