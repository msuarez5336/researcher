#!/usr/bin/env python3
"""Write dentists/artifact/dentists.json (compact rows) from dentists/data/dentists.csv.

Row: [lic, first, last, address, city, zip, county, year_licensed, disc, remedial, type_known]
Usage: python3 dentists/ingest_tsbde.py && python3 dentists/build_artifact_data.py
"""
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for r in csv.DictReader(open(os.path.join(HERE, "data", "dentists.csv"), encoding="utf-8")):
    addr = r["address1"] + (" " + r["address2"] if r["address2"] else "")
    rows.append([r["lic_nbr"], r["first"], r["last"], addr, r["city"], r["zip"], r["county"],
                 r["lic_orig"][-4:], int(r["disc_action"] == "Yes"), int(r["remedial_plans"] == "Yes"),
                 int(r["type_known"] == "yes")])
out = os.path.join(HERE, "artifact", "dentists.json")
with open(out, "w", encoding="utf-8") as f:
    f.write("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in rows) + "\n]\n")
print(f"{len(rows)} rows -> {out} ({os.path.getsize(out) // 1024} KB)")
