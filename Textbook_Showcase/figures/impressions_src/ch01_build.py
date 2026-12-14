"""Chapter 1 graphics: data (Figures 1.3, 1.4), diagram (Figure 1.2), flowchart spec (Figure 1.1), Impression 1.1.
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch01_build.py
Then:  python Textbook_Showcase/tools/sb_figs.py figures/specs/ch01_fig3.json figures/specs/ch01_fig4.json
       python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch01_fig1.json
Data are evaluated from the closed forms of the chapter, (1.9) and (1.13), and asserted against the values of
validation/ch01_output.txt (E1, T7, E4, E5) before they are written.
"""
import csv
import itertools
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
            w.writerow([f"{v:.12g}" for v in r])


def write_json(name, obj):
    with open(os.path.join(FIG, "specs", name), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


def save(cv, name):
    with open(os.path.join(FIG, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(cv.svg())
    print("written", name)


# ---------------------------------------------------------------- data: Figure 1.3 (BC helix chords), eq (1.9)
rho, h, ct = 3 * math.sqrt(3) / 10, 1 / math.sqrt(10), -2.0 / 3.0
th = math.acos(ct)
rows = []
for j in range(1, 13):
    d2 = 2 * rho * rho * (1 - math.cos(j * th)) + j * j * h * h
    rows.append((j, math.sqrt(d2), d2))
assert all(abs(r[2] - 1.0) < 1e-12 for r in rows[:3])        # d1 = d2 = d3 = a  (E1)
assert abs(rows[3][2] - 8.0 / 3.0) < 1e-12                    # d4^2 = 8/3        (E1)
write_csv("ch01_fig3.csv", ["j", "d_over_a", "d2_over_a2"], rows)
write_json("ch01_fig3.json", {
    "csv": "figures/data/ch01_fig3.csv", "out": "figures/ch01_fig3.svg", "kind": "line", "x": "j",
    "series": [{"y": "d_over_a", "label": "|P_k - P_(k+j)| / a"}],
    "xlabel": "index separation j along the helix", "ylabel": "chord length / edge a",
    "marks": [{"x": 3, "y": 1.0, "text": "j = 1, 2, 3: exactly a", "offset": [-70, 24]},
              {"x": 4, "y": math.sqrt(8.0 / 3.0), "text": "j = 4: √(8/3) a = 1.632993 a", "offset": [12, 8]}],
    "legend": "lower right"})

# ---------------------------------------------------------------- data: Figure 1.4 (reach per hop), eq (1.13)
def units(vs):
    return [tuple(c / math.sqrt(sum(x * x for x in v)) for c in v) for v in vs]

SC = units([v for a in range(3) for s in (1, -1) for v in [tuple(s if i == a else 0 for i in range(3))]])
FCC = units([tuple(v) for v in itertools.product((1, -1, 0), repeat=3) if sorted(map(abs, v)) == [0, 1, 1]])
BCC = units([tuple(v) for v in itertools.product((1, -1), repeat=3)])
assert (len(SC), len(FCC), len(BCC)) == (6, 12, 8)

def hP(vs, u):
    return max(sum(a * b for a, b in zip(v, u)) for v in vs)

rows = []
for k in range(0, 91):
    t = math.radians(k)
    u = (math.cos(t), math.sin(t), 0.0)
    rows.append((k, hP(SC, u), hP(FCC, u), hP(BCC, u)))
# Table 1.2 of the chapter, directions [100] (k=0) and [110] (k=45); the [111] column is off this plane
assert abs(rows[0][1] - 1.0) < 1e-12 and abs(rows[0][2] - 0.707107) < 1e-6 and abs(rows[0][3] - 0.577350) < 1e-6
assert abs(rows[45][1] - 0.707107) < 1e-6 and abs(rows[45][2] - 1.0) < 1e-12 and abs(rows[45][3] - 0.816497) < 1e-6
write_csv("ch01_fig4.csv", ["theta_deg", "simple_cubic", "face_centred_cubic", "body_centred_cubic"], rows)
write_json("ch01_fig4.json", {
    "csv": "figures/data/ch01_fig4.csv", "out": "figures/ch01_fig4.svg", "kind": "line", "x": "theta_deg",
    "series": [{"y": "simple_cubic", "label": "simple cubic"}, {"y": "face_centred_cubic", "label": "face-centred cubic"},
               {"y": "body_centred_cubic", "label": "body-centred cubic"}],
    "xlabel": "direction in the (001) plane: angle from [100] (degrees)", "ylabel": "reach per hop h_P",
    "ylim": [0.38, 1.05], "vlines": [{"x": 45.0, "text": "[110]", "ypos": 0.06}], "legend": "lower right"})

# ---------------------------------------------------------------- flowchart: Figure 1.1
write_json("ch01_fig1.json", {
    "out": "figures/ch01_fig1.svg", "title": "Figure 1.1 - From the posited statements to what the contact network forces",
    "nodes": [
        {"id": "ax", "text": "Table 1.1: nine statements R1–R6, M1–M3\nposited vs derived", "rank": 0, "col": 1, "kind": "premise"},
        {"id": "g", "text": "(1.1)–(1.4) contact graph\nrelay count ≥ graph distance", "rank": 1, "col": 0, "kind": "equation"},
        {"id": "s", "text": "(1.5)–(1.6) trace and deviator\ninvariants I₁, J₂, J₃", "rank": 1, "col": 2, "kind": "equation"},
        {"id": "tet", "text": "(1.7)–(1.8) five tetrahedra about an edge\nΔ = 7.356103°", "rank": 2, "col": 0, "kind": "equation"},
        {"id": "ico", "text": "(1.11) twelve about one\ngap g = 0.102924", "rank": 2, "col": 1, "kind": "equation"},
        {"id": "bc", "text": "(1.9)–(1.10) face-stacked chain\ncos ϑ = −2/3, never closes", "rank": 2, "col": 2, "kind": "equation"},
        {"id": "dia", "text": "(1.12) corner-sharing network\ndiamond limit φ = π√3/16", "rank": 3, "col": 0.5, "kind": "result"},
        {"id": "reach", "text": "(1.13)–(1.14) reach per hop\nanisotropy A = 1/r_in", "rank": 3, "col": 2, "kind": "equation"},
        {"id": "vol", "text": "(1.17)–(1.18) three volumes\nenvelope, exclusion, engaged", "rank": 4, "col": 0.5, "kind": "equation"},
        {"id": "sel", "text": "isotropy selects the network\nas the average structure", "rank": 4, "col": 2, "kind": "result"},
        {"id": "chk", "text": "75 checks, all met\nV0–V4, T1–T8, E1–E5", "rank": 5, "col": 1, "kind": "check"}],
    "edges": [{"from": "ax", "to": "g"}, {"from": "ax", "to": "s"}, {"from": "g", "to": "tet"}, {"from": "g", "to": "ico"},
              {"from": "g", "to": "bc"}, {"from": "tet", "to": "dia"}, {"from": "ico", "to": "dia"}, {"from": "bc", "to": "reach"},
              {"from": "dia", "to": "vol"}, {"from": "reach", "to": "sel"}, {"from": "vol", "to": "chk"}, {"from": "sel", "to": "chk"}]})


# ---------------------------------------------------------------- diagram: Figure 1.2 (five about an edge)
def wedge(cv, cx, cy, r, a0, a1, fill, stroke):
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy - r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    large = 1 if (a1 - a0) > 180 else 0
    cv.add(f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 0 {x1:.1f},{y1:.1f} Z" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')


def figure_1_2():
    cv = M.Canvas(820, 385, bg=S.PAPER, title="Five tetrahedra about a common edge leave a gap of 7.356103 degrees")
    ink = S.INK
    cv.text(24, 28, "Looking along the shared edge: five regular tetrahedra do not close a full turn", size=13, color=ink, weight="bold")
    cx, cy, r = 220, 200, 130
    delta = math.degrees(math.acos(1.0 / 3.0))
    fills = ["#e8f1fa", "#fff4dc", "#e3f5ee", "#f3e6ef", "#e8f1fa"]
    a = 90.0
    for i in range(5):
        wedge(cv, cx, cy, r, a, a + delta, fills[i], S.C["blue"])
        mid = math.radians(a + delta / 2)
        cv.text(cx + 0.62 * r * math.cos(mid), cy - 0.62 * r * math.sin(mid) + 4, f"{i + 1}", size=14, color=ink, anchor="middle", weight="bold")
        a += delta
    gap = 360.0 - 5 * delta
    wedge(cv, cx, cy, r, a, a + gap, "#fbe6dc", S.C["vermillion"])
    cv.circle(cx, cy, 3.5, fill=ink, stroke=ink)
    # leader to the gap
    gm = math.radians(a + gap / 2)
    gx, gy = cx + r * math.cos(gm), cy - r * math.sin(gm)
    cv.line(gx, gy, 440, 118, color=S.C["vermillion"], width=1.4)
    cv.text(446, 116, "gap Δ = 2π − 5δ", size=13, color=S.C["vermillion"], weight="bold")
    cv.text(446, 136, "= 0.128388 rad = 7.356103°", size=12, color=ink)
    cv.text(446, 176, "dihedral angle of one tetrahedron", size=12, color=ink)
    cv.text(446, 196, "δ = arccos(1/3) = 70.528779°", size=12, color=ink)
    cv.text(446, 236, "five together subtend", size=12, color=ink)
    cv.text(446, 256, "5δ = 352.643897°  < 360°", size=12, color=ink)
    cv.text(446, 296, "Regular tetrahedra cannot tile three-space (test T2).", size=12, color=S.C["grey"])
    cv.text(446, 316, "The network absorbs the deficit at corner-sharing hinges.", size=12, color=S.C["grey"])
    cv.text(24, 372, "The wedges are drawn to scale in angle; edge-on, each tetrahedron appears as a wedge of angle δ.", size=10.5, color=S.C["grey"])
    assert abs(gap - 7.356103) < 1e-5 and abs(5 * delta - 352.643897) < 1e-5
    save(cv, "ch01_fig2.svg")


# ---------------------------------------------------------------- impression 1.1
def impression_1_1():
    W, H = 800, 520
    cv = M.Canvas(W, H, bg="#101c2c", title="A relay passing along the contacts of a medium of touching solid spheres")
    cv.text(24, 34, "A medium of contiguous solid spations; a change relays across the contacts", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Each sphere touches its neighbours; the highlighted route is one hop per contact.", size=11, color="#c9d3dd")
    R = 30
    cols, rows_ = 11, 6
    pts = {}
    ox, oy = 62, 120
    for j in range(rows_):
        for i in range(cols):
            x = ox + i * 2 * R * 1.0 + (R if j % 2 else 0)
            y = oy + j * R * math.sqrt(3)
            pts[(i, j)] = (x, y)
    route = [(0, 2), (1, 2), (2, 2), (3, 2), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2), (9, 2)]
    on_route = set(route)
    for (i, j), (x, y) in pts.items():
        if (i, j) in on_route:
            cv.sphere(x, y, R - 1, light="#fff3cc", dark="#e0a030", rim="#f0c060")
        else:
            cv.sphere(x, y, R - 1, light="#8aa0bd", dark="#34506f", rim="#1d3048")
    for a, b in zip(route, route[1:]):
        (x1, y1), (x2, y2) = pts[a], pts[b]
        dx, dy = x2 - x1, y2 - y1
        n = math.hypot(dx, dy)
        cv.arrow(x1 + dx / n * 10, y1 + dy / n * 10, x2 - dx / n * 10, y2 - dy / n * 10, color="#ffffff", width=2.0, head=7)
    # arrivals pushing on the left boundary of the medium
    for k in range(5):
        y = 150 + k * 50
        cv.arrow(10, y, 40, y, color="#f0b94a", width=2.0, head=7)
    cv.text(24, H - 44, "The route follows contacts: the number of hops is at least the graph distance, relation (1.3).", size=11, color="#c9d3dd")
    M.impression_tag(cv)
    save(cv, "ch01_imp1.svg")


if __name__ == "__main__":
    figure_1_2()
    impression_1_1()
