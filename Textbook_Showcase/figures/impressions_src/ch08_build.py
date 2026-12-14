"""Chapter 8 graphics: Figure 8.2 (positivity threshold of the relay update, f sweep on the 201-cell chain), Figure 8.3 (convergence
errors parsed from the output of record), Figure 8.4 (the step across the centre), flowchart spec (Figure 8.1), Impression 8.1.
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch08_build.py
Then:  python Textbook_Showcase/tools/sb_figs.py figures/specs/ch08_fig2.json figures/specs/ch08_fig3.json
       python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch08_fig1.json
"""
import csv
import json
import math
import os
import re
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


# ---------------------------------------------------------------- Figure 8.2: max |content| after 50 steps against f (Table 8.1)
def evolve(f, cells=201, steps=50):
    u = np.zeros(cells)
    u[cells // 2] = 1.0
    for _ in range(steps):
        u = u + f * (np.roll(u, 1) - 2 * u + np.roll(u, -1))
    return u


tab = {0.25: (0.0, 0.07958924), 0.5: (0.0, 0.1122752)}
for f, (lo, hi) in tab.items():
    u = evolve(f)
    assert abs(u.max() - hi) < 1e-7 and u.min() > -1e-15, (f, u.max(), u.min())
u = evolve(0.55)
assert abs(u.min() + 5.28e2) < 0.03 * 5.28e2 and abs(u.max() - 5.34e2) < 0.03 * 5.34e2, (u.min(), u.max())     # Table 8.1
rows = []
for k in range(5, 76):
    f = k / 100.0
    uu = evolve(f)
    rows.append((f, np.abs(uu).max(), -uu.min() if uu.min() < 0 else 1e-300))
write_csv("ch08_fig2.csv", ["f", "max_abs_content", "depth_below_zero"], rows)
write_json("ch08_fig2.json", {
    "csv": "figures/data/ch08_fig2.csv", "out": "figures/ch08_fig2.svg", "kind": "line", "x": "f", "logy": True,
    "series": [{"y": "max_abs_content", "label": "largest |content| after 50 steps"}],
    "xlabel": "relay fraction f", "ylabel": "largest |content|, 201 cells",
    "vlines": [{"x": 0.5, "text": "f = 1/2 = 1/d_max", "ypos": 0.5}], "legend": "upper left"})

# ---------------------------------------------------------------- Figure 8.3: convergence errors from the output of record
out = open(os.path.join(ROOT, "validation", "ch08_output.txt"), encoding="utf-8-sig").read()


def errs(fv):
    m = re.search(r"f = %s: max-norm errors n = 8\.\.128: (.*)" % fv, out)
    return [float(x) for x in m.group(1).split()]


e4, e6 = errs("0.250000"), errs("0.166667")
assert len(e4) == len(e6) == 5
ns = [8, 16, 32, 64, 128]
for e, expect in ((e4, 2.0), (e6, 4.0)):
    assert abs(math.log2(e[3] / e[4]) - expect) < 0.05
write_csv("ch08_fig3.csv", ["n", "f_quarter", "f_sixth"], [(n, a, b) for n, a, b in zip(ns, e4, e6)])
write_json("ch08_fig3.json", {
    "csv": "figures/data/ch08_fig3.csv", "out": "figures/ch08_fig3.svg", "kind": "line", "x": "n", "logx": True, "logy": True,
    "series": [{"y": "f_quarter", "label": "f = 1/4: slope -2 (order 2.000)"}, {"y": "f_sixth", "label": "f = 1/6: slope -4 (order 4.000)"}],
    "xlabel": "cells per unit length n", "ylabel": "max-norm error at T = 0.25", "legend": "lower left"})

# ---------------------------------------------------------------- flowchart: Figure 8.1
write_json("ch08_fig1.json", {
    "out": "figures/ch08_fig1.svg", "title": "Figure 8.1 - From the state space to a numerically admissible evolution",
    "nodes": [
        {"id": "ss", "text": "(8.1) admissible state space\nequalities and inequalities", "rank": 0, "col": 1, "kind": "premise"},
        {"id": "ex", "text": "(8.2)–(8.3) existence, uniqueness\nLipschitz; V_eng = 8π b³/7", "rank": 1, "col": 0, "kind": "equation"},
        {"id": "ref", "text": "(8.4) reference model u' = P u\nP = I − f L on a contact graph", "rank": 1, "col": 2, "kind": "equation"},
        {"id": "p1", "text": "Proposition 8.1: conservation, positivity\nf ≤ 1/d_max (T1, E2)", "rank": 2, "col": 1, "kind": "result"},
        {"id": "p2", "text": "Proposition 8.2: spectral limit\nTables 8.2, 8.3 (six graphs)", "rank": 3, "col": 0, "kind": "result"},
        {"id": "p3", "text": "Props 8.3, 8.4: relaxation (8.6)\norders 2 and 4  (E5, E6)", "rank": 3, "col": 2, "kind": "result"},
        {"id": "arr", "text": "(8.5), (8.7) arrest and divergence\nconvergent iff ab > 1  (T2)", "rank": 4, "col": 0, "kind": "equation"},
        {"id": "ref2", "text": "(8.8) refusal is not a singularity\nhalf-angle form exact  (E7, T4)", "rank": 4, "col": 2, "kind": "equation"},
        {"id": "chk", "text": "101 checks, all met", "rank": 5, "col": 1, "kind": "check"}],
    "edges": [{"from": "ss", "to": "ex"}, {"from": "ss", "to": "ref"}, {"from": "ex", "to": "p1"}, {"from": "ref", "to": "p1"},
              {"from": "p1", "to": "p2"}, {"from": "p1", "to": "p3"}, {"from": "p2", "to": "arr"}, {"from": "p3", "to": "ref2"},
              {"from": "arr", "to": "chk"}, {"from": "ref2", "to": "chk"}]})


# ---------------------------------------------------------------- Figure 8.4: the step across the centre, eq (8.8)
def figure_8_4():
    cv = M.Canvas(820, 380, bg=S.PAPER, title="A place advanced by d across the centre: the two algebraic forms of the new radius")
    ink, blue, ver, gr = S.INK, S.C["blue"], S.C["vermillion"], S.C["green"]
    cv.text(24, 28, "The step of a place at radius r₀ by d at angle ψ to the radial direction", size=13, color=ink, weight="bold")
    ox, oy = 150, 230
    cv.circle(ox, oy, 4, fill=ink, stroke=ink)
    cv.text(ox - 10, oy + 20, "centre", size=11, color=ink, anchor="end")
    r0 = 130
    ax, ay = ox + r0, oy
    cv.circle(ax, ay, 5, fill=S.C["orange"], stroke=ink)
    cv.text(ax + 8, ay + 18, "place, radius r₀", size=11, color=ink)
    cv.line(ox, oy, ax, ay, color=S.C["grey"], width=1.4)
    psi = math.radians(130)
    d = 150
    bx, by = ax + d * math.cos(psi), ay - d * math.sin(psi)
    cv.arrow(ax, ay, bx, by, color=blue, width=2.6, head=10)
    cv.text((ax + bx) / 2 + 10, (ay + by) / 2 - 10, "d", size=14, color=blue, weight="bold")
    cv.line(ox, oy, bx, by, color=ver, width=2.0, dash="5 3")
    cv.text((ox + bx) / 2 - 12, (oy + by) / 2 - 8, "r", size=14, color=ver, weight="bold", anchor="end")
    cv.text(ax - 56, ay - 14, "ψ", size=14, color=ink)
    cv.text(380, 110, "r² = (r₀ − d)² + 4 r₀ d cos²(ψ/2)", size=13, color=ink)
    cv.text(380, 136, "  = r₀² + d² + 2 r₀ d cos ψ                    (8.8)", size=13, color=ink)
    cv.text(380, 176, "Antipodal direction (ψ = π): the place passes through the centre.", size=12, color=ink)
    cv.text(380, 198, "half-angle form:  r = |r₀ − d|, exact; cos²(ψ/2) is computed from", size=12, color=gr)
    cv.text(380, 216, "the vector sum |n₀ + u|²/4, which is exactly zero.", size=12, color=gr)
    cv.text(380, 246, "law-of-cosines form: subtracts nearly equal terms;", size=12, color=ver)
    cv.text(380, 264, "error budget 8u/ρ², every digit lost for ρ ≤ 1e−8 (Table 8.6).", size=12, color=ver)
    cv.text(24, 360, "Schematic; ρ = |1 − d| is the distance of the end point from the centre.", size=10.5, color=S.C["grey"])
    save(cv, "ch08_fig4.svg")


# ---------------------------------------------------------------- Impression 8.1: conservative relay on a chain of solid spheres
def impression_8_1():
    W, H = 800, 520
    cv = M.Canvas(W, H, bg="#101c2c", title="Content passing between neighbouring solid spheres and spreading without loss")
    cv.text(24, 34, "A conservative relay: content passes between neighbours and spreads, none is lost", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "The same chain of solid spheres at three counts (m = 0, 4, 16): the glow is the content, and its total stays the same.", size=11, color="#c9d3dd")
    n = 15
    R = 22
    x0 = 100 + R
    for row, (m, sig) in enumerate(((0, 0.0), (4, 1.6), (16, 3.2))):
        y = 140 + 128 * row
        w = [math.exp(-((i - n // 2) ** 2) / (2 * sig * sig)) if sig else (1.0 if i == n // 2 else 0.0) for i in range(n)]
        tot = sum(w)
        for i in range(n):
            x = x0 + 2 * R * i
            cv.sphere(x, y, R - 1, light="#9db2cc", dark="#3a5578", rim="#1d3048")
        for i in range(n):
            x = x0 + 2 * R * i
            share = w[i] / tot
            if share > 0.002:
                cv.glow(x, y, R * (0.9 + 2.2 * share ** 0.5), "#f6c35a", min(0.95, 0.3 + 1.8 * share ** 0.5))
        for i in range(n - 1):
            if w[i] / tot > 0.01 and w[i + 1] / tot > 0.01:
                xa = x0 + 2 * R * i
                cv.arrow(xa + 8, y + 36, xa + 2 * R - 8, y + 36, color="#ffffff", width=1.4, head=5)
                cv.arrow(xa + 2 * R - 8, y + 44, xa + 8, y + 44, color="#ffffff", width=1.4, head=5)
        cv.text(24, y + 5, f"m = {m}", size=12, color="#c9d3dd")
    M.impression_tag(cv)
    save(cv, "ch08_imp1.svg")


if __name__ == "__main__":
    figure_8_4()
    impression_8_1()
