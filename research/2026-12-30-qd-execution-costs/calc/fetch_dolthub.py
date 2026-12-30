"""Near-the-money end-of-day option quotes from DoltHub (post-no-preference/options), one date a month after each monthly expiry, plus stress days.
Usage: python3 fetch_dolthub.py OUT_DIR   (resumable; two requests at a time to stay polite)"""
import sys, os, json, urllib.request, urllib.parse, datetime as dt, time
from concurrent.futures import ThreadPoolExecutor
O = sys.argv[1]; S = ["SPY", "QQQ", "IWM", "AAPL"]
def third_friday(y, m):
    d = dt.date(y, m, 1); return d + dt.timedelta((4 - d.weekday()) % 7 + 14)
D = [str(third_friday(y, m) + dt.timedelta(3)) for y in range(2026, 2021, -1) for m in range(12, 0, -1)]
D = ["2026-12-28", "2026-12-23", "2024-08-05", "2025-04-04", "2025-04-08", "2026-11-05"] + D
def get(d):
    f = f"{O}/dolt_{d}.json"
    if os.path.exists(f): return
    q = f"select date,act_symbol,expiration,strike,call_put,bid,ask,vol,delta,vega from option_chain where date='{d}' and act_symbol in ({','.join(repr(s) for s in S)}) and abs(delta) between 0.3 and 0.7"
    u = "https://www.dolthub.com/api/v1alpha1/post-no-preference/options/master?" + urllib.parse.urlencode({"q": q})
    for k in range(3):
        try:
            j = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "python-urllib"}), timeout=90))
            if j["query_execution_status"] == "Success": json.dump(j["rows"], open(f, "w")); print(d, len(j["rows"]), flush=True); return
        except Exception as e: print(d, "retry", str(e)[:80], flush=True)
        time.sleep(5)
with ThreadPoolExecutor(2) as p: list(p.map(get, D))
