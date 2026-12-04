"""Trial: run edgartools' ProxyStatement on the latest DEF 14A for each ticker.

Usage (from repo root):  . ~/.config/proxy-comp/env && python3 proxy/2026-12-04-mag7-trial/probe.py AAPL MSFT ...
Writes <run>/out/<TICKER>.json, <TICKER>_sct.csv, <TICKER>_director.csv and caches the HTML in <run>/filings/.
"""
import json, os, sys, traceback
from pathlib import Path
from edgar import Company, set_identity
from edgar.proxy import ProxyStatement

RUN = Path(__file__).resolve().parent
OUT, CACHE = RUN / "out", RUN / "filings"
OUT.mkdir(exist_ok=True); CACHE.mkdir(exist_ok=True)
set_identity(os.environ["EDGAR_IDENTITY"])

def jsonable(v):
    if v is None or isinstance(v, (str, int, float, bool)): return v
    if isinstance(v, (list, tuple)): return [jsonable(x) for x in v]
    if hasattr(v, "__dataclass_fields__"): return {k: jsonable(getattr(v, k)) for k in v.__dataclass_fields__}
    return str(v)

def safe(fn):
    try: return fn()
    except Exception as e: return f"ERROR: {type(e).__name__}: {e}"

for t in sys.argv[1:]:
    rec = {"ticker": t}
    try:
        co = Company(t)
        rec.update(cik=co.cik, company=co.name)
        filings = co.get_filings(form=["DEF 14A", "DEFA14A", "DEFR14A", "PRE 14A"])
        df = filings.to_pandas()[["form", "filing_date", "accession_number"]].head(8)
        rec["recent_proxy_filings"] = df.astype(str).to_dict("records")
        f = co.get_filings(form="DEF 14A").latest()
        rec.update(form=f.form, filing_date=str(f.filing_date), accession=f.accession_no,
                   url=safe(lambda: f.document.url), index_url=safe(lambda: f.homepage_url))
        ps = ProxyStatement.from_filing(f)
        html = ps._filing_html
        if html: (CACHE / f"{t}_{f.accession_no}.html").write_text(html)
        for k in ["has_xbrl", "fiscal_year_end", "peo_name", "peo_total_comp", "peo_actually_paid_comp",
                  "neo_avg_total_comp", "neo_avg_actually_paid_comp", "total_shareholder_return",
                  "peer_group_tsr", "net_income", "company_selected_measure",
                  "company_selected_measure_value", "performance_measures", "insider_trading_policy_adopted"]:
            rec[k] = jsonable(safe(lambda k=k: getattr(ps, k)))
        rec["ceo_pay_ratio"] = jsonable(safe(lambda: ps.ceo_pay_ratio))
        sct = safe(lambda: ps.summary_compensation_table)
        if hasattr(sct, "to_csv"):
            sct.to_csv(OUT / f"{t}_sct.csv", index=False); rec["sct_rows"] = len(sct)
        else: rec["sct_rows"] = sct
        dct = safe(lambda: ps.director_compensation_table)
        if hasattr(dct, "to_csv"):
            dct.to_csv(OUT / f"{t}_director.csv", index=False); rec["director_rows"] = len(dct)
        else: rec["director_rows"] = dct
    except Exception:
        rec["error"] = traceback.format_exc(limit=3)
    (OUT / f"{t}.json").write_text(json.dumps(rec, indent=1, default=str))
    print(t, rec.get("filing_date"), "xbrl=", rec.get("has_xbrl"), "sct_rows=", rec.get("sct_rows"),
          "dir_rows=", rec.get("director_rows"), "err" if "error" in rec else "")
