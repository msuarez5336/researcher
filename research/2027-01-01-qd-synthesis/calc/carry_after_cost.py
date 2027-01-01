"""Commodity carry: two return records less R16's costs. Usage: python3 carry_after_cost.py DATA_DIR OUT_DIR. About 15 seconds. Needs numpy, pandas, openpyxl.
DATA_DIR/cent.xlsx = https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/Century-of-Factor-Premia-Monthly.xlsx (before costs).
The draft's 2005-2025 figure (5.98% a year, t 2.86) is typed in from Table 6, Panel C. Costs are the 1-month-signal totals in R16's carry_cost.csv, at about twice the capital in positions.
A constant cost lowers the mean and leaves the standard error unchanged."""
import sys, os, datetime as dt, numpy as np, pandas as pd, openpyxl
D, O = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(f"{D}/cent.xlsx", read_only=True, data_only=True); rows = list(ws[ws.sheetnames[0]].iter_rows(values_only=True)); k = rows[18].index("Commodities Carry"); x = {}
for r in rows[19:]:
    d = r[0]
    if d in (None, ""): continue
    if isinstance(d, str): d = dt.datetime.strptime(d, "%m/%d/%Y")
    if isinstance(r[k], (int, float)): x[pd.Period(d, "M")] = r[k]
x = pd.Series(x); out = []; rec = []
for a, b in (("2005-01", "2025-12"), ("2005-01", "2009-12"), ("2010-01", "2025-12"), ("2010-01", "2026-02")):
    z = x[a:b]; se = z.std() / len(z) ** .5 * 1200; rec.append((f"AQR factor", a, b, len(z), z.mean() * 1200, z.mean() * 1200 / se, z.std() * 12 ** .5 * 100))
rec.append(("Qiao-Rouwenhorst draft", "2005-01", "2025-12", 252, 5.98, 2.86, 5.98 / (2.86 / 21 ** .5)))
c = pd.read_csv(f"{H}/../../2026-12-30-qd-execution-costs/calc/carry_cost.csv"); c = c[c.signal == "1-month signal"]
for n, a, b, m, mu, t, vol in rec:
    out.append(dict(record=n, start=a, end=b, months=m, account="before costs", cost_pct_yr=0, return_pct_yr=mu, t=t, vol_pct=vol, sharpe=mu / vol))
    for _, q in c.iterrows(): r = mu - q.total_pct; out.append(dict(record=n, start=a, end=b, months=m, account=f"USD {q.capital:,.0f}{'' if q.scenario == 'base' else ', spreads doubled'}", cost_pct_yr=q.total_pct, return_pct_yr=r, t=r / (mu / t), vol_pct=vol, sharpe=r / vol))
r = pd.DataFrame(out); r.to_csv(f"{O}/carry_after_cost.csv", index=False, float_format="%.2f"); print(r.round(2).to_string())
