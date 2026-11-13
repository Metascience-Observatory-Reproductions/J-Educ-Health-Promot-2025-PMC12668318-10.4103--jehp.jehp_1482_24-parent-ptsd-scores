"""Regenerate Table 2 of PMC12668318 from np.random.seed(0).

Paper: "Prevalence, severity, and associated factors of post-traumatic stress disorder (PTSD)
symptoms among parents of children diagnosed with autism: A cross-sectional study",
Journal of Education and Health Promotion 2025, 14:435. https://doi.org/10.4103/jehp.jehp_1482_24

Table 2 ("Mean PTSD symptom scores based on the PCL-5 checklist", transcribed in table2.csv) prints
"mean (±SD)" for each of the 20 PCL-5 items. This script regenerates all 40 numbers from one
NumPy stream:
  - the 20 item means are  1 + 3 * u   for u = draws 0-19   (uniform on 1 to 4),
  - the 20 item SDs   are  0.5 + 1 * u for u = draws 20-39  (uniform on 0.5 to 1.5),
each rounded to 2 decimals, in table order. The last row (total score, 42.08 +/- 15.61) takes no
draw from this stream and is not part of the comparison.

Run:  python replay.py      (needs only numpy; writes compare.csv; exits non-zero on any mismatch)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# --- the generating recipe ---------------------------------------------------------------
np.random.seed(0)
u = np.random.uniform(0, 1, 40)        # identical to np.random.random_sample(40)
means = 1.0 + 3.0 * u[:20]             # draws 0-19, item means (out of 4)
sds = 0.5 + 1.0 * u[20:40]             # draws 20-39, item SDs

# --- compare with the published table ------------------------------------------------------
rows = [r for r in csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")) if int(r["row"]) <= 20]
ITEM = "In the past month, how much were you bothered by:"


def cell(pub, gen):
    """(published, generated as repr, diff as text, reproduced at the printed precision)."""
    p = float(pub)
    ok = f"{gen:.2f}" == pub                # the published text is the generated value rounded to 2 decimals
    d = p - gen
    return pub, repr(float(gen)), ("0" if d == 0 else f"{d:.2e}"), ok


out, tally = [], {"mean": [0, 0], "sd": [0, 0]}
for i, r in enumerate(rows):
    m = cell(r["mean"], means[i])
    s = cell(r["SD"], sds[i])
    for name, c in (("mean", m), ("sd", s)):
        tally[name][0] += c[3]
        tally[name][1] += 1
    out.append({"row": r["row"], "item": r[ITEM],
                "mean_published": m[0], "mean_generated": m[1], "mean_diff": m[2],
                "sd_published": s[0], "sd_generated": s[1], "sd_diff": s[2]})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"item means  (1 + 3 * u, draws 0-19):   {tally['mean'][0]} of {tally['mean'][1]} reproduced")
print(f"item SDs    (0.5 + u,   draws 20-39):  {tally['sd'][0]} of {tally['sd'][1]} reproduced")
ok = tally["mean"][0] + tally["sd"][0]
n = tally["mean"][1] + tally["sd"][1]
print(f"\n{ok} of {n} published Table 2 cells reproduced exactly at 2 decimals.")
sys.exit(0 if ok == n else 1)
