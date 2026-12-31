# NCD medicines in Uganda's health facilities

A Fieldwork worked example, for teaching: describing a survey under its sampling weight. It uses 196 health facilities
from Uganda's Service Availability and Readiness Assessment (SARA), 2013. For each one, the file says which medicines
for non-communicable diseases (NCDs) it had on the day of the survey. The facilities were not sampled in proportion to
the country's, so each figure is weighted by the survey's own weight.

| File | What it holds |
| --- | --- |
| `data/ANALYTIC.SARA-with-variable-list.xlsx` | 196 facilities, 36 columns, and a second sheet, Variables, that labels them. As the Dryad deposit holds it, byte for byte |
| `fieldwork-project.json.gz` | The Fieldwork project, three workflows (below) |
| `manual.json` | The steps that build the project from an empty canvas, as the Manual tab shows them |
| `check/reference.py`, `check/reference.json` | The same figures computed again in Python, without Fieldwork, and its output |
| `NOTICE.txt`, `provenance.json` | Where the data come from, their terms, and what was done |

**Terms.** Dryad publishes the data as CC0. Its usage note says the original database is the property of the Uganda
Ministry of Health. `LICENSE` (CC0) covers this repository's own files.

## What the file holds

- `WEIGHT`: the survey's sampling weight. 18 different values, summing to 5,746.7.
- Eleven medicine columns, each 1 where the facility had the medicine and 0 where it did not: amitriptyline (`M1`),
  atenolol (`M3`), ceftriaxone (`M5`), glibenclamide (`M10`), salbutamol inhaler (`M13`), simvastatin (`M14`),
  metformin (`M50`), insulin (`M51`), ACE inhibitors (`M53`), beclomethasone inhaler (`M59`) and nifedipine (`M79`).
- `NCDscore`, labelled "Constructed EM-NCD score": the count of ten of these medicines, all but `M5` ceftriaxone, an
  antibiotic. This holds for all 196 facilities. It runs from 0 (73 facilities) to 9 (1).
- `region`, `fac_type` and `ManAuthority`: codes the file does not explain. Their meanings come from the paper's Table 2
  (doi:10.1371/journal.pone.0192332.t002). Its counts match the file's, and so does every cell of its count of
  medicines by group:

| Column | Codes |
| --- | --- |
| `region` | 201 West (23 facilities), 202 North (63), 203 East (64), 204 South (46). South holds Kampala, the capital |
| `fac_type` | 2 General hospital (17), 3 HC-IV (17), 4 HC-III (68), 5 HC-II (94) |
| `ManAuthority` | 1 Public (125), 2 Private not-for-profit (43), 3 Private for-profit (28) |

## The workflows

Each workflow reads the file with its Variables sheet as the data dictionary, says in **Describe columns…** what the
codes mean and that `WEIGHT` is the sampling weight, and describes the medicines with **Descriptive statistics**. Each
group is estimated within the whole survey. **Select rows by value** keeps `NCDscore`'s rows, and **Chart** draws the
weighted mean count at each group with its 95% interval, the whole survey as All. The figures are Fieldwork's.
`check/reference.py` gives the same to within 1e-6.

**1. Which NCD medicines does each level of facility have?**

| Level | Facilities | Mean NCDscore, weighted (95% interval) | Unweighted |
| --- | --- | --- | --- |
| General hospital | 17 | 6.77 (6.12 to 7.42) | 6.59 |
| HC-IV | 17 | 3.27 (1.50 to 5.04) | 3.88 |
| HC-III | 68 | 2.29 (1.77 to 2.81) | 2.03 |
| HC-II | 94 | 0.96 (0.58 to 1.35) | 0.85 |

All 196 together: 1.80 weighted (1.46 to 2.14), against 2.02 unweighted.

