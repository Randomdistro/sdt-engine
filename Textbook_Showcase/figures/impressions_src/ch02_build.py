"""Chapter 2 graphics: Figure 2.2 (error laws, parsed from the output of record), Figure 2.3 (cap ratio, closed form),
Figure 2.4 (tangent caps on two great circles), flowchart spec (Figure 2.1), Impression 2.1 (twelve about one).
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch02_build.py
Then:  python Textbook_Showcase/tools/sb_figs.py figures/specs/ch02_fig2.json figures/specs/ch02_fig3.json
       python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch02_fig1.json
"""
import csv
import json
import math
import os
import re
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
            w.writerow([f"{v:.12g}" for v in r])


def write_json(name, obj):
    with open(os.path.join(FIG, "specs", name), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


def save(cv, name):
    with open(os.path.join(FIG, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(cv.svg())
    print("written", name)


# ---------------------------------------------------------------- Figure 2.2: parsed from validation/ch02_output.txt
out = open(os.path.join(ROOT, "validation", "ch02_output.txt"), encoding="utf-8-sig").read()
pat = re.compile(r"eps=(\S+)\s+relative error in eps: engine (\S+) \(budget (\S+)\)\s+haversine (\S+)\s+arccos form (\S+)")
rows = [tuple(float(x) for x in m.groups()) for m in pat.finditer(out)]
assert len(rows) == 5, rows
write_csv("ch02_fig2.csv", ["eps", "engine", "budget", "haversine", "arccos"], rows)
write_json("ch02_fig2.json", {
    "csv": "figures/data/ch02_fig2.csv", "out": "figures/ch02_fig2.svg", "kind": "line", "x": "eps", "logx": True, "logy": True,
    "series": [{"y": "arccos", "label": "arccos of C"}, {"y": "haversine", "label": "haversine"},
               {"y": "engine", "label": "engine angular_distance"}, {"y": "budget", "label": "registered budget 50u/eps"}],
    "xlabel": "distance from the antipode, eps = pi - psi (rad)", "ylabel": "relative error in eps",
    "ylim": [1e-15, 10], "legend": "upper right"})

# ---------------------------------------------------------------- Figure 2.3: cap / (pi a^2/d^2) against a/d, eq (2.6)
def exact(r):
    x = r * r
    return 2 * (1 - math.sqrt(1 - x)) / x


def series(r):
    x = r * r
    return 1 + x / 4 + x * x / 8 + 5 * x ** 3 / 64


rows = []
for k in range(1, 98):
    r = k / 100.0
    rows.append((r, exact(r), series(r)))
tab = {0.1: 1.002513, 0.5: 1.071797, 0.75: 1.203777}                      # Table 2.3
for r, v in tab.items():
    assert abs(exact(r) - v) < 6e-7, (r, exact(r), v)
write_csv("ch02_fig3.csv", ["a_over_d", "exact_ratio", "four_term_series"], rows)
write_json("ch02_fig3.json", {
    "csv": "figures/data/ch02_fig3.csv", "out": "figures/ch02_fig3.svg", "kind": "line", "x": "a_over_d",
    "series": [{"y": "exact_ratio", "label": "exact (2.6)"}, {"y": "four_term_series", "label": "four terms of the series"}],
    "xlabel": "sphere radius over centre distance, a/d", "ylabel": "cap solid angle / (pi a^2/d^2)",
    "marks": [{"x": 0.5, "y": exact(0.5), "text": "a/d = 1/2: 1.071797", "offset": [-120, 20]},
              {"x": 0.75, "y": exact(0.75), "text": "a/d = 3/4: 1.203777", "offset": [-120, 20]}],
    "legend": "upper left"})

# ---------------------------------------------------------------- flowchart: Figure 2.1
write_json("ch02_fig1.json", {
    "out": "figures/ch02_fig1.svg", "title": "Figure 2.1 - From a place on the sphere to the symmetric direction sets",
    "nodes": [
        {"id": "loc", "text": "a place = radius + direction\n(sphere_frame.hpp)", "rank": 0, "col": 1, "kind": "premise"},
        {"id": "sep", "text": "(2.1)–(2.3) separation\nhaversine, chord, five-part", "rank": 1, "col": 0, "kind": "equation"},
        {"id": "tri", "text": "(2.4) triangles, solid angle\nL'Huilier, Van Oosterom–Strackee", "rank": 1, "col": 2, "kind": "equation"},
        {"id": "cond", "text": "Table 2.2 error laws\nT1, T2: engine within 50u/ε", "rank": 2, "col": 0, "kind": "check"},
        {"id": "cap", "text": "(2.5)–(2.6) finite-source cap\nE3, Table 2.3", "rank": 2, "col": 2, "kind": "equation"},
        {"id": "dod", "text": "Proposition 2.1: dodecardinal set\ncensus 4, 2, 4, 1", "rank": 3, "col": 1, "kind": "equation"},
        {"id": "cov", "text": "(2.7) twelve caps cover 0.803848\nof the sphere of directions", "rank": 4, "col": 0, "kind": "result"},
        {"id": "eul", "text": "Proposition 2.2: equal cells π/3\nEuler counts V = 14, 20", "rank": 4, "col": 2, "kind": "result"},
        {"id": "axis", "text": "(2.8)–(2.11) axis, azimuth,\ncircular branch r ≥ Om", "rank": 5, "col": 0.5, "kind": "equation"},
        {"id": "chk", "text": "77 checks, all met\nV, T, E series", "rank": 5, "col": 1.8, "kind": "check"}],
    "edges": [{"from": "loc", "to": "sep"}, {"from": "loc", "to": "tri"}, {"from": "sep", "to": "cond"}, {"from": "tri", "to": "cap"},
              {"from": "cond", "to": "dod"}, {"from": "cap", "to": "dod"}, {"from": "dod", "to": "cov"}, {"from": "dod", "to": "eul"},
              {"from": "cov", "to": "axis"}, {"from": "eul", "to": "chk"}]})


# ---------------------------------------------------------------- Figure 2.4: tangent caps on two great circles
def arc(cv, cx, cy, r, a0, a1, color, width):
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy - r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    large = 1 if (a1 - a0) > 180 else 0
    cv.add(f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 0 {x1:.1f},{y1:.1f}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="butt"/>')


def figure_2_4():
    cv = M.Canvas(820, 400, bg=S.PAPER, title="Twelve 30-degree caps on two great circles of the sphere of directions")
    ink = S.INK
    cv.text(24, 28, "The contact shell as a cover of directions: caps of half-angle 30° at the vertices", size=13, color=ink, weight="bold")
    cols = [S.C["blue"], S.C["orange"]]
    # left: great circle perpendicular to [111]: six vertices at 60 degrees
    cx, cy, r = 170, 205, 100
    cv.circle(cx, cy, r, stroke=S.GRID, width=1.0)
    for k in range(6):
        a = 60 * k + 15
        arc(cv, cx, cy, r, a - 30, a + 30, cols[k % 2], 14)
        cv.circle(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)), 3.5, fill=ink, stroke=ink)
    cv.text(cx, 340, "great circle perpendicular to [111]", size=12, color=ink, anchor="middle", weight="bold")
    cv.text(cx, 360, "six vertices 60° apart: the caps are tangent", size=11, color=S.C["grey"], anchor="middle")
    cv.text(cx, 378, "and close the circle (6 × 60° = 360°)", size=11, color=S.C["grey"], anchor="middle")
    # right: great circle perpendicular to [001]: four vertices at 90 degrees, square holes between
    cx2 = 500
    cv.circle(cx2, cy, r, stroke=S.GRID, width=1.0)
    for k in range(4):
        a = 90 * k + 45
        arc(cv, cx2, cy, r, a - 30, a + 30, cols[k % 2], 14)
        cv.circle(cx2 + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)), 3.5, fill=ink, stroke=ink)
    for k in range(4):
        a = 90 * k
        arc(cv, cx2, cy, r, a - 15, a + 15, S.C["vermillion"], 14)
    cv.line(cx2 + r + 10, cy, cx2 + r + 52, cy - 40, color=S.C["vermillion"], width=1.2)
    cv.text(cx2 + r + 56, cy - 44, "square hole", size=12, color=S.C["vermillion"], weight="bold")
    cv.text(cx2 + r + 56, cy - 28, "45° from four vertices,", size=11, color=ink)
    cv.text(cx2 + r + 56, cy - 12, "15° beyond the caps", size=11, color=ink)
    cv.text(cx2, 340, "great circle perpendicular to [001]", size=12, color=ink, anchor="middle", weight="bold")
    cv.text(cx2, 360, "four vertices 90° apart: gaps of 30°", size=11, color=S.C["grey"], anchor="middle")
    cv.text(cx2, 378, "covered fraction of the sphere: 0.803848", size=11, color=S.C["grey"], anchor="middle")
    save(cv, "ch02_fig4.svg")


