"""One-minute futures bars (last 7 days) and daily bars from Yahoo's public chart API. Usage: python3 fetch_futures.py OUT_DIR"""
import sys, json, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
O = sys.argv[1]
T = "ES MES NQ MNQ ZN CL MCL NG MNG GC MGC SI SIL HG MHG PL HO RB ZC MZC ZW MZW ZS MZS ZL MZL ZM MZM KE LE HE GF SB KC CC CT".split()
def get(a):
    t, iv, rg = a
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}%3DF?interval={iv}&range={rg}"
    try: j = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30)); r = j["chart"]["result"][0]; json.dump(r, open(f"{O}/fut_{t}_{iv}.json", "w")); return t, iv, len(r.get("timestamp", []))
    except Exception as e: return t, iv, str(e)[:50]
with ThreadPoolExecutor(6) as p:
    for r in p.map(get, [(t, "1m", "7d") for t in T] + [(t, "1d", "1y") for t in T]): print(*r, end="; ")
