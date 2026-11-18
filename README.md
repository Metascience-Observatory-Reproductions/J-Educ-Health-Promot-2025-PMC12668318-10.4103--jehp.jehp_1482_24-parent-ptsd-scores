# Reproducing data in "Prevalence, severity, and associated factors of post-traumatic stress disorder (PTSD) symptoms among parents of children diagnosed with autism: A cross-sectional study" with a random number generator

**Summary**

- All **40 cells** of the paper's **Table 2** (the mean and the SD of each of the 20 PCL-5 items) are reproduced exactly at two decimals by NumPy's legacy generator with `np.random.seed(0)`.
- Recipe: the 20 item means are `1 + 3 * u` (draws 0-19) and the 20 item SDs are `0.5 + u` (draws 20-39), in table order.
- The paper presents these numbers as the result of a questionnaire survey of 142 parents. It does not mention a simulation, random numbers or placeholder values.
- The printed total score (42.08) does not equal the sum of the 20 item means (54.90), and the group means in Table 4 do not average to 42.08 (see Supporting observations).

## Paper

Maabreh R. S., Rababa M., Al-Za'areer M. S., Elshatarat R. A., Saleh Z. T., Eltayeb M. M., Oleimat B., Alhumaidi B. N., Aboelmagd A. N., Ebeid I. A. "Prevalence, severity, and associated factors of post-traumatic stress disorder (PTSD) symptoms among parents of children diagnosed with autism: A cross-sectional study." *Journal of Education and Health Promotion* 2025; 14: 435.
[doi:10.4103/jehp.jehp_1482_24](https://doi.org/10.4103/jehp.jehp_1482_24) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12668318).

## Table

**Table 2** is captioned "Mean PTSD symptom scores based on the PCL-5 checklist". It has one value column, "Mean (±SD)*", with a footnote: "*The mean value for each item is out of 4". It lists the 20 PCL-5 items, each as `mean (±SD)`, and a last row for the total score, "42.08 (±15.61)" (out of 80). `table2.csv` is the table transcribed from the article; `table1.csv`, `table3.csv` and `table4.csv` are the other three tables.

What the paper says the data are (Methods, "Study participants and sampling" and "Data collection tools and technique"):
- "A convenience sampling method was used to recruit parents with at least one child formally diagnosed with ASD."
- "This self-report instrument consists of 20 items, each rated on a 5-point Likert scale ranging from 0 (not at all) to 4 (extremely)."
- "Self-reported structured questionnaires, including a sociodemographic checklist and study-specific instruments, were administered." (Ethical consideration)
- "Data analysis was performed using SPSS version 26." (Data analysis)

The Results say "Parents reported varying mean levels of distress on PTSD symptoms (out of 4)". The article has no data availability statement, and no mention of simulation, random numbers, a seed or synthetic data.

## Finding

```python
import numpy as np
np.random.seed(0)
u = np.random.uniform(0, 1, 40)       # = np.random.random_sample(40)
item_means = np.round(1.0 + 3.0 * u[:20], 2)    # Table 2 means,  draws 0-19
item_sds   = np.round(0.5 + 1.0 * u[20:40], 2)  # Table 2 SDs,    draws 20-39
```

- **Item means: 20 of 20.** Each printed mean equals `1 + 3u` rounded to two decimals: a uniform draw between 1 and 4. The printed means run from 1.06 to 3.89.
- **Item SDs: 20 of 20.** Each printed SD equals `0.5 + u` rounded to two decimals: a uniform draw between 0.5 and 1.5. The printed SDs run from 0.52 to 1.48.
- **One stream.** The 40 numbers are consecutive draws 0-39 of one seeded run, means first, then SDs, in the order the table prints the items.
- **Not covered.** The total-score row (42.08 ± 15.61) takes no draw from this stream (see Not explained).
- The paper does not say that any value was simulated.

Run `python replay.py` (NumPy only). It writes `compare.csv` and exits non-zero on any mismatch. Its last line is:

    40 of 40 published Table 2 cells reproduced exactly at 2 decimals.

### Published vs generated values

Generated values are rounded to two decimals as printed; `compare.csv` has the exact generator output and the differences (every difference is within 0.005).

<table>
<thead>
<tr><th rowspan="2">Row</th><th rowspan="2">Item (abridged)</th><th colspan="2">Mean (out of 4)</th><th colspan="2">SD</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
</thead>
<tbody>
<tr><td>1</td><td>Repeated, disturbing, and unwanted memories o...</td><td>2.65</td><td>2.65</td><td>1.48</td><td>1.48</td></tr>
<tr><td>2</td><td>Repeated, disturbing dreams of the stressful...</td><td>3.15</td><td>3.15</td><td>1.30</td><td>1.30</td></tr>
<tr><td>3</td><td>Suddenly feeling or acting as if the stressfu...</td><td>2.81</td><td>2.81</td><td>0.96</td><td>0.96</td></tr>
<tr><td>4</td><td>Feeling very upset when something reminded yo...</td><td>2.63</td><td>2.63</td><td>1.28</td><td>1.28</td></tr>
<tr><td>5</td><td>Having strong physical reactions when somethi...</td><td>2.27</td><td>2.27</td><td>0.62</td><td>0.62</td></tr>
<tr><td>6</td><td>Avoiding memories, thoughts, or feelings rela...</td><td>2.94</td><td>2.94</td><td>1.14</td><td>1.14</td></tr>
<tr><td>7</td><td>Avoiding external reminders of the stressful...</td><td>2.31</td><td>2.31</td><td>0.64</td><td>0.64</td></tr>
<tr><td>8</td><td>Trouble remembering important parts of the st...</td><td>3.68</td><td>3.68</td><td>1.44</td><td>1.44</td></tr>
<tr><td>9</td><td>Having strong negative beliefs about yourself...</td><td>3.89</td><td>3.89</td><td>1.02</td><td>1.02</td></tr>
<tr><td>10</td><td>Blaming yourself or someone else for the stre...</td><td>2.15</td><td>2.15</td><td>0.91</td><td>0.91</td></tr>
<tr><td>11</td><td>Having strong negative feelings such as fear...</td><td>3.38</td><td>3.38</td><td>0.76</td><td>0.76</td></tr>
<tr><td>12</td><td>Loss of interest in activities that you used...</td><td>2.59</td><td>2.59</td><td>1.27</td><td>1.27</td></tr>
<tr><td>13</td><td>Feeling distant or cut off from other people.</td><td>2.70</td><td>2.70</td><td>0.96</td><td>0.96</td></tr>
<tr><td>14</td><td>Trouble experiencing positive feelings (e.g....</td><td>3.78</td><td>3.78</td><td>1.07</td><td>1.07</td></tr>
<tr><td>15</td><td>Irritable behavior, angry outbursts, or actin...</td><td>1.21</td><td>1.21</td><td>0.52</td><td>0.52</td></tr>
<tr><td>16</td><td>Taking too many risks or doing things that co...</td><td>1.26</td><td>1.26</td><td>1.12</td><td>1.12</td></tr>
<tr><td>17</td><td>Being “super alert” or watchful or on guard.</td><td>1.06</td><td>1.06</td><td>1.11</td><td>1.11</td></tr>
<tr><td>18</td><td>Feeling jumpy or easily startled.</td><td>3.50</td><td>3.50</td><td>1.12</td><td>1.12</td></tr>
<tr><td>19</td><td>Having difficulty concentrating.</td><td>3.33</td><td>3.33</td><td>1.44</td><td>1.44</td></tr>
<tr><td>20</td><td>Trouble falling or staying asleep.</td><td>3.61</td><td>3.61</td><td>1.18</td><td>1.18</td></tr>
</tbody>
</table>

## Supporting observations (`python checks.py`)

1. **The total score is not the sum of the item scores.** The 20 item means in Table 2 sum to 54.90. The total score is the sum of the same 20 items (0-4 each), so its mean should be 54.90; the paper prints 42.08 (the Abstract and Discussion repeat 42.08). The gap is 12.82 points. Dividing the total by 20 gives 2.10 per item, against the printed item means' average of 2.745.
2. **Table 4 group means do not average to the overall mean.** Every grouping in Table 4 splits the 142 parents (or, for severity, 126 of them), so its group means, weighted by the group sizes in Table 1, should average to 42.08.
   - For the 11 variables whose group sizes Table 1 gives, the weighted means are 36.83 to 40.86, never 42.08.
   - For 7 of the 16 variables (parent gender, cost of treatment, child gender, parent's age, number of children, child's age, time since diagnosis) every group mean is below 42.08, so no group sizes could give 42.08.
3. **Table 4's test statistics do not follow from its means and SDs.** Recomputed from the printed means and SDs with Table 1's group sizes, most statistics differ. Gender of parent: printed t = 2.10 (p = 0.037), recomputed t = 2.20 (p = 0.029). Primary caregiver: printed f = 3.00 (p = 0.030), recomputed f = 0.43 (p = 0.732). Other child with ASD: printed t = 1.88, recomputed 1.32. Gender of child: printed t = 2.00, recomputed 1.35. The table's full comparison is in the output. Table 4 labels two-group comparisons "f" (marital status, cost of treatment) as well as three-group ones.
4. **Table 3 is internally consistent, except for the overall score.** The four item means of each sub-scale sum to the printed sub-scale total (23.94, 20.60, 19.76). The three totals sum to 64.30, but "Overall social support" is printed as 57.30 (a difference of 7.00).
5. **Table 1 is consistent.** Every variable's group sizes sum to 142 and all percentages equal 100 n / 142 to rounding.

## Not explained

- **Total score row of Table 2** (42.08 ± 15.61) and **Tables 1, 3 and 4.** `rngdetect screen` (with the GPU and `--deep`, saved under `screen/`) found no generator match for the Table 3 item means and SDs, all Table 3 means and SDs, or the Table 4 means and SDs. It matched only Table 2's two columns, as did the original Europe PMC table screen. Table 1 (counts and percentages) was not screened. A single total-score value cannot be tested.
- **Why Table 2's numbers differ from the totals.** The mismatch between the item means (54.90) and the total (42.08), and the Table 4 and Table 3 inconsistencies above, are not explained. Possible explanations include a Table 2 prepared separately from the analysed data, an error in the totals, or items on a different scale. Nothing here shows which.
- **Raw data.** The article has no supplementary file, so the per-parent responses cannot be compared with the table.

## Open checks

- Whether the authors posted raw data or an earlier version (thesis, preprint, conference paper). None was searched for or downloaded; `sources/` is empty.
- The transcription was made from the article XML. The PDF in the paper folder was not compared with it.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- `np.random.uniform(0, 1, n)` equals `np.random.random_sample(n)` on the legacy `RandomState`. Each double uses two 32-bit Mersenne Twister words, so draws 0-39 use words 0-79 after `np.random.seed(0)` (`init_genrand(0)`).
- This is NumPy's seed 0, not R's `set.seed(0)` and not MATLAB's default stream. No R or MATLAB replay is provided, since the paper reports SPSS and nothing suggests R or MATLAB.
- The replay compares the text of each published cell with the generated value formatted to two decimals, so rounding is exact and no tolerance is used. The screen's fit (`a = 0.998, b = 3.004` and `a = 0.4998, b = 0.9989`) found the same blocks; the roundest parameters, `1 + 3u` and `0.5 + u`, reproduce all 40.

## Related reproductions

No author overlap was found with the existing reproductions or with the other flagged papers' author lists.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'Mean (±SD)*' | `np.random.seed(0)`, then `1 + 3 * np.random.random_sample(20)` | — | 0–19 | 20 of 20 |
| F1B2 | Table 2, column 'Mean (±SD)* [2nd]' | `np.random.seed(0)`, then `0.5 + 1 * np.random.random_sample(40)` | — | 20–39 | 20 of 20 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table1.csv`, `table2.csv`, `table3.csv`, `table4.csv` | the paper's four tables, transcribed from the article XML |
| `replay.py` | regenerates Table 2 with NumPy and compares every cell; exits non-zero on any mismatch |
| `checks.py` | consistency checks on the tables that need no generator |
| `compare.csv` | published value, generated value (exact generator output) and diff (published - generated), written by `replay.py` |
| `screen/` | inputs and output of `rngdetect screen` on the Table 3 and Table 4 columns |
| `sources/` | downloaded material; not committed (none) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Financial support and sponsorship; Acknowledgement). "Nil." The Acknowledgement adds: "This study is supported via funding from Prince Sattam Bin Abdulaziz University project number (PSAU/2025/R/1447)."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