The first workflow also draws insulin's weighted percent by level, keeping `M51`'s rows where it is 1. The percent of
facilities with each medicine, weighted (95% interval, Korn and Graubard's):

| Medicine | General hospital | HC-IV | HC-III | HC-II |
| --- | --- | --- | --- | --- |
| Amitriptyline | 100% (80 to 100) | 55% (15 to 90) | 71% (58 to 82) | 19% (11 to 29) |
| Atenolol | 66% (38 to 88) | 38% (7 to 79) | 21% (11 to 35) | 13% (6 to 22) |
| Glibenclamide | 89% (62 to 99) | 70% (25 to 97) | 23% (13 to 37) | 14% (7 to 24) |
| Metformin | 97% (75 to 100) | 65% (23 to 94) | 22% (12 to 36) | 10% (4 to 18) |
| Insulin | 83% (58 to 97) | 8% (0 to 31) | 5% (1 to 14) | 2% (0 to 9) |
| ACE inhibitors | 94% (71 to 100) | 28% (3 to 74) | 14% (6 to 27) | 7% (2 to 15) |
| Nifedipine | 93% (66 to 100) | 52% (14 to 88) | 36% (23 to 50) | 21% (12 to 32) |
| Simvastatin | 7% (0 to 34) | 0% (0 to 20) | 7% (2 to 18) | 1% (0 to 6) |
| Salbutamol inhaler | 45% (20 to 72) | 12% (2 to 37) | 28% (17 to 41) | 9% (4 to 16) |
| Beclomethasone inhaler | 3% (0 to 25) | 0% (0 to 20) | 1% (0 to 8) | 2% (0 to 8) |
| Ceftriaxone, not in NCDscore | 93% (66 to 100) | 75% (27 to 98) | 38% (25 to 52) | 27% (17 to 38) |

**2. Does it differ by who runs the facility?**

| Managing authority | Facilities | Mean NCDscore, weighted (95% interval) | Unweighted |
| --- | --- | --- | --- |
| Public | 125 | 1.20 (0.83 to 1.57) | 1.33 |
| Private not-for-profit | 43 | 3.00 (2.10 to 3.89) | 3.53 |
| Private for-profit | 28 | 2.53 (1.64 to 3.42) | 2.79 |

**3. Does it differ by region?**

| Region | Facilities | Mean NCDscore, weighted (95% interval) | Unweighted |
| --- | --- | --- | --- |
| West | 23 | 1.27 (0.48 to 2.07) | 1.61 |
| North | 63 | 2.16 (1.55 to 2.76) | 2.43 |
| East | 64 | 1.41 (0.73 to 2.10) | 1.44 |
| South | 46 | 2.01 (1.38 to 2.63) | 2.48 |

## Limits

- **The weight only.** The paper calls the sample stratified, across 10 districts, but the file gives no stratum or
  cluster. So each facility is taken as its own unit, and the intervals may be too wide or too narrow.
- **Small groups.** HC-IV and general hospitals have 17 facilities each, so their intervals are wide. Where every
  facility in a group had a medicine, or none did, the interval is still given, from Korn and Graubard's rule.
- **The groups overlap.** 9 of the 17 general hospitals are private not-for-profit, and 5 are public; 105 of the 125
  public facilities are HC-III or HC-II. The West has 1 general hospital of its 23 facilities, the North 7 of 63. So
  each comparison is partly one between levels. Nothing here adjusts one comparison for another, and nothing tests a
  difference. The paper does both, with a weighted Poisson regression.
- **Thirteen referral hospitals were left out** by the paper. The file holds the 196 it analysed.
- **The survey's year.** Dryad and the paper's abstract say 2013; the paper's data statement says "SARA Uganda 2014".
- **A label that does not fit its values.** `PubHosp` is labelled "Public sector hospital", but it is 1 for all 125
  public facilities, of every level. This example does not use it.
- **A misprint in the paper's Table 2.** HC-IV with 1 to 3 medicines is 4 of 17, which is 23.5%; the table prints
  25.5%.

## Sources

- Armstrong-Hough M, Kishore SP, Byakika S, Mutungi G, Nunez-Smith M, Schwartz JI. Data from: Disparities in
  availability of essential medicines to treat non-communicable diseases in Uganda: a Poisson analysis using the
  Service Availability and Readiness Assessment. Dryad, 2019. doi:10.5061/dryad.t41s2.
- The study: PLOS ONE, 2018. doi:10.1371/journal.pone.0192332. Open, CC BY 4.0.
