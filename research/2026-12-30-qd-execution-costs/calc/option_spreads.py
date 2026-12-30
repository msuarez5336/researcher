"""SPY and AAPL near-the-money quoted spreads (DoltHub end-of-day quotes). Median, in cents, volatility points (spread / vega) and % of mid.
Usage: python3 option_spreads.py DATA_DIR OUT_DIR"""
import sys, json, glob, pandas as pd
D, O = sys.argv[1:3]
x = pd.concat([pd.DataFrame(json.load(open(f))) for f in glob.glob(f"{D}/dolt_*.json")]).drop_duplicates(["date", "act_symbol", "expiration", "strike", "call_put"])
for c in ("strike", "bid", "ask", "vol", "delta", "vega"): x[c] = x[c].astype(float)
x["dte"] = (pd.to_datetime(x.expiration) - pd.to_datetime(x.date)).dt.days; x = x[(x.bid > 0) & (x.ask > x.bid) & x.delta.abs().between(.4, .6)]
x["cents"] = (x.ask - x.bid) * 100; x["volpts"] = (x.ask - x.bid) / x.vega; x["pct_mid"] = (x.ask - x.bid) / (x.ask + x.bid) * 200
x["tenor"] = pd.cut(x.dte, [0, 14, 24, 40, 70], labels=["1-14d", "15-24d", "25-40d", "41-70d"]); x["year"] = x.date.str[:4]
HOL = ["2023-09-04", "2023-11-23", "2024-02-19", "2024-05-27", "2024-11-28", "2025-02-17", "2025-05-26", "2025-11-27", "2026-02-16", "2026-05-25", "2026-11-26", "2026-12-25"]    # US market holidays: stale quotes
x = x[~x.date.isin(HOL) & (x.date >= "2023-08-01")].reset_index(drop=True)
x["period"] = "normal, Aug 2023 to Aug 2026"; x.loc[x.date.between("2025-04-02", "2025-04-11"), "period"] = "stress, Apr 2025"; x.loc[x.date >= "2026-11-01", "period"] = "recent, Nov to Dec 2026"
def t(g): return g.agg(days=("date", "nunique"), quotes=("cents", "size"), median_cents=("cents", "median"), median_volpts=("volpts", "median"), mean_volpts=("volpts", "mean"), p75_volpts=("volpts", lambda v: v.quantile(.75)), median_pct_mid=("pct_mid", "median"), first=("date", "min"), last=("date", "max")).reset_index()
r = pd.concat([t(x.groupby(["act_symbol", "period", "tenor"], observed=True)), t(x[x.tenor == "25-40d"].assign(period="month " + x.date.str[:7]).groupby(["act_symbol", "period", "tenor"], observed=True))]); r = r[r.quotes > 0]
r.to_csv(f"{O}/option_spreads.csv", index=False, float_format="%.3f"); print(r.round(3).to_string())
