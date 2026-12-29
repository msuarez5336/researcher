"""Download the daily series used by vrp_calc.py. Usage: python3 fetch_data.py DATA_DIR
Cboe index closes from cdn.cboe.com; prices and dividend-adjusted closes from Yahoo Finance's chart API."""
import json, os, sys, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
CBOE = "VIX VIX9D VIX1D VIX3M VIX6M VXN RVX GVZ OVX VXTLT VXSLV VXGDX VXEEM VXEWZ VXAPL VXAZN VXGOG VXGS VXIBM SPX PUT BXM BXMD PUTY WPUT CNDR BFLY CLL PPUT VXTH CMBO PUTR PUTD".split()
YAHOO = ("^GSPC ^SP500TR ^IRX ^NDX ^RUT GLD USO TLT SLV GDX EEM EWZ AAPL AMZN GOOGL GS IBM "
         "SPY QQQ WTPI XYLD QYLD JEPI JEPQ GATEX SVOL RYLD SPYI XDTE TAIL CAOS JHEQX BIL").split()
def get(job):
    kind, s, out = job
    if kind == "c":
        url, dst = f"https://cdn.cboe.com/api/global/us_indices/daily_prices/{s}_History.csv", f"{out}/{s}.csv"
    else:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(s)}?period1=0&period2=1798600000&interval=1d"
        dst = f"{out}/y_{s.strip('^')}.json"
    try:
        b = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read()
        if kind == "y": json.loads(b)["chart"]["result"][0]["timestamp"]
        open(dst, "wb").write(b); return f"ok {s} {len(b)}"
    except Exception as e:
        return f"FAIL {s} {type(e).__name__} {e}"
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(get, [("c", s, out) for s in CBOE] + [("y", s, out) for s in YAHOO]): print(r)
