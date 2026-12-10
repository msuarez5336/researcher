#!/usr/bin/env python3
"""Score DFW dentists and write a ranked HTML report.

Inputs (all in dentists/data/):
  dentists.csv     from ingest_tsbde.py (required)
  manual.csv       your notes, one row per licence number (optional; copy manual_template.csv)
  yelp_cache.json  from yelp.py (optional; ratings older than 24 hours are ignored)

Outputs: dentists/data/ranking.csv and dentists/data/report.html

Usage (from the repo root):
    python3 dentists/score.py
    python3 dentists/score.py --zip 75206 75214   # only these ZIPs in the report
"""
import argparse
import csv
import html
import json
import math
import os
import sys
import time
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
SIGNALS = ["review_language", "discipline", "rating", "volume", "prices", "ownership", "peer_list"]
LABELS = {"review_language": "Review language", "discipline": "Board record", "rating": "Adjusted rating",
          "volume": "Review volume", "prices": "Posts prices", "ownership": "Ownership", "peer_list": "Peer list"}
OWNERSHIP = {"independent": 1.0, "small_group": 0.75, "dso": 0.25}
TSBDE_LOOKUP = "https://ls.tsbde.texas.gov/index.php"
YELP_MAX_AGE = 24 * 3600


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def yes(s):
    return (s or "").strip().lower() in ("yes", "y", "true", "1")


def pooled_rating(manual, yelp):
    """Combine Zocdoc (manual) and Yelp ratings, weighted by review count."""
    parts = []
    zr, zn = num(manual.get("zocdoc_rating")), num(manual.get("zocdoc_reviews"))
    if zr is not None and zn:
        parts.append((zr, zn))
    if yelp and yelp.get("rating") is not None and yelp.get("review_count"):
        parts.append((float(yelp["rating"]), float(yelp["review_count"])))
    n = sum(c for _, c in parts)
    if not n:
        return None, 0
    return sum(r * c for r, c in parts) / n, n


def bayes(mean, n, prior_mean, prior_n):
    """Pull small-sample ratings toward the area average (Bayesian average)."""
    return (prior_n * prior_mean + n * mean) / (prior_n + n)


def signal_values(d, manual, yelp, w, prior_mean):
    """Each signal as a fraction 0..1, or None when there is no data (scored as neutral 0.5)."""
    v = dict.fromkeys(SIGNALS)
    if d["disc_action"] == "Yes":
        v["discipline"] = 0.0
    elif d["remedial_plans"] == "Yes":
        v["discipline"] = 0.5
    else:
        v["discipline"] = 1.0
    mean, n = pooled_rating(manual, yelp)
    if mean is not None:
        adj = bayes(mean, n, prior_mean, w["rating_prior_reviews"])
        v["rating"] = min(max((adj - w["rating_floor"]) / (5 - w["rating_floor"]), 0.0), 1.0)
        v["volume"] = min(math.log1p(n) / math.log1p(w["volume_full_at"]), 1.0)
    rl = num(manual.get("review_language"))
    if rl is not None:
        v["review_language"] = (min(max(rl, -1), 1) + 1) / 2
    if manual.get("posts_prices", "").strip():
        v["prices"] = 1.0 if yes(manual["posts_prices"]) else 0.0
    own = manual.get("ownership", "").strip().lower()
    if own in OWNERSHIP:
        v["ownership"] = OWNERSHIP[own]
    v["peer_list"] = 1.0 if yes(manual.get("peer_list")) else None
    return v


def score(values, w):
    pts = {k: w[k] * (0.5 if values[k] is None else values[k]) for k in SIGNALS}
    total_w = sum(w[k] for k in SIGNALS)
    coverage = sum(w[k] for k in SIGNALS if values[k] is not None) / total_w
    return round(sum(pts.values()) * 100 / total_w, 1), round(coverage * 100), pts


def area_mean(manuals, yelps, default=4.5):
    rs = [pooled_rating(manuals.get(l, {}), yelps.get(l)) for l in set(manuals) | set(yelps)]
    rs = [(m, n) for m, n in rs if m is not None]
    n = sum(c for _, c in rs)
    return sum(m * c for m, c in rs) / n if n else default


def load_csv(path, key="lic_nbr"):
    if not os.path.exists(path):
        return {}
    return {r[key].strip(): r for r in csv.DictReader(open(path, encoding="utf-8")) if r.get(key, "").strip()}


def load_yelp(path, now=None):
    now = now or time.time()
    if not os.path.exists(path):
        return {}
    out = {}
    for lic, e in json.load(open(path)).items():
        if e.get("fetched_at") and now - e["fetched_at"] < YELP_MAX_AGE:
            out[lic] = e
    return out


def links(d, manual, yelp):
    name = f"{d['first']} {d['last']}"
    addr = f"{d['address1']}, {d['city']}, TX {d['zip']}"
    q = urllib.parse.quote_plus
    out = []
    if manual.get("zocdoc_url", "").startswith("https://www.zocdoc.com/"):
        out.append(("Zocdoc", manual["zocdoc_url"]))
    else:
        out.append(("Find on Zocdoc", "https://www.google.com/search?q=" + q(f"site:zocdoc.com {name} dentist {d['city']} TX")))
    if yelp and yelp.get("url"):
        out.append(("Yelp", yelp["url"]))
    out.append(("Map", "https://www.google.com/maps/search/?api=1&query=" + q(addr)))
    out.append((f"Board lookup (lic {d['lic_nbr']})", TSBDE_LOOKUP))
    return out