# ---------------------------------------------------------------- Impression 2.1: twelve solid spheres about a central one
def impression_2_1():
    W, H = 800, 520
    cv = M.Canvas(W, H, bg="#101c2c", title="Twelve solid spheres touching a central sphere, with arrivals pushing inward")
    cv.text(24, 34, "Twelve contact neighbours: the dodecardinal shell of a central sphere", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Each outer sphere touches the centre and four of its fellows; every arrival pushes inward. Three front spheres are omitted to show the centre.", size=11, color="#c9d3dd")
    V = []
    for a in (1, -1):
        for b in (1, -1):
            V += [(a, b, 0), (a, 0, b), (0, a, b)]
    V = [tuple(c / math.sqrt(2) for c in v) for v in V]
    ay, ax = math.radians(28), math.radians(-22)

    def rot(v):
        x, y, z = v
        x, z = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay)
        y, z = y * math.cos(ax) - z * math.sin(ax), y * math.sin(ax) + z * math.cos(ax)
        return x, y, z

    R = 56
    cx, cy = 400, 292
    items = [((0, 0, 0), "c")] + [(v, "o") for v in V]
    proj = []
    for v, kind in items:
        x, y, z = rot(v)
        proj.append((z, x, y, kind, v))
    front = sorted([t for t in proj if t[3] == 'o'], key=lambda t: -t[0])[:3]
    proj = [t for t in proj if t not in front]
    proj.sort(key=lambda t: t[0])                      # back to front (larger z toward the viewer)
    for z, x, y, kind, v in proj:
        px, py = cx + x * 2 * R, cy - y * 2 * R
        sc = 1.0 + 0.05 * z
        if kind == "c":
            cv.sphere(px, py, R * sc, light="#fff3cc", dark="#e0a030", rim="#f0c060")
        else:
            cv.sphere(px, py, R * sc, light="#9db2cc", dark="#3a5578", rim="#1d3048")
        if kind == "o" and z > -0.15:
            d = math.hypot(x, y)
            if d > 0.25:
                ux, uy = x / d, -y / d
                sx, sy = px + ux * (R * sc + 4), py + uy * (R * sc + 4)
                cv.arrow(sx + ux * 46, sy + uy * 46, sx, sy, color="#f0b94a", width=2.0, head=7)
    M.impression_tag(cv)
    save(cv, "ch02_imp1.svg")


if __name__ == "__main__":
    figure_2_4()
    impression_2_1()
