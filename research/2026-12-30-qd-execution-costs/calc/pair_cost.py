"""Candidate 1: short S&P 500, long Nasdaq-100 30-day at-the-money straddles, monthly. Usage: python3 pair_cost.py OUT_DIR (reads option_spreads.csv there)
Cost in volatility points per unit of vega = cents / vega. Vega of an at-the-money option = 0.3989 x price x sqrt(30/365) / 100 per point."""
import sys, numpy as np, pandas as pd
O = sys.argv[1]; P = dict(SPY=736.27, QQQ=674.72, XSP=739.34, XND=277.56)     # closes 2026-12-29 (Yahoo)
V = {k: .3989 * p * (30 / 365) ** .5 for k, p in P.items()}                      # dollars per volatility point, one contract (x100 / 100)
s = pd.read_csv(f"{O}/option_spreads.csv"); m = lambda per: s[(s.act_symbol == "SPY") & (s.period == per) & (s.tenor == "25-40d")].iloc[0]
now, recent, stress = m("normal, Aug 2023 to Aug 2026"), m("recent, Nov to Dec 2026"), m("stress, Apr 2025")
# R09: 0.701 points a month before costs, Sharpe 0.959, against 0.919 for the mix; alpha 0.75, t 2.9
mean, sr, mix, alpha, t = .701, .959, .919, .75, 2.9; sd = mean * 12 ** .5 / sr; se = alpha / t
BE = dict(tie_with_mix=mean - mix * sd / 12 ** .5, alpha_t_falls_to_2=alpha - 2 * se, alpha_gone=alpha)
print({k: round(v, 3) for k, v in V.items()}, {k: round(v, 3) for k, v in BE.items()})
FEE = dict(SPY=.70, QQQ=.70, XSP=.70, XND=.70)     # assumed: 0.65 commission plus about 0.05 regulatory; customer exchange fee 0.00 on XSP (under 10) and XND
rows = []
def case(name, a, b, wa, wb, k, sides, basis):     # wa, wb: full quoted spread in volatility points; k: share of it paid per side
    sp = k * (wa + wb) * sides; fee = 2 * sides * (FEE[a] / (2 * V[a]) + FEE[b] / (2 * V[b])); c = sp + fee; va = 2 * V[a]
    rows.append(dict(case=name, legs=f"{a}/{b}", sides=sides, share_of_spread_paid=k, spread_a_pts=wa, spread_b_pts=wb, spread_cost_pts=sp, fee_pts=fee, total_pts_per_month=c, usd_per_month_per_short_straddle=c * va,
        gross_usd=mean * va, net_alpha_pts=alpha - c, net_alpha_t=(alpha - c) / se, net_sharpe=(mean - c) * 12 ** .5 / sd, basis=basis))
q, h = now.median_volpts, recent.median_volpts; A = "SPY measured (end of day); QQQ ASSUMED equal in points"
for sides, w in ((2, "round trip"), (1, "entry only, held to expiry")):
    case(f"{w}, trade at once", "SPY", "QQQ", q, q, .5, sides, A); case(f"{w}, patient limit", "SPY", "QQQ", q, q, .28, sides, A)
case("round trip, trade at once, QQQ twice as wide", "SPY", "QQQ", q, 2 * q, .5, 2, "SPY measured; QQQ ASSUMED twice SPY")
case("round trip, trade at once, Nov-Dec 2026 spreads", "SPY", "QQQ", h, h, .5, 2, A); case("round trip, patient limit, Nov-Dec 2026 spreads", "SPY", "QQQ", h, h, .28, 2, A); case("round trip, trade at once, April 2025 stress", "SPY", "QQQ", stress.median_volpts, stress.median_volpts, .5, 2, A)
x = 12.5 / V["XSP"]; case("entry only, trade at once", "XSP", "XND", x, x, .5, 1, "XSP 0.125 USD, one undated broker snapshot, UNVERIFIED; XND ASSUMED equal in points")
case("round trip, trade at once", "XSP", "XND", x, x, .5, 2, "same"); case("round trip, mid-session 2 cents", "SPY", "QQQ", 2 / V["SPY"], 2 / V["QQQ"], .5, 2, "2 cents each: UNVERIFIED snapshot for SPY, ASSUMED for QQQ")
r = pd.DataFrame(rows); r.to_csv(f"{O}/pair_cost.csv", index=False, float_format="%.3f"); print(r.drop(columns="basis").round(3).to_string())
fs = 2 * (.7 / V["SPY"] + .7 / V["QQQ"])
for n, w in (("normal", q), ("recent", h)): print(n, "QQQ full spread at which alpha t=2 (trade at once):", round(BE["alpha_t_falls_to_2"] - fs - w, 3), "points,", round((BE["alpha_t_falls_to_2"] - fs - w) * V["QQQ"], 1), "cents")
print("fees alone, round trip", round(fs, 4), "SPY leg alone, entry, at once", round(q / 2, 4))
# R08 check: half the spread once a month on one at-the-money option, % of notional a year
for n, w in (("arXiv 1996-2025 mean", .29), ("SPY normal median", q), ("SPY Nov-Dec 2026", h), ("SPY Apr 2025", stress.median_volpts)): print("R08", n, round(w / 2 * .3989 * (30 / 365) ** .5 * 12, 3), "% a year; both sides", round(w * .3989 * (30 / 365) ** .5 * 12, 3))
