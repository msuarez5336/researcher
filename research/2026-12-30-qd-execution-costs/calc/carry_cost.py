"""Candidate 2: yearly cost of a long-short commodity carry program, by account size. Usage: python3 carry_cost.py OUT_DIR (reads futures_spreads.csv there)
Gross exposure 2 x capital (1 long, 1 short, the convention of Koijen et al. 2018), spread equally over the markets that fit. Yearly trading per dollar of position =
signal changes (their turnover 3.6 a year for one-month carry = 7.2 one-way trades per dollar of position; 1.1 = 2.2 for the 12-month version) + two trades per roll.
Per trade: half the spread (EDGE estimate, never below one tick; thin micros ASSUMED) + commission + exchange fee (Interactive Brokers, seen 2026-12-30)."""
import sys, numpy as np, pandas as pd
O = sys.argv[1]; f = pd.read_csv(f"{O}/futures_spreads.csv").set_index("contract")
# market: (full-size, micro, rolls a year ASSUMED from the usual active months)
M = dict(crude=("CL", "MCL", 12), heating_oil=("HO", None, 12), gasoline=("RB", None, 12), natgas=("NG", "MNG", 12), gold=("GC", "MGC", 5), silver=("SI", "SIL", 5), copper=("HG", "MHG", 5), platinum=("PL", None, 4),
    corn=("ZC", "MZC", 5), wheat=("ZW", "MZW", 5), kc_wheat=("KE", None, 5), soybeans=("ZS", "MZS", 7), soyoil=("ZL", "MZL", 8), soymeal=("ZM", "MZM", 8), cattle=("LE", None, 6), hogs=("HE", None, 8), feeder=("GF", None, 8), sugar=("SB", None, 4), coffee=("KC", None, 5), cocoa=("CC", None, 5), cotton=("CT", None, 4))
FEE = dict(CL=1.5, HO=1.5, RB=1.5, NG=1.6, GC=1.65, SI=1.65, HG=1.65, PL=1.65, ZC=2.15, ZW=2.15, KE=2.15, ZS=2.15, ZL=2.15, ZM=2.15, LE=2.1, HE=2.1, GF=2.1, SB=2.1, KC=2.1, CC=2.1, CT=2.1,
    MCL=.6, MNG=.7, MGC=.7, SIL=.7, MHG=.7, MZC=.5, MZW=.5, MZS=.5, MZL=.5, MZM=.5)          # SIL not on the fee page: ASSUMED as MGC
THIN = {"MZC", "MZW", "MZS", "MZL", "MZM"}; fee = lambda c: FEE[c] + .01 + (.25 if c.startswith("M") or c == "SIL" else .85)
def side(c, thin):                                      # dollars per contract per trade
    x = f.loc[c]; w = thin * x.tick_usd if c in THIN else max(x.tick_usd, x.edge_spread_usd); return w / 2, fee(c)
u = []
for c in FEE: a, b = side(c, 2); v = f.loc[c].contract_value_usd; u.append(dict(contract=c, value_usd=v, half_spread_usd=a, fee_usd=b, half_spread_bp=a / v * 1e4, fee_bp=b / v * 1e4, total_bp=(a + b) / v * 1e4, spread_basis="ASSUMED 2 ticks" if c in THIN else "estimated"))
u = pd.DataFrame(u); u.to_csv(f"{O}/contract_costs.csv", index=False, float_format="%.3g"); print(u.round(2).to_string())
rows = []
for cap in (25e3, 100e3, 500e3):
    for turn, tn in ((7.2, "1-month signal"), (2.2, "12-month signal")):
        for thin, mult, sc in ((2, 1, "base"), (4, 2, "stress: spreads doubled")):
            order = sorted(M, key=lambda m: f.loc[M[m][1] or M[m][0]].contract_value_usd)      # smallest contracts first; as many markets as fit
            n = max(n for n in range(1, len(M) + 1) if f.loc[M[order[n - 1]][1] or M[order[n - 1]][0]].contract_value_usd <= 1.5 * 2 * cap / n); keep = order[:n]; slot = 2 * cap / n
            pos = {}; sp = fe = gross = 0
            for m in keep:
                full, mic, rolls = M[m]; vf = f.loc[full].contract_value_usd; nf = int(slot // vf) if mic else max(1, round(slot / vf)); L = [(full, nf)]
                if mic: L.append((mic, max(0 if nf else 1, round((slot - nf * vf) / f.loc[mic].contract_value_usd))))
                for c, n in L:
                    if n == 0: continue
                    a, b = side(c, thin); T = turn + 2 * rolls; a *= 1 if c in THIN else mult; sp += n * T * a; fe += n * T * b; gross += n * f.loc[c].contract_value_usd; pos[c] = n
            scale = 2 * cap / gross                     # express at the same gross exposure
            rows.append(dict(capital=cap, signal=tn, scenario=sc, markets=len(keep), gross_x_capital=gross / cap, spread_pct=sp / cap * scale * 100, fee_pct=fe / cap * scale * 100, total_pct=(sp + fe) / cap * scale * 100, total_usd=(sp + fe) * scale, positions=" ".join(f"{k}:{v}" for k, v in pos.items())))
r = pd.DataFrame(rows); r["net_of_4.6"] = 4.57 - r.total_pct; r["net_sharpe"] = r["net_of_4.6"] / 17.08; r["data_270usd_pct"] = 270 / r.capital * 100
r.to_csv(f"{O}/carry_cost.csv", index=False, float_format="%.3f"); print(r.round(2).to_string())
