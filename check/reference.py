"""Independent figures for this example, computed without Fieldwork from data/ANALYTIC.SARA-with-variable-list.xlsx.

Each group (a level of facility, a managing authority, a region) is a domain of the whole survey: the weighted mean of
NCDscore and the weighted percent of facilities with each medicine, with standard errors by Taylor linearization,
each facility its own unit (the file gives no strata or clusters), drawn with replacement, no finite population
correction. Degrees of freedom are the group's facilities less one. A mean's 95% limits use t on those degrees of
freedom; a percent's are Korn and Graubard's (1998), as NCHS applies them.

Run: python check/reference.py data/ANALYTIC.SARA-with-variable-list.xlsx check/reference.json
Needs openpyxl and scipy."""
import sys, math, json, collections
import openpyxl
from scipy import stats
wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
rows = list(wb.worksheets[0].iter_rows(values_only=True)); h = list(rows[0]); R = [dict(zip(h, r)) for r in rows[1:]]
n = len(R)
def domain(ind, y):
    w = [r["WEIGHT"] for r in R]; W = sum(wi * d for wi, d in zip(w, ind))
    m = sum(wi * d * yi for wi, d, yi in zip(w, ind, y)) / W
    z = [wi * d * (yi - m) / W for wi, d, yi in zip(w, ind, y)]
    zb = sum(z) / n
    se = math.sqrt(n / (n - 1) * sum((zi - zb) ** 2 for zi in z))
    nd = sum(ind); df = nd - 1
    return m, se, nd, df
def kg(p, se, nd, df, a=0.05):
    if p in (0, 1): raw = nd
    else: raw = p * (1 - p) / se ** 2
    ratio = stats.t.ppf(1 - a / 2, nd - 1) / stats.t.ppf(1 - a / 2, df)
    e = min(raw * ratio ** 2, nd); x = p * e
    lo = 0.0 if x <= 0 else stats.beta.ppf(a / 2, x, e - x + 1)
    hi = 1.0 if x >= e else stats.beta.ppf(1 - a / 2, x + 1, e - x)
    return lo, hi
MED = ["M1", "M3", "M10", "M13", "M14", "M50", "M51", "M53", "M59", "M79", "M5"]
out = {}
for g in ["fac_type", "ManAuthority", "region"]:
    for code in sorted({r[g] for r in R}):
        ind = [1 if r[g] == code else 0 for r in R]
        m, se, nd, df = domain(ind, [r["NCDscore"] for r in R])
        t = stats.t.ppf(0.975, df)
        line = {"n": nd, "mean": m, "se": se, "lower": m - t * se, "upper": m + t * se, "df": df}
        meds = {}
        for c in MED:
            p, sp, _, _ = domain(ind, [1 if r[c] == 1 else 0 for r in R])
            lo, hi = kg(p, sp, nd, df)
            meds[c] = [100 * p, 100 * float(lo), 100 * float(hi)]
        out[f"{g}={code}"] = {**line, "percent of 1": meds}
        print(f"{g}={code}: n {nd} mean {m:.3f} se {se:.3f} ({m-t*se:.3f} to {m+t*se:.3f}) df {df}")
with open(sys.argv[2], "w") as f:
    json.dump({"computed": "Python " + sys.version.split()[0] + ", scipy " + __import__("scipy").__version__
               + ", openpyxl " + openpyxl.__version__, "groups": out}, f, indent=1)
    f.write("\n")