def rank(dentists, manuals, yelps, w, zips=None):
    prior = area_mean(manuals, yelps)
    rows = []
    for lic, d in dentists.items():
        if zips and d["zip"] not in zips:
            continue
        m, y = manuals.get(lic, {}), yelps.get(lic)
        vals = signal_values(d, m, y, w, prior)
        s, cov, pts = score(vals, w)
        flags = []
        if d["disc_action"] == "Yes":
            flags.append("disciplinary action on record: read it at the board lookup")
        elif d["remedial_plans"] == "Yes":
            flags.append("remedial plan on record")
        if d["type_known"] == "no":
            flags.append("practice type not stated to the board")
        rows.append({"d": d, "m": m, "y": y, "score": s, "coverage": cov, "pts": pts, "vals": vals, "flags": flags})
    rows.sort(key=lambda r: (-r["score"], -r["coverage"], r["d"]["last"]))
    return rows, prior


def write_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["rank", "lic_nbr", "name", "city", "zip", "score", "coverage_pct"] + SIGNALS + ["flags"])
        for i, r in enumerate(rows, 1):
            d = r["d"]
            w.writerow([i, d["lic_nbr"], f"{d['first']} {d['last']}", d["city"], d["zip"], r["score"], r["coverage"]]
                       + [round(r["pts"][k], 1) for k in SIGNALS] + ["; ".join(r["flags"])])


def write_html(rows, w, prior, path):
    e = html.escape
    body = []
    for i, r in enumerate(rows, 1):
        d = r["d"]
        bars = "".join(
            f'<span class="sig{" nodata" if r["vals"][k] is None else ""}" title="{e(LABELS[k])}: '
            f'{r["pts"][k]:.1f} of {w[k]}{" (no data, neutral)" if r["vals"][k] is None else ""}">'
            f'{e(LABELS[k])} {r["pts"][k]:.0f}/{w[k]}</span>' for k in SIGNALS)
        ln = " · ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in links(d, r["m"], r["y"]))
        flags = "".join(f'<div class="flag">{e(f)}</div>' for f in r["flags"])
        search = e(f"{d['first']} {d['last']} {d['city']} {d['zip']}".lower())
        body.append(
            f'<tr data-s="{search}"><td>{i}</td><td><b>{e(d["first"])} {e(d["last"])}</b><br>'
            f'<small>{e(d["address1"])}, {e(d["city"])} {e(d["zip"])}<br>licensed {e(d["lic_orig"][-4:])}</small>{flags}</td>'
            f'<td class="score">{r["score"]}</td><td>{r["coverage"]}%</td><td>{bars}</td><td>{ln}</td></tr>')
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>DFW dentist ranking</title>
<style>
body{{font:14px/1.4 system-ui,sans-serif;margin:24px;color:#1d2433;background:#fafafa}}
h1{{font-size:20px;margin:0 0 4px}} p.meta{{color:#5b6475;margin:0 0 16px;max-width:900px}}
input{{padding:8px;width:320px;border:1px solid #c8cdd6;border-radius:6px;margin-bottom:12px}}
table{{border-collapse:collapse;width:100%;background:#fff}} th,td{{padding:8px;border-bottom:1px solid #e6e8ec;vertical-align:top;text-align:left}}
th{{background:#f0f2f5;position:sticky;top:0}} td.score{{font-weight:600;font-size:16px}}
.sig{{display:inline-block;margin:2px 4px 2px 0;padding:1px 6px;border-radius:4px;background:#e3edf9;font-size:12px}}
.sig.nodata{{background:#f0f0f0;color:#8a8f99}} .flag{{color:#a3361c;font-size:12px;margin-top:4px}}
small{{color:#5b6475}} a{{color:#1f5fbf}}
</style></head><body>
<h1>DFW general dentists, ranked</h1>
<p class="meta">{len(rows)} dentists with an active Texas licence in private general practice (Dallas, Tarrant, Collin, Denton).
Score out of 100. Grey signals have no data yet and count as neutral (half points); <b>coverage</b> shows how much of the score
rests on real data. Ratings are pulled toward the area average ({prior:.2f}) for small review counts. Ratings measure service,
not clinical quality: use the first-visit checklist and get a second opinion on big treatment plans.
Generated {time.strftime("%Y-%m-%d %H:%M")}.</p>
<input id="q" placeholder="Filter by name, city or ZIP" oninput="f()">
<table><thead><tr><th>#</th><th>Dentist</th><th>Score</th><th>Coverage</th><th>Breakdown</th><th>Links</th></tr></thead>
<tbody>{''.join(body)}</tbody></table>
<script>function f(){{const q=document.getElementById('q').value.toLowerCase();
document.querySelectorAll('tbody tr').forEach(r=>r.style.display=r.dataset.s.includes(q)?'':'none')}}</script>
</body></html>"""
    open(path, "w", encoding="utf-8").write(page)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--zip", nargs="+", help="limit the report to these ZIP codes")
    args = ap.parse_args()
    w = json.load(open(os.path.join(HERE, "weights.json")))
    dentists = load_csv(os.path.join(DATA, "dentists.csv"))
    if not dentists:
        sys.exit("No dentists/data/dentists.csv yet: run python3 dentists/ingest_tsbde.py first.")
    manuals = load_csv(os.path.join(DATA, "manual.csv"))
    yelps = load_yelp(os.path.join(DATA, "yelp_cache.json"))
    rows, prior = rank(dentists, manuals, yelps, w, set(args.zip) if args.zip else None)
    write_csv(rows, os.path.join(DATA, "ranking.csv"))
    write_html(rows, w, prior, os.path.join(DATA, "report.html"))
    print(f"ranked {len(rows)} dentists ({len(manuals)} with your notes, {len(yelps)} with fresh Yelp data)")
    print(f"-> {os.path.join(DATA, 'report.html')}")


if __name__ == "__main__":
    sys.exit(main())
