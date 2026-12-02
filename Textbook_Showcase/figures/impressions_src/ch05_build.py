"""Chapter 5 graphics: Figure 5.2 (isotropic moments, closed form against quadrature), Figure 5.3 (Law VI budget against p/(p+q)),
Figure 5.4 (budget triangle and torus), flowchart spec (Figure 5.1), Impression 5.1 (a trefoil winding on a solid torus).
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch05_build.py
Then:  python Textbook_Showcase/tools/sb_figs.py figures/specs/ch05_fig2.json figures/specs/ch05_fig3.json
       python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch05_fig1.json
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


def dfact(n):
    return 1 if n <= 0 else n * dfact(n - 2)


# ---------------------------------------------------------------- Figure 5.2: monomial moments (5.2) against quadrature
mu, wmu = np.polynomial.legendre.leggauss(48)
phi = (np.arange(96) + 0.5) * 2 * math.pi / 96


def quad(a, b, c):
    tot = 0.0
    for m, w in zip(mu, wmu):
        s = math.sqrt(1 - m * m)
        x, y = s * np.cos(phi), s * np.sin(phi)
        tot += w * np.mean(x ** a * y ** b) * m ** c
    return tot / 2.0


rows = []
for n in range(0, 11):
    cf_z = dfact(-1) * dfact(-1) * dfact(2 * n - 1) / dfact(2 * n + 1)
    cf_xy = dfact(2 * n - 1) * dfact(1) / dfact(2 * n + 3)
    q_z, q_xy = quad(0, 0, 2 * n), quad(2 * n, 2, 0)
    assert abs(cf_z - q_z) < 1e-12 and abs(cf_xy - q_xy) < 1e-12, (n, cf_z, q_z, cf_xy, q_xy)
    rows.append((n, cf_z, q_z, cf_xy, q_xy))
assert abs(quad(2, 2, 0) - 1 / 15) < 1e-12                                        # (5.3): <x^2 y^2> = 1/15
write_csv("ch05_fig2.csv", ["n", "z_closed", "z_quadrature", "xy_closed", "xy_quadrature"], rows)
write_json("ch05_fig2.json", {
    "csv": "figures/data/ch05_fig2.csv", "out": "figures/ch05_fig2.svg", "kind": "line", "x": "n", "logy": True,
    "series": [{"y": "z_closed", "label": "<z^(2n)> = 1/(2n+1), closed form (5.2)"}, {"y": "z_quadrature", "label": "<z^(2n)>, quadrature"},
               {"y": "xy_closed", "label": "<x^(2n) y^2>, closed form (5.2)"}, {"y": "xy_quadrature", "label": "<x^(2n) y^2>, quadrature"}],
    "xlabel": "n  (the moment has power 2n)", "ylabel": "moment over the unit sphere", "legend": "upper right"})

# ---------------------------------------------------------------- Figure 5.3: Law VI budget against p/(p+q)
rows = []
for k in range(1, 100):
    f = k / 100.0                                    # f = p/(p+q)
    vt, vp = math.sqrt(f), math.sqrt(1 - f)
    assert abs(vt * vt + vp * vp - 1) < 1e-14
    rows.append((f, vt, vp, vt * vt + vp * vp))
write_csv("ch05_fig3.csv", ["p_over_pq", "vT_over_c", "vP_over_c", "budget"], rows)
assert abs(math.sqrt(0.4) - 0.632456) < 1e-6 and abs(math.sqrt(0.6) - 0.774597) < 1e-6   # trefoil (2,3)
write_json("ch05_fig3.json", {
    "csv": "figures/data/ch05_fig3.csv", "out": "figures/ch05_fig3.svg", "kind": "line", "x": "p_over_pq",
    "series": [{"y": "vT_over_c", "label": "v_T / c"}, {"y": "vP_over_c", "label": "v_P / c"}, {"y": "budget", "label": "(v_T^2 + v_P^2) / c^2"}],
    "xlabel": "share of the winding on the long way, p / (p + q)", "ylabel": "speed over c",
    "marks": [{"x": 0.5, "y": 1 / math.sqrt(2), "text": "electron (1,1): 0.707107 each", "offset": [12, -26]},
              {"x": 0.4, "y": math.sqrt(0.4), "text": "trefoil (2,3): v_T = 0.632456", "offset": [-170, -22]}],
    "legend": "lower center"})

# ---------------------------------------------------------------- flowchart: Figure 5.1
write_json("ch05_fig1.json", {
    "out": "figures/ch05_fig1.svg", "title": "Figure 5.1 - From the operators of the Ruleset to the laws of the engine",
    "nodes": [
        {"id": "rule", "text": "Ruleset: six operators, nine axioms,\nseventeen theorems", "rank": 0, "col": 0, "kind": "premise"},
        {"id": "eng", "text": "Engine: six laws, eighteen theorems\nbanners at lines 242 ... 2377", "rank": 0, "col": 2, "kind": "premise"},
        {"id": "map", "text": "Table 5.3: operators against laws\nmany-to-many map", "rank": 1, "col": 1, "kind": "equation"},
        {"id": "mom", "text": "(5.1)–(5.3) isotropic moments\nProposition 5.1, closed form (5.2)", "rank": 2, "col": 0, "kind": "equation"},
        {"id": "six", "text": "Table 5.2 principal relation\nof each law", "rank": 2, "col": 2, "kind": "equation"},
        {"id": "vi", "text": "Law VI budget v_T² + v_P² = c²\nmodes (p,q)", "rank": 3, "col": 2, "kind": "result"},
        {"id": "num", "text": "Table 5.4 theorem numbering\nin the three texts", "rank": 3, "col": 0, "kind": "check"},
        {"id": "lab", "text": "Table 5.5 evidence labels\none label per number, downgrade trace", "rank": 4, "col": 1, "kind": "result"},
        {"id": "chk", "text": "26 checks, all met", "rank": 5, "col": 1, "kind": "check"}],
    "edges": [{"from": "rule", "to": "map"}, {"from": "eng", "to": "map"}, {"from": "map", "to": "mom"}, {"from": "map", "to": "six"},
              {"from": "six", "to": "vi"}, {"from": "mom", "to": "num"}, {"from": "vi", "to": "lab"}, {"from": "num", "to": "lab"},
              {"from": "lab", "to": "chk"}]})


# ---------------------------------------------------------------- Figure 5.4: budget triangle and torus
def figure_5_4():
    cv = M.Canvas(820, 380, bg=S.PAPER, title="The movement budget as a right triangle and the torus it describes")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "Law VI: the budget c² = v_T² + v_P² for a winding mode (p, q) = (2, 3)", size=13, color=ink, weight="bold")
    vt, vp = math.sqrt(2 / 5), math.sqrt(3 / 5)
    sc = 220
    x0, y0 = 60, 300
    cv.line(x0, y0, x0 + vt * sc, y0, color=blue, width=3)
    cv.line(x0 + vt * sc, y0, x0 + vt * sc, y0 - vp * sc, color=ver, width=3)
    cv.line(x0, y0, x0 + vt * sc, y0 - vp * sc, color=ink, width=3)
    cv.text(x0 + vt * sc / 2, y0 + 22, "v_T = c √(p/(p+q)) = 0.632456 c", size=11.5, color=blue, anchor="middle")
    cv.text(x0 + vt * sc + 10, y0 - vp * sc / 2, "v_P = c √(q/(p+q))", size=11.5, color=ver)
    cv.text(x0 + vt * sc + 10, y0 - vp * sc / 2 + 16, "= 0.774597 c", size=11.5, color=ver)
    cv.text(x0 + 24, y0 - vp * sc / 2 - 16, "c", size=15, color=ink, weight="bold")
    # torus: top view
    cx, cy, Rr, a = 600, 190, 90, 36
    cv.circle(cx, cy, Rr + a, fill="#fff4dc", stroke=S.C["orange"], width=2)
    cv.circle(cx, cy, Rr - a, fill=S.PAPER, stroke=S.C["orange"], width=2)
    cv.circle(cx, cy, Rr, stroke=S.C["grey"], width=1.0, dash="4 3")
    cv.line(cx, cy, cx + Rr, cy, color=ink, width=1.4)
    cv.text(cx + Rr / 2, cy - 8, "R", size=13, color=ink, anchor="middle", weight="bold")
    cv.line(cx + Rr, cy + 2, cx + Rr + a, cy + 2, color=ink, width=1.4)
    cv.text(cx + Rr + a / 2, cy + 18, "a", size=13, color=ink, anchor="middle", weight="bold")
    cv.text(cx, 330, "R/a = √(q/p) = 1.224745   (top view of the solid torus)", size=12, color=ink, anchor="middle")
    cv.text(cx, 350, "p turns the long way, q turns the short way", size=11, color=S.C["grey"], anchor="middle")
    cv.text(24, 370, "The two legs are the share of the budget in circulation round the long axis and round the tube; they sum to c² for every (p, q).", size=10.5, color=S.C["grey"])
    save(cv, "ch05_fig4.svg")


# ---------------------------------------------------------------- Impression 5.1: trefoil winding on a solid torus
def impression_5_1():
    W, H = 800, 520
    cv = M.Canvas(W, H, bg="#101c2c", title="A trefoil winding on a solid torus")
    cv.text(24, 34, "A persistent form: a winding path on a solid torus", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "A path winding twice the long way and three times round the tube closes after one circuit; the push arrives from outside.", size=11, color="#c9d3dd")
    cx, cy, R, a = 400, 290, 150, 56
    tilt = math.radians(58)

    def proj(x, y, z):
        return cx + x, cy + y * math.cos(tilt) - z * math.sin(tilt), y * math.sin(tilt) + z * math.cos(tilt)

    p, q = 2, 3
    pts = []
    for i in range(0, 721):
        t = 2 * math.pi * i / 720
        x = (R + a * 0.98 * math.cos(q * t)) * math.cos(p * t)
        y = (R + a * 0.98 * math.cos(q * t)) * math.sin(p * t)
        z = a * 0.98 * math.sin(q * t)
        pts.append(proj(x, y, z))
    for k in range(len(pts) - 1):
        (x1, y1, d1), (x2, y2, d2) = pts[k], pts[k + 1]
        if d1 <= -10:
            cv.line(x1, y1, x2, y2, color="#a88f4a", width=3.4)
    # torus body: spheres along the core circle, drawn back to front
    ring = []
    for i in range(72):
        u = 2 * math.pi * i / 72
        px, py, d = proj(R * math.cos(u), R * math.sin(u), 0)
        ring.append((d, px, py))
    ring.sort()
    for d, px, py in ring:
        cv.sphere(px, py, a * (1 + 0.0006 * d), light="#8aa0bd", dark="#34506f", rim="#1d3048")
    # front half of the winding
    for k in range(len(pts) - 1):
        (x1, y1, d1), (x2, y2, d2) = pts[k], pts[k + 1]
        if d1 > -10:
            cv.line(x1, y1, x2, y2, color="#f6d27a", width=4.2)
    for y in (150, 250, 350, 450):
        cv.arrow(40, y, 100, y, color="#f0b94a", width=2.0, head=7)
    M.impression_tag(cv)
    save(cv, "ch05_imp1.svg")


if __name__ == "__main__":
    figure_5_4()
    impression_5_1()
