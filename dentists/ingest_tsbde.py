#!/usr/bin/env python3
"""Download the Texas dental board licensee file and keep DFW general dentists.

Source: https://ls.tsbde.texas.gov/lib/csv/Dentist.csv (linked from
https://tsbde.texas.gov/resources/licensee-lists/, refreshed every 24 hours).

Usage (from the repo root):
    python3 dentists/ingest_tsbde.py                # download, filter, write dentists/data/dentists.csv
    python3 dentists/ingest_tsbde.py --file X.csv   # use a file you already downloaded
"""
import argparse
import csv
import io
import os
import sys
import urllib.request

URL = "https://ls.tsbde.texas.gov/lib/csv/Dentist.csv"
DFW_COUNTIES = {"DALLAS", "TARRANT", "COLLIN", "DENTON"}
OUT_FIELDS = ["lic_nbr", "first", "middle", "last", "address1", "address2", "city", "zip",
              "county", "phone", "lic_orig", "grad_yr", "school", "prac_desc", "prac_types",
              "type_known", "disc_action", "remedial_plans"]
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def clean(s):
    return (s or "").strip()


def gate(row, counties=DFW_COUNTIES):
    """Return (keep, reason). Keeps active licences in private (or unstated) general practice."""
    if clean(row.get("COUNTY")).upper() not in counties:
        return False, "outside area"
    if clean(row.get("LIC_STA_DESC")) != "Active":
        # Excludes Active/Probate, suspensions, cancelled, expired, retired, deceased.
        return False, "licence not plain Active: " + clean(row.get("LIC_STA_DESC"))
    if clean(row.get("PRAC_DESC")) not in ("Private", ""):
        return False, "not private practice: " + clean(row.get("PRAC_DESC"))
    types = [t for t in clean(row.get("PRAC_TYPES")).split(",") if t]
    if types and "GEN" not in types:
        return False, "specialist only: " + ",".join(types)
    return True, ""


def to_out(row):
    types = clean(row.get("PRAC_TYPES"))
    return {
        "lic_nbr": clean(row["LIC_NBR"]),
        "first": clean(row["FIRST_NME"]).title(),
        "middle": clean(row["MIDDLE_NME"]).title(),
        "last": clean(row["LAST_NME"]).title(),
        "address1": clean(row["ADDRESS1"]).title(),
        "address2": clean(row["ADDRESS2"]).title(),
        "city": clean(row["CITY"]).title(),
        "zip": clean(row["ZIP"])[:5],
        "county": clean(row["COUNTY"]).title(),
        "phone": clean(row["PHONE"]),
        "lic_orig": clean(row["LIC_ORIG_DTE"]),
        "grad_yr": clean(row["GRAD_YR"]),
        "school": clean(row["SCHOOL"]),
        "prac_desc": clean(row["PRAC_DESC"]),
        "prac_types": types,
        "type_known": "yes" if types else "no",
        "disc_action": clean(row["DISC_ACTION"]),
        "remedial_plans": clean(row["REMEDIAL_PLNS"]),
    }


def filter_rows(reader, counties=DFW_COUNTIES):
    kept, dropped = [], {}
    for row in reader:
        ok, why = gate(row, counties)
        if ok:
            kept.append(to_out(row))
        elif why != "outside area":
            key = why.split(":")[0]
            dropped[key] = dropped.get(key, 0) + 1
    return kept, dropped


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file", help="local copy of Dentist.csv instead of downloading")
    ap.add_argument("--out", default=os.path.join(DATA_DIR, "dentists.csv"))
    args = ap.parse_args()

    if args.file:
        raw = open(args.file, "rb").read()
    else:
        with urllib.request.urlopen(URL, timeout=120) as r:
            raw = r.read()
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(os.path.join(DATA_DIR, "Dentist.csv"), "wb") as f:
            f.write(raw)
    text = raw.decode("latin-1")  # the board file is not UTF-8 clean
    kept, dropped = filter_rows(csv.DictReader(io.StringIO(text)))

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=OUT_FIELDS)
        w.writeheader()
        w.writerows(kept)
    print(f"kept {len(kept)} DFW general dentists -> {args.out}")
    print(f"  practice type unstated (kept, flagged): {sum(r['type_known'] == 'no' for r in kept)}")
    print(f"  with disciplinary action on record: {sum(r['disc_action'] == 'Yes' for r in kept)}")
    for k, v in sorted(dropped.items(), key=lambda kv: -kv[1]):
        print(f"  dropped ({k}): {v}")


if __name__ == "__main__":
    sys.exit(main())
