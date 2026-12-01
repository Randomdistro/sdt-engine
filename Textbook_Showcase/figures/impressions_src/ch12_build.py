"""Chapter 12 graphics: Figure 12.2 (arrival weighting of a moving form, (12.1a)), Figure 12.3 (engaged volume against the sphere,
(12.5)), Figure 12.4 (lock-fraction diagram), flowchart spec (Figure 12.1), Impression 12.1 (a form moving through the arrival).
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch12_build.py
Then:  python Textbook_Showcase/tools/sb_figs.py figures/specs/ch12_fig2.json figures/specs/ch12_fig3.json
       python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch12_fig1.json
"""
import csv
import json
import math
import os
import sys

import numpy as np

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
            w.writerow([f"{v:.12g}" for v in r])


def write_json(name, obj):
    with open(os.path.join(FIG, "specs", name), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


def save(cv, name):
    with open(os.path.join(FIG, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(cv.svg())
    print("written", name)


# ---------------------------------------------------------------- Figure 12.2: phi'(n) / (Phi / 4pi) = 1 + beta cos(theta), eq (12.1a)
mu, w = np.polynomial.legendre.leggauss(24)
for beta in (0.2, 0.5, 0.9):                                                   # p = (4 pi / 3) beta (Phi/4pi): eq (12.2)
    q = 2 * math.pi * float(np.sum(w * (1 + beta * mu) * mu))
    assert abs(q - 4 * math.pi * beta / 3) < 1e-12
rows = [(k, 1 + 0.2 * math.cos(math.radians(k)), 1 + 0.5 * math.cos(math.radians(k)), 1 + 0.9 * math.cos(math.radians(k))) for k in range(0, 181, 3)]
write_csv("ch12_fig2.csv", ["theta_deg", "beta_0p2", "beta_0p5", "beta_0p9"], rows)
write_json("ch12_fig2.json", {
    "csv": "figures/data/ch12_fig2.csv", "out": "figures/ch12_fig2.svg", "kind": "line", "x": "theta_deg",
    "series": [{"y": "beta_0p2", "label": "v/c = 0.2"}, {"y": "beta_0p5", "label": "v/c = 0.5"}, {"y": "beta_0p9", "label": "v/c = 0.9"}],
    "xlabel": "angle theta between the arrival direction and the velocity (degrees)", "ylabel": "arrival weight, (1 + (v/c) cos theta)",
    "marks": [{"x": 0, "y": 1.9, "text": "head-on: 1 + v/c", "offset": [12, -6]}, {"x": 180, "y": 0.1, "text": "from behind: 1 - v/c", "offset": [-215, 2]}],
    "legend": "upper right"})

# ---------------------------------------------------------------- Figure 12.3: engaged volume and the full sphere, eq (12.5)
Vb = lambda b: 4 * math.pi / 3 * b ** 3
assert abs(8 * math.pi / 7 * 2.5 ** 3 - 56.09986881410) < 1e-9 and abs(Vb(2.5) - 8 * math.pi / 7 * 2.5 ** 3 - 9.349978135684) < 1e-9
rows = []
for k in range(0, 101):
    x = k / 100.0
    rows.append((x, x ** 3, 6.0 / 7.0 * x ** 3.5, math.sqrt(x)))
write_csv("ch12_fig3.csv", ["r_over_b", "sphere_volume_fraction", "engaged_volume_fraction", "lock_fraction"], rows)
write_json("ch12_fig3.json", {
    "csv": "figures/data/ch12_fig3.csv", "out": "figures/ch12_fig3.svg", "kind": "line", "x": "r_over_b",
    "series": [{"y": "sphere_volume_fraction", "label": "full sphere, (r/b)^3"}, {"y": "engaged_volume_fraction", "label": "engaged, (6/7)(r/b)^3.5"},
               {"y": "lock_fraction", "label": "lock fraction, sqrt(r/b)"}],
    "xlabel": "radius over the c-boundary radius, r/b", "ylabel": "fraction of the sphere of radius b",
    "marks": [{"x": 1.0, "y": 6 / 7, "text": "engaged 6/7, wake 1/7", "offset": [-300, -120]}], "legend": "upper left"})

# ---------------------------------------------------------------- flowchart: Figure 12.1
write_json("ch12_fig1.json", {
    "out": "figures/ch12_fig1.svg", "title": "Figure 12.1 - From a moving form in the arrival to resistance and the convergence floor",
    "nodes": [
        {"id": "arr", "text": "(12.1a) arrival weighted by motion\nφ' = (Φ/4π)(1 + v·n/c)", "rank": 0, "col": 1, "kind": "premise"},
        {"id": "mom", "text": "(12.1)–(12.3) p = m v\nm = Φ V_disp / (3 ℓ_P³ c²)", "rank": 1, "col": 0, "kind": "equation"},
        {"id": "rad", "text": "(12.4) exclusion radius\nR_excl = (3V/4π)^(1/3)", "rank": 1, "col": 2, "kind": "equation"},
        {"id": "eng", "text": "(12.5)–(12.6) engaged and wake\n8πb³/7 and 4πb³/21", "rank": 2, "col": 1, "kind": "equation"},
        {"id": "fl", "text": "(12.7)–(12.8) convergence floor\na = 7c²/(6 R_CMB) = 1.100606e−10 m s⁻²", "rank": 3, "col": 1, "kind": "result"},
        {"id": "nuc", "text": "(12.9) nuclear volume ledger\nTable 12.2: reduction = B/(Mc²)", "rank": 4, "col": 1, "kind": "result"},
        {"id": "chk", "text": "27 checks, all met", "rank": 5, "col": 1, "kind": "check"}],
    "edges": [{"from": "arr", "to": "mom"}, {"from": "arr", "to": "rad"}, {"from": "mom", "to": "eng"}, {"from": "rad", "to": "eng"},
              {"from": "eng", "to": "fl"}, {"from": "fl", "to": "nuc"}, {"from": "nuc", "to": "chk"}]})


# ---------------------------------------------------------------- Figure 12.4: lock-fraction diagram
def figure_12_4():
    cv = M.Canvas(820, 400, bg=S.PAPER, title="A c-boundary of radius b: the lock fraction rises as the square root of the radius")
    ink = S.INK
    cv.text(24, 28, "Engaged volume inside a c-boundary of radius b: lock fraction f(r) = √(r/b)", size=13, color=ink, weight="bold")
    cx, cy, R = 250, 215, 150
    n = 60
    for k in range(n, 0, -1):
        r = R * k / n
        f = math.sqrt(k / n)
        shade = int(255 - 150 * f)
        cv.circle(cx, cy, r, fill=f"#{shade:02x}{int(shade*0.92):02x}{int(min(255, shade*0.7+60)):02x}", stroke="none", width=0)
    cv.circle(cx, cy, R, stroke=S.C["vermillion"], width=2.4)
    cv.circle(cx, cy, 3.5, fill=ink, stroke=ink)
    cv.line(cx, cy, cx + R, cy, color=ink, width=1.4)
    cv.text(cx + R / 2, cy - 8, "b", size=14, color=ink, anchor="middle", weight="bold")
    cv.text(cx - 20, cy + 22, "f → 0 at the centre", size=11, color=ink, anchor="end")
    cv.text(cx + R + 12, cy + 100, "f → 1 at the boundary", size=11, color=ink)
    cv.text(530, 120, "V_eng = 4π ∫₀ᵇ r² √(r/b) dr = 8π b³/7        (12.5)", size=12, color=ink)
    cv.text(530, 150, "V_wake = 4π b³/3 − V_eng = 4π b³/21        (12.6)", size=12, color=ink)
    cv.text(530, 190, "engaged / sphere = 6/7 = 0.857143", size=12.5, color=S.C["vermillion"], weight="bold")
    cv.text(530, 214, "wake / sphere    = 1/7 = 0.142857", size=12.5, color=S.C["blue"], weight="bold")
    cv.text(530, 256, "At b = 2.5: V_eng = 56.099869,  V_wake = 9.349978,", size=12, color=ink)
    cv.text(530, 276, "sum 65.449847 = enclosing sphere.", size=12, color=ink)
    cv.text(24, 386, "The shading shows the lock fraction at each radius (darker is more locked); the figure is a schematic of the weighting, not of regions.", size=10.5, color=S.C["grey"])
    save(cv, "ch12_fig4.svg")


# ---------------------------------------------------------------- Impression 12.1: a form moving through the arrival
def impression_12_1():
    W, H = 800, 520
    cv = M.Canvas(W, H, bg="#101c2c", title="A solid form moving to the right meets more arrivals head-on than from behind")
    cv.text(24, 34, "A form in motion meets the arrival more head-on than from behind", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "The white arrow is the movement. At rest the push is the same from every direction; the motion weights the arrivals toward the front.", size=11, color="#c9d3dd")
    cx, cy = 400, 290
    cv.glow(cx, cy, 110, "#E69F00", 0.30)
    cv.sphere(cx, cy, 50, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    cv.arrow(cx + 62, cy, cx + 150, cy, color="#ffffff", width=5, head=16)
    beta = 0.7
    for k in range(24):
        a = 2 * math.pi * k / 24
        wgt = 1 + beta * math.cos(a)
        r1, r0 = 230, 70
        cv.arrow(cx + r1 * math.cos(a), cy - r1 * math.sin(a), cx + r0 * math.cos(a), cy - r0 * math.sin(a), color="#f0b94a", width=0.8 + 2.4 * wgt, head=6 + 3 * wgt)
    M.impression_tag(cv)
    save(cv, "ch12_imp1.svg")


if __name__ == "__main__":
    figure_12_4()
    impression_12_1()
