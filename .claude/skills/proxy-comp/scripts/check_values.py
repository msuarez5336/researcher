#!/usr/bin/env python3
"""Check every extracted value against the cached filing, then run the quality checks.

Usage (repo root):  python3 .claude/skills/proxy-comp/scripts/check_values.py RUN [--ticker T]
Reads RUN/values/<T>.jsonl (+ <T>_pages.json) and every RUN/llm/<T>_*.json (not templates).
Writes RUN/out/checks.json (per value: ok + flags) and prints failures only.

Checks
  citation   the row snippet / quote occurs on the cited page (whitespace-insensitive);
             else on another page (flag with the right page); else FAIL
  value      the value occurs inside its snippet (a dash value needs a dash in the snippet)
  sum        SCT: components sum to Total per executive-year (tolerance 2 units)
  year       SCT: each executive has a row for the proxy's fiscal year (else flag)
  title      interim / former / co- / acting / retired titles are flagged for review
  ratio      pay ratio: CEO total equals an SCT Total for FY; ratio = CEO / median within 1
"""
import json, re, sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proxy_comp import page_label  # noqa: E402

DASHES = "—–―‒−-"
VALUE_TYPES = ("Reported", "Target", "Actual", "Calculated")


def nows(s):
    return re.sub(r"\s+", "", (s or "").replace("\xa0", " ").replace("​", ""))


def num(v):
    s = (v or "").replace(",", "").replace("$", "").strip()
    neg = s.startswith("(") and s.endswith(")")
    try:
        x = float(s.strip("()"))
        return -x if neg else x
    except ValueError:
        return 0.0 if s and all(c in DASHES for c in s) else None


def check_citation(v, pages, printed):
    flags, ok = [], True
    snip = nows(v.get("snippet"))
    idx = v.get("page_index")
    if v.get("value_type") not in VALUE_TYPES:
        return False, [f"FAIL: value_type must be one of {', '.join(VALUE_TYPES)}"]
    if not snip:
        if v.get("value", "") == "" and v.get("notes"):
            return True, []           # Not disclosed, with the reason in notes
        return False, ["FAIL: no snippet"]
    if idx and 0 < idx <= len(pages) and snip in nows(pages[idx - 1]):
        pass
    else:
        hits = [i + 1 for i, p in enumerate(pages) if snip in nows(p)]
        if hits:
            flags.append(f"snippet found on page {page_label(hits[0], printed)}, not the cited page")
            v["page_index"], v["page"] = hits[0], page_label(hits[0], printed)
        elif idx and 0 < idx < len(pages) and snip in nows(pages[idx - 1] + pages[idx]):
            flags.append("snippet spans a page break")
        else:
            ok = False; flags.append("FAIL: snippet not found in filing text")
    val = v.get("value", "")
    if v.get("value_type") == "Calculated":
        if "=" not in v.get("notes", ""):
            ok = False; flags.append("FAIL: Calculated value needs 'formula = result' and inputs in notes")
        else:
            flags.append("Calculated: " + v["notes"])
        return ok, flags
    if val == "—":
        if not any(c in v.get("snippet", "") for c in DASHES):
            ok = False; flags.append("FAIL: dash value but no dash in snippet")
    elif val and nows(val) not in snip:
        ok = False; flags.append("FAIL: value not in snippet")
    return ok, flags


