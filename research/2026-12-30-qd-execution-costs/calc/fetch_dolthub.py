"""Near-the-money end-of-day SPY and AAPL option quotes from DoltHub (post-no-preference/options; it holds no QQQ, IWM, SPX, XSP or XND).
One request per window of eight weekdays: every quarter since 2022, plus stress windows. Usage: python3 fetch_dolthub.py OUT_DIR (resumable; two requests at a time)"""
import sys, os, json, urllib.request, urllib.parse, datetime as dt, time
from concurrent.futures import ThreadPoolExecutor
O = sys.argv[1]
W = ["2026-12-16", "2025-04-02", "2024-08-01"] + [f"{y}-{m:02d}-15" for y in range(2026, 2021, -1) for m in (11, 8, 5, 2)]
def get(s):
    f = f"{O}/dolt_{s}.json"
    if os.path.exists(f): return
    d = dt.date.fromisoformat(s); days = [str(x) for x in (d + dt.timedelta(i) for i in range(12)) if x.weekday() < 5][:8]
    q = f"select date,act_symbol,expiration,strike,call_put,bid,ask,vol,delta,vega from option_chain where date in ({','.join(map(repr, days))}) and act_symbol in ('SPY','AAPL') and abs(delta) between 0.35 and 0.65"
    u = "https://www.dolthub.com/api/v1alpha1/post-no-preference/options/master?" + urllib.parse.urlencode({"q": q}); t = time.time()
    for k in range(3):
        try:
            j = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "python-urllib"}), timeout=110))
            if j["query_execution_status"] in ("Success", "RowLimit"): json.dump(j["rows"], open(f, "w")); print(s, j["query_execution_status"], len(j["rows"]), len({r["date"] for r in j["rows"]}), round(time.time() - t), flush=True); return
            print(s, j["query_execution_status"], j["query_execution_message"][:80], flush=True)
        except Exception as e: print(s, "retry", str(e)[:80], flush=True)
        time.sleep(5)
with ThreadPoolExecutor(2) as p: list(p.map(get, W))
