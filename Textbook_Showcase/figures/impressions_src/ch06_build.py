"""Chapter 6 graphics: Figure 6.2 (independent dimensionless numbers of the four seed sets, Table 6.1), Figure 6.3 (three chains,
diagram spec), Figure 6.4 (Planck shapes with the roots of (6.4)), flowchart spec (Figure 6.1), Impression 6.1 (one bath, three readings).
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch06_build.py
Then:  python Textbook_Showcase/tools/sb_figs.py figures/specs/ch06_fig2.json figures/specs/ch06_fig4.json
       python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch06_fig1.json figures/specs/ch06_fig3.json
"""
import csv
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.dirname(HERE)
ROOT = os.path.dirname(FIG)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import sb_motifs as M  # noqa: E402
import sb_style as S  # noqa: E402


def write_csv(name, header, rows):
    with open(os.path.join(FIG, "data", name), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow([f"{v:.12g}" if not isinstance(v, str) else v for v in r])


def write_json(name, obj):
    with open(os.path.join(FIG, "specs", name), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


def save(cv, name):
    with open(os.path.join(FIG, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(cv.svg())
    print("written", name)


# ---------------------------------------------------------------- Figure 6.2: Table 6.1, n - rank D
sets = [("S1", 5, 4), ("S2", 6, 4), ("S3", 5, 3), ("S4", 10, 4)]            # quantities, rank (Table 6.1, test T2)
rows = [(i + 1, n, r, n - r) for i, (_, n, r) in enumerate(sets)]
assert [r[3] for r in rows] == [1, 2, 2, 6]                                  # the independent numbers of Table 6.1
write_csv("ch06_fig2.csv", ["set", "quantities", "rank", "independent_numbers"], rows)
write_json("ch06_fig2.json", {
    "csv": "figures/data/ch06_fig2.csv", "out": "figures/ch06_fig2.svg", "kind": "bar", "x": "set",
    "series": [{"y": "independent_numbers", "label": "independent dimensionless numbers, n - rank D"}],
    "xlabel": "seed set (S1 ... S4 of Table 6.1)", "ylabel": "independent dimensionless numbers",
    "xticklabels": ["S1: 5 quantities, rank 4", "S2: 6, rank 4", "S3: 5, rank 3", "S4: 10, rank 4"], "legend": "upper left"})

# ---------------------------------------------------------------- Figure 6.4: Planck shapes x^n / (e^x - 1), maxima from (6.4)
def root(n):
    lo, hi = 0.5, n - 1e-9
    f = lambda x: (n - x) * math.exp(x) - n
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


xr = {n: root(n) for n in (3, 4, 5)}
assert abs(xr[3] - 2.821439) < 1e-6 and abs(xr[4] - 3.920690) < 1e-6 and abs(xr[5] - 4.965114) < 1e-6


def shape(n, x):
    return x ** n / math.expm1(x)


rows = []
for k in range(1, 241):
    x = 0.05 * k
    rows.append((x, shape(3, x) / shape(3, xr[3]), shape(4, x) / shape(4, xr[4]), shape(5, x) / shape(5, xr[5])))
write_csv("ch06_fig4.csv", ["x", "n3_frequency", "n4_log_interval", "n5_wavelength"], rows)
write_json("ch06_fig4.json", {
    "csv": "figures/data/ch06_fig4.csv", "out": "figures/ch06_fig4.svg", "kind": "line", "x": "x",
    "series": [{"y": "n3_frequency", "label": "n = 3, per unit frequency (peak x = 2.821439)"},
               {"y": "n4_log_interval", "label": "n = 4, per logarithmic interval (3.920690)"},
               {"y": "n5_wavelength", "label": "n = 5, per unit wavelength (4.965114)"}],
    "xlabel": "x = h nu / (k_B T)  or  h c / (lambda k_B T)", "ylabel": "x^n / (e^x - 1), scaled to its maximum", "ylim": [0, 1.5], "legend": "upper right"})

# ---------------------------------------------------------------- flowcharts
write_json("ch06_fig1.json", {
    "out": "figures/ch06_fig1.svg", "title": "Figure 6.1 - From units to the measured namespace",
    "nodes": [
        {"id": "dim", "text": "base dimensions M, L, T, K\nunit bridges: second, kelvin, e", "rank": 0, "col": 1, "kind": "premise"},
        {"id": "bk", "text": "(6.1) D w = 0\nBuckingham count n − rank D", "rank": 1, "col": 0, "kind": "equation"},
        {"id": "hom", "text": "32 relations of Chapters 1–9\nhomogeneous (V2)", "rank": 1, "col": 2, "kind": "check"},
        {"id": "t61", "text": "Table 6.1: S1–S4, counts 1, 2, 2, 6\n(T2, exact rational)", "rank": 2, "col": 0, "kind": "result"},
        {"id": "op", "text": "matched operational definitions\nsix speed roles kept apart", "rank": 2, "col": 2, "kind": "equation"},
        {"id": "ch", "text": "three chains:\nmechanical, spectral, thermal", "rank": 3, "col": 1, "kind": "equation"},
        {"id": "pl", "text": "(6.2)–(6.4) Planck comparison\nroots x₃, x₄, x₅  (V1, E1)", "rank": 4, "col": 0, "kind": "equation"},
        {"id": "red", "text": "Table 6.2 redundancies\nof the stored constants (T3)", "rank": 4, "col": 2, "kind": "check"},
        {"id": "ns", "text": "Table 6.4: the 47 entries of `measured`\nuncertainty and traceability", "rank": 5, "col": 1, "kind": "result"},
        {"id": "chk", "text": "51 checks, all met", "rank": 6, "col": 1, "kind": "check"}],
    "edges": [{"from": "dim", "to": "bk"}, {"from": "dim", "to": "hom"}, {"from": "bk", "to": "t61"}, {"from": "hom", "to": "op"},
              {"from": "t61", "to": "ch"}, {"from": "op", "to": "ch"}, {"from": "ch", "to": "pl"}, {"from": "ch", "to": "red"},
              {"from": "pl", "to": "ns"}, {"from": "red", "to": "ns"}, {"from": "ns", "to": "chk"}]})
write_json("ch06_fig3.json", {
    "out": "figures/ch06_fig3.svg", "title": "Figure 6.3 - Three chains of measurement and their unit bridges",
    "nodes": [
        {"id": "m", "text": "MECHANICAL\nlengths: a₀, AU, R☉, stored ℓ_P\nmass seat {ħ, m_e, m_p}", "rank": 0, "col": 0, "kind": "premise"},
        {"id": "s", "text": "SPECTRAL\nλ = c/ν, E = hν\nhydrogen ladder: one relay speed", "rank": 0, "col": 1, "kind": "premise"},
        {"id": "t", "text": "THERMAL\nT_CMB = 2.7255 K, a measured boundary state\nu = a_rad T⁴", "rank": 0, "col": 2, "kind": "premise"},
        {"id": "bm", "text": "bridge: kilogram from the exact h\nwith the metre and the second", "rank": 1, "col": 0, "kind": "equation"},
        {"id": "bs", "text": "bridge: electron-volt from e\nc as a unit bridge", "rank": 1, "col": 1, "kind": "equation"},
        {"id": "bt", "text": "bridge: kelvin to energy\nthrough k_B", "rank": 1, "col": 2, "kind": "equation"},
        {"id": "ns", "text": "measured namespace: one edition of the constants\nredundancies agree to 1e−11 (Table 6.2)", "rank": 2, "col": 1, "kind": "result"}],
    "edges": [{"from": "m", "to": "bm"}, {"from": "s", "to": "bs"}, {"from": "t", "to": "bt"},
              {"from": "bm", "to": "ns"}, {"from": "bs", "to": "ns"}, {"from": "bt", "to": "ns"}]})


# ---------------------------------------------------------------- Impression 6.1: one bath, three readings
def impression_6_1():
    W, H = 800, 520
    cv = M.Canvas(W, H, bg="#101c2c", title="A receiver in an isotropic push, with three conventions reading one spectrum")
    cv.text(24, 34, "One bath, three readings of its peak", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "The push arrives equally from every direction; the peak wavelength named depends on the spectral variable.", size=11, color="#c9d3dd")
    cx, cy = 400, 290
    cv.glow(cx, cy, 150, "#E69F00", 0.22)
    items = ((90, "#56B4E9", "per unit wavelength: 1.063 mm"), (140, "#F0E442", "per logarithmic interval: 1.346 mm"), (190, "#E69F00", "per unit frequency: 1.871 mm"))
    for r_, col, lab in items:
        cv.circle(cx, cy, r_, stroke=col, width=2.0, dash="7 5")
    for i, (r_, col, lab) in enumerate(items):
        cv.line(40, 100 + 24 * i, 74, 100 + 24 * i, color=col, width=2.0, dash="7 5")
        cv.text(82, 104 + 24 * i, "peak " + lab, size=12, color=col)
    for k in range(24):
        a = 2 * math.pi * k / 24
        cv.arrow(cx + 236 * math.cos(a), cy + 236 * math.sin(a), cx + 38 * math.cos(a), cy + 38 * math.sin(a), color="#f0b94a", width=1.6, head=6)
    cv.sphere(cx, cy, 26, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    M.impression_tag(cv)
    save(cv, "ch06_imp1.svg")


if __name__ == "__main__":
    impression_6_1()