def main(run, only=None):
    run = Path(run)
    results = []
    for vf in sorted((run / "values").glob("*.jsonl")):
        t = vf.stem
        if only and t != only:
            continue
        pg = json.loads((run / "values" / f"{t}_pages.json").read_text())
        pages, printed = pg["pages"], pg["printed"]
        vals = [json.loads(l) for l in open(vf)]
        res = {}
        for i, v in enumerate(vals):
            ok, flags = check_citation(v, pages, printed)
            res[f"v{i}"] = dict(ticker=t, vid=f"v{i}", ok=ok, flags=flags)
        with open(vf, "w") as fh:   # persist page corrections
            fh.writelines(json.dumps(v) + "\n" for v in vals)

        # SCT sums and years
        rows = defaultdict(dict)
        for i, v in enumerate(vals):
            if v["table"] == "sct":
                rows[(v["executive"], v["year"])][v["key"]] = (i, v["value"])
        fy = vals[0]["fy"] if vals else None
        execs = defaultdict(set)
        for (ex, yr), cols in rows.items():
            execs[ex].add(yr)
            if "total" not in cols:
                continue
            parts = [num(val) for k, (_, val) in cols.items() if k != "total"]
            tot = num(cols["total"][1])
            if tot is None or any(p is None for p in parts):
                continue
            if abs(sum(parts) - tot) > 2:
                f = f"Calculated: components sum {sum(parts):,.0f} vs reported Total {tot:,.0f}"
                for _, (i, _) in cols.items():
                    res[f"v{i}"]["flags"].append(f)
        for i, v in enumerate(vals):
            if v["table"] != "sct":
                continue
            if fy not in execs[v["executive"]]:
                res[f"v{i}"]["flags"].append(f"no FY{fy} row: not an NEO in FY{fy} or departed; check")
            if re.search(r"(?i)\b(interim|former|acting|retired|co-)", v.get("title", "")):
                res[f"v{i}"]["flags"].append("title indicates interim/former/co-role: review")
        results += res.values()

        # pay ratio (LLM-extracted, quote-checked)
        lf = run / "llm" / f"{t}_pay_ratio.json"
        if lf.exists():
            rv = json.loads(lf.read_text())
            byel = {}
            for i, v in enumerate(rv):
                if not v.get("page") and v.get("page_index"):
                    v["page"] = page_label(v["page_index"], printed)
                ok, flags = check_citation(v, pages, printed)
                byel[v["key"]] = (i, v, flags)
                results.append(dict(ticker=t, vid=f"{t}_pay_ratio:{i}", ok=ok, flags=flags))
            lf.write_text(json.dumps(rv, indent=1))
            ceo, med, rat = (byel.get(k) for k in ("ceo_total", "median_total", "ratio"))
            sct_totals = {num(c["total"][1]) for (ex, yr), c in rows.items() if yr == fy and "total" in c}
            if ceo and num(ceo[1]["value"]) not in sct_totals:
                ceo[2].append("CEO total does not match any FY SCT Total (check annualisation or methodology)")
            if ceo and med and rat:
                nums = [float(x.replace(",", "")) for x in re.findall(r"\d[\d,]*(?:\.\d+)?", rat[1]["value"])]
                r = max(nums) if nums else None
                c, m = num(ceo[1]["value"]), num(med[1]["value"])
                if r and c and m and abs(c / m - r) > 1:
                    rat[2].append(f"Calculated: {c:,.0f} / {m:,.0f} = {c / m:,.1f}, disclosed {r:,.0f}:1")
        elif any(v["table"] == "sct" for v in vals):
            results.append(dict(ticker=t, vid="r-", ok=False, flags=["pay ratio not yet extracted (LLM step)"]))

        # other LLM-extracted modules (CD&A etc.), quote-checked; final bonus cross-checked to the SCT
        sct_fy = defaultdict(set)
        for (ex, yr), c in rows.items():
            if yr == fy:
                for k in ("bonus", "non_equity_incentive"):
                    if k in c and num(c[k][1]):
                        sct_fy[ex].add(num(c[k][1]))
        for lf in sorted((run / "llm").glob(f"{t}_*.json")) if (run / "llm").exists() else []:
            if lf.name.endswith((".template.json", ".base.json")) or lf.stem == f"{t}_pay_ratio":
                continue
            rv = json.loads(lf.read_text())
            for i, v in enumerate(rv):
                if v.get("page_index") and not v.get("page"):
                    v["page"] = page_label(v["page_index"], printed)
                ok, flags = check_citation(v, pages, printed)
                if (v.get("key") == "ai_final_payout" and v.get("executive") in sct_fy
                        and num(v.get("value")) not in sct_fy[v["executive"]]):
                    flags.append("final annual incentive differs from the FY SCT Bonus/Non-equity amounts: review")
                results.append(dict(ticker=t, vid=f"{lf.stem}:{i}", ok=ok, flags=flags))
            lf.write_text(json.dumps(rv, indent=1, ensure_ascii=False))

    if not only:   # a per-ticker run (parallel agents) doesn't write the shared checks file
        (run / "out").mkdir(exist_ok=True)
        (run / "out" / "checks.json").write_text(json.dumps(results, indent=1))
    by_t = defaultdict(lambda: [0, 0, 0])
    for r in results:
        by_t[r["ticker"]][0] += 1
        by_t[r["ticker"]][1] += not r["ok"]
        by_t[r["ticker"]][2] += bool(r["flags"])
    for t, (n, bad, fl) in sorted(by_t.items()):
        print(f"{t}: {n} values, {bad} failed, {fl} flagged")
    for r in results:
        if not r["ok"]:
            print("  FAIL", r["ticker"], r["vid"], r["flags"])
    return 1 if any(not r["ok"] for r in results) else 0


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("run"); ap.add_argument("--ticker", help="check one ticker only; don't write out/checks.json")
    a = ap.parse_args()
    sys.exit(main(a.run, a.ticker))
