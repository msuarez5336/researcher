"""Download the daily series used by rv_calc.py. Usage: python3 fetch_data.py DATA_DIR   (about 30 seconds)
Cboe index closes and VX contract files from cdn.cboe.com (free); prices from Yahoo Finance's chart API."""
import json, os, sys, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
H = {"User-Agent": "Mozilla/5.0"}; out = sys.argv[1]; C = "https://cdn.cboe.com/"
CBOE = ("VIX VIX3M VIX6M VIX9D VVIX SKEW COR1M COR3M DSPX VIXEQ SPX PUT PUTY BXM BXMD RXM PPUT CLL VXTH VPD VPN LOVOL SHORTVOL LONGVOL "
        "GVZ OVX VXTLT VXSLV VXGDX VXEEM VXEWZ VXN RVX VXAPL VXAZN VXGOG VXGS VXIBM").split()
BIG = ("AAPL MSFT AMZN GOOGL JPM JNJ XOM PG V MA HD KO PEP MRK PFE CVX WMT CSCO INTC ORCL IBM BAC WFC C GS MS T VZ CMCSA DIS MCD "
       "NKE ABT UNH LLY AMGN GILD QCOM TXN NVDA ADBE COST LOW CAT BA HON UPS MMM GE MO SLB COP AXP USB BMY MDT TGT LMT F SBUX").split()
YAHOO = "^SP500TR ^IRX ^NDX ^RUT SPY SVXY SVIX UVXY VXX VIXY VIXM UVIX SVOL GLD USO TLT SLV GDX EEM EWZ".split() + BIG
for d in ("vx", "vxa"): os.makedirs(f"{out}/{d}", exist_ok=True)
rd = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=40).read()
jobs = [(f"{C}api/global/us_indices/daily_prices/{s}_History.csv", f"{s}.csv") for s in CBOE]
jobs += [(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(s)}?period1=0&period2=1798600000&interval=1d", f"y_{s.strip('^')}.json") for s in YAHOO]
lst = json.loads(rd("https://www.cboe.com/us/futures/market_statistics/historical_data/product/list/VX/"))
jobs += [(C + x["path"], "vx/" + os.path.basename(x["path"])) for v in lst.values() for x in v if x["duration_type"] == "M"]
jobs += [(f"{C}resources/futures/archive/volume-and-price/CFE_{m}{y:02d}_VX.csv", f"vxa/CFE_{m}{y:02d}_VX.csv") for y in range(7, 14) for m in "FGHJKMNQUVXZ"]
def get(j):
    if os.path.exists(f"{out}/{j[1]}"): return
    try: open(f"{out}/{j[1]}", "wb").write(rd(j[0]))
    except Exception as e: return f"FAIL {j[1]} {e}"
with ThreadPoolExecutor(8) as ex: r = [x for x in ex.map(get, jobs) if x]
print(len(jobs), "files,", len(r), "failed"); print("\n".join(r))
