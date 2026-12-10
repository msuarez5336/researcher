#!/usr/bin/env python3
"""Look up Yelp ratings for dentists on your shortlist.

Needs a Yelp API key in the YELP_API_KEY environment variable
(create one at https://www.yelp.com/developers/v3/manage_app).

Yelp's terms allow caching API content for at most 24 hours and keeping business IDs
indefinitely, so this script stores the business ID permanently and the rating, review
count and URL with a timestamp; score.py ignores ratings older than 24 hours.

Yelp lists practices, not individual dentists: the rating belongs to the practice at the
dentist's board address. A match needs the same street number and ZIP code.

Usage (from the repo root):
    python3 dentists/yelp.py --zip 75206 75214      # every dentist in these ZIPs
    python3 dentists/yelp.py --lic 12345 67890      # specific licence numbers
    python3 dentists/yelp.py --top 25               # top 25 of the current ranking
"""
import argparse
import csv
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.yelp.com/v3"
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
CACHE = os.path.join(DATA, "yelp_cache.json")
MAX_AGE = 24 * 3600


def get(path, params, key):
    url = f"{API}{path}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {key}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def street_number(addr):
    m = re.match(r"\s*(\d+)", addr or "")
    return m.group(1) if m else ""


def same_place(dentist, biz):
    loc = biz.get("location") or {}
    num = street_number(dentist["address1"])
    return bool(num) and num == street_number(loc.get("address1")) and \
        dentist["zip"][:5] == (loc.get("zip_code") or "")[:5]


def find_business(d, key):
    """Search Yelp dentists near the board address; accept only a street-number + ZIP match."""
    params = {"term": f"{d['first']} {d['last']} dentist", "location": f"{d['address1']}, {d['city']}, TX {d['zip']}",
              "categories": "dentists", "limit": 10}
    for biz in get("/businesses/search", params, key).get("businesses", []):
        if same_place(d, biz):
            return biz
    return None


def load_cache():
    if os.path.exists(CACHE):
        return json.load(open(CACHE))
    return {}


def save_cache(cache):
    os.makedirs(DATA, exist_ok=True)
    json.dump(cache, open(CACHE, "w"), indent=1)


def fresh(entry, now=None):
    now = now or time.time()
    return entry.get("fetched_at") and now - entry["fetched_at"] < MAX_AGE


def purge_stale(cache, now=None):
    """Drop rating content older than 24 hours; keep the business ID (allowed indefinitely)."""
    for e in cache.values():
        if not fresh(e, now):
            for k in ("rating", "review_count", "url", "name", "fetched_at"):
                e.pop(k, None)
    return cache


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--zip", nargs="+")
    g.add_argument("--lic", nargs="+")
    g.add_argument("--top", type=int, help="top N of dentists/data/ranking.csv (run score.py first)")
    args = ap.parse_args()
    key = os.environ.get("YELP_API_KEY")
    if not key:
        sys.exit("Set YELP_API_KEY first (see the docstring).")

    dentists = {r["lic_nbr"]: r for r in csv.DictReader(open(os.path.join(DATA, "dentists.csv")))}
    if args.zip:
        picks = [d for d in dentists.values() if d["zip"] in args.zip]
    elif args.lic:
        picks = [dentists[l] for l in args.lic if l in dentists]
    else:
        ranked = list(csv.DictReader(open(os.path.join(DATA, "ranking.csv"))))[: args.top]
        picks = [dentists[r["lic_nbr"]] for r in ranked if r["lic_nbr"] in dentists]

    cache = purge_stale(load_cache())
    found = 0
    for d in picks:
        entry = cache.setdefault(d["lic_nbr"], {})
        try:
            if entry.get("id"):
                biz = get(f"/businesses/{entry['id']}", {}, key)
            else:
                biz = find_business(d, key)
        except urllib.error.HTTPError as e:
            print(f"{d['lic_nbr']}: Yelp error {e.code}; stopping", file=sys.stderr)
            break
        if not biz:
            entry["no_match_at"] = time.time()
            continue
        found += 1
        entry.update(id=biz["id"], name=biz.get("name"), rating=biz.get("rating"),
                     review_count=biz.get("review_count"), url=biz.get("url"), fetched_at=time.time())
        time.sleep(0.25)  # stay under the per-second limit
    save_cache(cache)
    print(f"looked up {len(picks)}, matched {found} -> {CACHE}")


if __name__ == "__main__":
    sys.exit(main())
