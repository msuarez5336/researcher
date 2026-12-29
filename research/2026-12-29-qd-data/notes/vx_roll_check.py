#!/usr/bin/env python3
"""Compare an unadjusted front-month VIX futures splice with the return of a held-and-rolled position.
Usage: vx_roll_check.py ARCHIVE_DIR(2004-2013 files) CURRENT_DIR(2013+ files) [ROLL_DAYS_EARLY]. Input: Cboe's free per-contract CSVs.
Front month = nearest contract whose expiry is still ahead. The held position keeps the old contract to its last
price on expiry day, then moves to the next contract at that day's settlement.
Price = Settle, or Close where Settle is 0. Starts 2007-03-26, when quotes changed from 10x to 1x scale. No costs."""
import csv, glob, re, sys, datetime as dt
from math import prod
C = {}; zero = rows = 0
def pdate(s):
    for f in ("%Y-%m-%d", "%m/%d/%Y"):
        try: return dt.datetime.strptime(s.strip(), f).date()
        except ValueError: pass
def add(path):
    global zero, rows
    ser = {}; name = None
    for r in csv.reader(open(path, encoding="utf-8", errors="replace")):
        if len(r) < 11: continue
        d = pdate(r[0])
        if not d: continue
        name = r[1]
        se, cl, vol = float(r[6] or 0), float(r[5] or 0), float(r[8] or 0)
        if vol > 0: rows += 1; zero += se == 0
        p = se or cl
        if p > 0: ser[d] = p
    if ser:
        m = re.search(r"(\d{4}-\d\d-\d\d)\.csv$", path)   # expiry is in the file name from 2013 on
        k = dt.date.fromisoformat(m[1]) if m else max(ser)
        for o in list(C):                      # same contract in both directories: merge
            if abs((o - k).days) <= 4: ser = {**C.pop(o), **ser}
        C[k] = ser
for p in sorted(glob.glob(sys.argv[1] + "/*.csv")) + sorted(glob.glob(sys.argv[2] + "/*.csv")): add(p)
start, end = dt.date(2007, 3, 26), dt.date(2026, 12, 28)
days = sorted({d for s in C.values() for d in s if start <= d <= end}); exps = sorted(C)
early = int(sys.argv[3]) if len(sys.argv) > 3 else 0   # roll this many calendar days before expiry
def front(d): return next(e for e in exps if e - dt.timedelta(early) > d)
naive, held, gaps, skipped = [], [], [], 0
for a, b in zip(days, days[1:]):
    f, g = front(a), front(b)                  # hold f's successor from close of day a
    if f not in C or a not in C[f] or b not in C[f] or b not in C[g]: skipped += 1; continue
    naive.append(C[g][b] / C[f][a]); held.append(C[f][b] / C[f][a])
    if g != f: gaps.append(C[g][b] / C[f][b] - 1)
n = len(naive); yrs = (days[-1] - days[0]).days / 365.25
an = lambda x: prod(x) ** (1 / yrs) - 1
print(f"contracts {len(C)}, days {n}, skipped {skipped}, {days[0]} to {days[-1]}")
print(f"traded rows with Settle=0: {zero} of {rows}")
print(f"unadjusted splice: total {prod(naive)-1:+.1%}, annualised {an(naive):+.1%}")
print(f"held and rolled:   total {prod(held)-1:+.4%}, annualised {an(held):+.1%}")
print(f"rolls {len(gaps)}, new contract higher in {sum(x>0 for x in gaps)}, mean gap {sum(gaps)/len(gaps):+.2%}")
