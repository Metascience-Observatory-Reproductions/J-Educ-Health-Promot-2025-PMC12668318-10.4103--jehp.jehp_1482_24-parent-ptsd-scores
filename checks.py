"""Consistency checks on the published tables of PMC12668318 (no generator needed).

1. Table 2: the 20 item means (each out of 4) against the printed total score (out of 80).
2. Table 2: ranges of the printed item means and SDs.
3. Table 3: sub-scale arithmetic and the overall social support score.
4. Table 4: the group means should average (weighted by group size) to the overall mean 42.08.
5. Table 4: t and F statistics recomputed from the printed means, SDs and Table 1 group sizes.
6. Table 1: group sizes and percentages.

Run:  python checks.py      (needs numpy and scipy)
"""

import csv
import re
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent


def read(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


t1, t2, t3, t4 = read("table1.csv"), read("table2.csv"), read("table3.csv"), read("table4.csv")
N = 142                                   # Table 1 title: n=142

# ---------------------------------------------------------------------------------------
print("1. Table 2: item means vs the printed total score")
m = np.array([float(r["mean"]) for r in t2[:20]])
s = np.array([float(r["SD"]) for r in t2[:20]])
total_m, total_sd = float(t2[20]["mean"]), float(t2[20]["SD"])
print(f"   sum of the 20 item means          = {m.sum():.2f}")
print(f"   printed total score (out of 80)   = {total_m:.2f}  (SD {total_sd:.2f})")
print(f"   the total score is the sum of the 20 item scores, so its mean should equal the sum of")
print(f"   the item means; the difference is {m.sum() - total_m:.2f} points")
print(f"   mean of the item means = {m.mean():.3f}; printed total / 20 = {total_m / 20:.3f}")
print(f"   sum of the 20 item SDs = {s.sum():.2f} (upper bound for the SD of the total; printed {total_sd:.2f})")

# ---------------------------------------------------------------------------------------
print("\n2. Table 2: ranges")
print(f"   item means: min {m.min():.2f}, max {m.max():.2f} (the replay's range is 1 to 4)")
print(f"   item SDs:   min {s.min():.2f}, max {s.max():.2f} (the replay's range is 0.5 to 1.5)")

# ---------------------------------------------------------------------------------------
print("\n3. Table 3: MSPSS arithmetic")
by = {r["item"].strip(): r for r in t3}
groups = {"significant other": ("1. There is a special person who is around when I am in need.",), }
rows = [r for r in t3 if r["mean"]]
vals = [float(r["mean"]) for r in rows]
sub = []
i = 0
for name in ("significant other", "family", "friends"):
    items = vals[i:i + 4]
    tot, avg = vals[i + 4], vals[i + 5]
    sub.append(tot)
    print(f"   {name:<18} items sum {sum(items):6.2f}, printed total {tot:6.2f}, "
          f"printed average {avg:.2f} (total/4 = {tot / 4:.3f})")
    i += 6
overall = vals[18]
print(f"   sum of the three sub-scale totals = {sum(sub):.2f}; printed 'Overall social support' = {overall:.2f}")
print(f"   difference = {sum(sub) - overall:.2f}; mean of the 12 items = {sum(sub) / 12:.3f}, "
      f"printed overall / 12 = {overall / 12:.3f}")

# ---------------------------------------------------------------------------------------
print("\n4. Table 4: do the group means average to the overall mean (42.08)?")
sizes = {}
cur = None
for r in t1:
    if r["variable"]:
        cur = r["variable"]
    n = int(r["n (%)"].split()[0]) if r["variable"] else None
    if n is not None:
        sizes.setdefault(cur, {})[r["level"]] = n
# merge Table 1 levels onto Table 4 groups (Table 4 merges some levels)
SIZE = {
    "Gender of parent": [63, 79],
    "Marital status": [127, 9 + 6],
    "Parental level of education": [71 + 20, 25, 26],
    "Employment status of the parent": [50, 38, 54],
    "Financial status of the parent": [18, 82, 42],
    "Cost of treatment": [91, 51],
    "Other child with ASD": [129, 13],
    "Gender of child": [113, 29],
    "Severity of the diagnosis": [51, 45, 30],
    "Primary caregiver": [9, 55, 75, 3],
    "Information resources": [88, 5, 8, 41],
}
var_rows = {}
for r in t4:
    var_rows.setdefault(r["variable"], []).append(r)
overall_mean = total_m
print(f"   {'variable':<34}{'n':>5}  {'weighted mean':>13}  {'lowest..highest group mean':>27}")
off = outside = 0
for v, rs in var_rows.items():
    gm = [float(r["mean"]) for r in rs]
    lo, hi = min(gm), max(gm)
    flag = "" if lo <= overall_mean <= hi else "  <- 42.08 outside this range"
    outside += bool(flag)
    if v in SIZE:
        n = SIZE[v]
        w = sum(a * b for a, b in zip(n, gm)) / sum(n)
        off += abs(w - overall_mean) > 0.01
        print(f"   {v:<34}{sum(n):>5}  {w:>13.2f}  {lo:>13.2f}..{hi:<6.2f}{flag}")
    else:
        print(f"   {v:<34}{'n/a':>5}  {'n/a':>13}  {lo:>13.2f}..{hi:<6.2f}{flag}")
print(f"   variables with group sizes in Table 1: {len(SIZE)}; weighted mean differs from 42.08: {off}")
print(f"   variables (of {len(var_rows)}) whose group means all lie on one side of 42.08: {outside}")
print("   (valid only if Table 4 covers the same respondents as the overall mean; severity covers 126 of 142,")
print("   it excludes the 16 parents who answered 'I don't know'.)")

# ---------------------------------------------------------------------------------------
print("\n5. Table 4: test statistics recomputed from the printed means, SDs and Table 1 group sizes")
print(f"   {'variable':<34}{'printed':>9}{'p printed':>10}{'recomputed':>12}{'p recomp.':>10}")
for v, rs in var_rows.items():
    if v not in SIZE:
        continue
    stat = rs[0]["t value or f value**"]
    pp = float(rs[0]["P***"])
    n = np.array(SIZE[v], float)
    mu = np.array([float(r["mean"]) for r in rs])
    sd = np.array([float(r["SD"]) for r in rs])
    k = len(n)
    grand = (n * mu).sum() / n.sum()
    ssb = (n * (mu - grand) ** 2).sum()
    ssw = ((n - 1) * sd ** 2).sum()
    F = (ssb / (k - 1)) / (ssw / (n.sum() - k))
    p = stats.f.sf(F, k - 1, n.sum() - k)
    if stat.startswith("t="):
        t = abs(float(stat[2:]))
        print(f"   {v:<34}{stat:>9}{pp:>10.3f}{'t=%.2f' % F ** 0.5:>12}{p:>10.3f}")
    else:
        print(f"   {v:<34}{stat:>9}{pp:>10.3f}{'f=%.2f' % F:>12}{p:>10.3f}")

# ---------------------------------------------------------------------------------------
print("\n6. Table 1: group sizes and percentages")
cur, tot, bad = None, 0, 0
for r in t1:
    if r["variable"] != cur and r["variable"]:
        if cur is not None:
            print(f"   {cur:<34} n sums to {tot}")
        cur, tot = r["variable"], 0
    mm = re.match(r"(\d+) \(([\d.]+)%\)", r["n (%)"])
    if mm and r["variable"]:
        n, pc = int(mm.group(1)), float(mm.group(2))
        tot += n
        bad += abs(100 * n / N - pc) > 0.051
print(f"   {cur:<34} n sums to {tot}")
print(f"   percentages that differ from 100 * n / 142 by more than rounding: {bad}")
