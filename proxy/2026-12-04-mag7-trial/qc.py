"""QC the probe output: SCT row sums, years, and whether each value appears in the cached filing text."""
import csv, glob, html, json, re, sys
from pathlib import Path
RUN = Path(__file__).resolve().parent
COLS = ["salary","bonus","stock_awards","option_awards","non_equity_incentive","pension_change","other_compensation"]
def text_of(t):
    p = glob.glob(str(RUN/"filings"/f"{t}_*.html"))
    if not p: return ""
    s = re.sub(r"<[^>]+>", " ", Path(p[0]).read_text(errors="ignore"))
    return re.sub(r"\s+", " ", html.unescape(s).replace("\xa0", " "))
def num(v):
    try: return int(float(v))
    except: return None
summary = []
for jf in sorted((RUN/"out").glob("*.json")):
    t = jf.stem; rec = json.loads(jf.read_text()); txt = text_of(t)
    rows = list(csv.DictReader(open(RUN/"out"/f"{t}_sct.csv"))) if (RUN/"out"/f"{t}_sct.csv").exists() else []
    bad_sum, missing, cells, names, years = [], [], 0, set(), set()
    for r in rows:
        names.add(r["name"]); years.add(r["year"])
        tot = num(r["total"]); parts = [num(r[c]) for c in COLS if num(r[c]) is not None]
        if tot is not None and abs(sum(parts) - tot) > 2: bad_sum.append(f'{r["name"]} {r["year"]}: sum {sum(parts):,} vs total {tot:,}')
        for c in COLS + ["total"]:
            v = num(r[c])
            if v and v > 0:
                cells += 1
                if f"{v:,}" not in txt: missing.append(f'{r["name"]} {r["year"]} {c}={v:,}')
    summary.append(dict(ticker=t, filed=rec.get("filing_date"), fye=rec.get("fiscal_year_end"), sct_rows=len(rows),
        execs=len(names), years=sorted(years), sum_mismatch=bad_sum, cells=cells, not_in_text=missing,
        pay_ratio=rec.get("ceo_pay_ratio"), peo=rec.get("peo_name"), peo_total=rec.get("peo_total_comp"),
        director_rows=rec.get("director_rows")))
for s in summary:
    print(f"== {s['ticker']} filed {s['filed']} FYE {s['fye']} | SCT {s['sct_rows']} rows, {s['execs']} execs, years {s['years']}")
    print(f"   sum mismatches: {len(s['sum_mismatch'])} {s['sum_mismatch'][:4]}")
    print(f"   values not found verbatim in filing: {len(s['not_in_text'])}/{s['cells']} {s['not_in_text'][:4]}")
    print(f"   PvP PEO: {s['peo']} total {s['peo_total']} | pay ratio: {s['pay_ratio']} | director rows {s['director_rows']}")
json.dump(summary, open(RUN/"qc.json","w"), indent=1, default=str)
