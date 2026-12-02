"""Chapter 7 graphics: Figure 7.3 (torus smoothing rates, eq 7.5), Figure 7.4 (skein triad diagram), Figure 7.2 (Alexander
polynomials from exact integer arithmetic, asserted against Table 7.1), flowchart spec (Figure 7.1), Impression 7.1 (a knotted tube).
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch07_build.py
Then:  python Textbook_Showcase/tools/sb_figs.py figures/specs/ch07_fig3.json figures/specs/ch07_fig2.json
       python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch07_fig1.json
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
            w.writerow([f"{v:.12g}" for v in r])


def write_json(name, obj):
    with open(os.path.join(FIG, "specs", name), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


def save(cv, name):
    with open(os.path.join(FIG, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(cv.svg())
    print("written", name)


# ---------------------------------------------------------------- Figure 7.3: omega^2 / varpi^2 = p^2 m^2 + q^2 n^2, trefoil (2,3)
p, q = 2, 3
rows = [(m, p * p * m * m, p * p * m * m + q * q, p * p * m * m + 4 * q * q) for m in range(0, 7)]
assert rows[0][1] == 0 and rows[1][2] == 13 and rows[2][3] == 16 + 36                  # (m,n) = (1,1): 13; (2,2): 52
write_csv("ch07_fig3.csv", ["m", "n0", "n1", "n2"], rows)
write_json("ch07_fig3.json", {
    "csv": "figures/data/ch07_fig3.csv", "out": "figures/ch07_fig3.svg", "kind": "line", "x": "m",
    "series": [{"y": "n0", "label": "n = 0"}, {"y": "n1", "label": "n = 1"}, {"y": "n2", "label": "n = 2"}],
    "xlabel": "toroidal harmonic number m", "ylabel": "restoring rate squared, omega^2 / varpi^2",
    "marks": [{"x": 0, "y": 0, "text": "(0,0): the uniform mode, zero", "offset": [10, 80]}], "legend": "upper left"})


# ---------------------------------------------------------------- Figure 7.2: Alexander polynomials by exact integer arithmetic
def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def pdiv(num, den):
    num = num[:]
    out = [0] * (len(num) - len(den) + 1)
    for i in range(len(out) - 1, -1, -1):
        c = num[i + len(den) - 1] // den[-1]
        out[i] = c
        for j, d in enumerate(den):
            num[i + j] -= c * d
    assert not any(num), "inexact division"
    return out


def tn(n):
    return [-1] + [0] * (n - 1) + [1]


def alexander(p, q):
    return pdiv(pmul(tn(p * q), tn(1)), pmul(tn(p), tn(q)))


assert alexander(2, 3) == [1, -1, 1]
assert alexander(2, 5) == [1, -1, 1, -1, 1]
assert alexander(3, 4) == [1, -1, 0, 1, 0, -1, 1]                                  # Table 7.1
assert alexander(2, 7) == [1, -1, 1, -1, 1, -1, 1]


def ev(poly, t):
    return sum(c * t ** k for k, c in enumerate(poly))


assert [abs(ev(alexander(a, b), -1)) for a, b in ((2, 3), (2, 5), (3, 4))] == [3, 5, 3]
polys = {"t23": alexander(2, 3), "t25": alexander(2, 5), "t34": alexander(3, 4)}
rows = []
for k in range(0, 161):
    t = -1.2 + 0.02 * k
    rows.append((t, ev(polys["t23"], t), ev(polys["t25"], t), ev(polys["t34"], t)))
write_csv("ch07_fig2.csv", ["t", "trefoil_2_3", "cinquefoil_2_5", "knot_3_4"], rows)
write_json("ch07_fig2.json", {
    "csv": "figures/data/ch07_fig2.csv", "out": "figures/ch07_fig2.svg", "kind": "line", "x": "t",
    "series": [{"y": "trefoil_2_3", "label": "(2,3):  t^2 - t + 1"}, {"y": "cinquefoil_2_5", "label": "(2,5):  t^4 - t^3 + t^2 - t + 1"},
               {"y": "knot_3_4", "label": "(3,4):  t^6 - t^5 + t^3 - t + 1"}],
    "xlabel": "t", "ylabel": "Alexander polynomial",
    "marks": [{"x": -1.0, "y": 3.0, "text": "t = -1: 3, 5, 3 (odd)", "offset": [10, 20]}, {"x": 1.0, "y": 1.0, "text": "t = 1: 1 for all", "offset": [-120, 40]}],
    "ylim": [0, 12], "legend": "upper center"})

# ---------------------------------------------------------------- flowchart: Figure 7.1
write_json("ch07_fig1.json", {
    "out": "figures/ch07_fig1.svg", "title": "Figure 7.1 - From a closed route to the stability and reconnection of a winding",
    "nodes": [
        {"id": "cl", "text": "(7.1) closure of a route\n∮ k ds = 2π n", "rank": 0, "col": 1, "kind": "premise"},
        {"id": "win", "text": "(7.2) Alexander polynomial\nTable 7.1  (T1, T2, V2)", "rank": 1, "col": 0, "kind": "equation"},
        {"id": "bud", "text": "(7.3)–(7.4) mode speeds\nProposition 7.1, 144 modes", "rank": 1, "col": 2, "kind": "equation"},
        {"id": "cls", "text": "34 coprime pairs: Δ ≠ 1, palindromic,\nodd |Δ(−1)|  (T3)", "rank": 2, "col": 0, "kind": "check"},
        {"id": "stab", "text": "(7.5) smoothing rates\nω² = ϖ² (p²m² + q²n²)  (T6, E3)", "rank": 2, "col": 2, "kind": "equation"},
        {"id": "rec", "text": "(7.6)–(7.7) reconnection\nConway skein, recurrence", "rank": 3, "col": 1, "kind": "equation"},
        {"id": "res", "text": "trefoil one crossing change from the unknot\ncinquefoil 1 + 3z² + z⁴", "rank": 4, "col": 1, "kind": "result"},
        {"id": "chk", "text": "36 checks, all met", "rank": 5, "col": 1, "kind": "check"}],
    "edges": [{"from": "cl", "to": "win"}, {"from": "cl", "to": "bud"}, {"from": "win", "to": "cls"}, {"from": "bud", "to": "stab"},
              {"from": "cls", "to": "rec"}, {"from": "stab", "to": "rec"}, {"from": "rec", "to": "res"}, {"from": "res", "to": "chk"}]})


# ---------------------------------------------------------------- drawing helpers for knots (height-sorted segments with halos)
def path_runs(cv, pts, sel, color, width):
    """Draw the segments in sel (indices i meaning pts[i]->pts[i+1]) as continuous round-joined paths."""
    sel = sorted(sel)
    runs, cur = [], []
    for i in sel:
        if cur and i == cur[-1] + 1:
            cur.append(i)
        else:
            if cur:
                runs.append(cur)
            cur = [i]
    if cur:
        runs.append(cur)
    for r in runs:
        d = "M%.1f,%.1f " % pts[r[0]] + " ".join("L%.1f,%.1f" % pts[k + 1] for k in r)
        cv.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')


def draw_curve(cv, pts, zs, color, width, halo=None, bg="#ffffff", dark=None, zthr=0.15):
    """Layered passes: outline of the whole curve, colour of the whole curve, then the over-strands (height above zthr) again."""
    outline = halo if halo else dark
    ow = width + (7 if halo else 3)
    n = len(pts) - 1
    for sel in (list(range(n)), [i for i in range(n) if zs[i] > zthr]):
        if outline:
            path_runs(cv, pts, sel, outline, ow)
        path_runs(cv, pts, sel, color, width)


def trefoil(n=720, scale=1.0):
    pts, zs = [], []
    for i in range(n + 1):
        t = 2 * math.pi * i / n
        pts.append((scale * (math.sin(t) + 2 * math.sin(2 * t)), scale * (math.cos(t) - 2 * math.cos(2 * t))))
        zs.append(-math.sin(3 * t))
    return pts, zs


def figure_7_3():
    cv = M.Canvas(820, 360, bg=S.PAPER, title="The skein triad: trefoil, unknot and Hopf link")
    ink, blue = S.INK, S.C["blue"]
    cv.text(24, 28, "One crossing change links the trefoil to the unknot through the Hopf link:  ∇₊ − ∇₋ = z ∇₀", size=13, color=ink, weight="bold")
    # trefoil
    pts, zs = trefoil(scale=24)
    pts = [(150 + x, 165 + y) for x, y in pts]
    draw_curve(cv, pts, zs, blue, 4.0, halo="#ffffff")
    cv.text(150, 290, "trefoil  (L₊)", size=12.5, color=ink, anchor="middle", weight="bold")
    cv.text(150, 310, "∇ = 1 + z²", size=12, color=ink, anchor="middle")
    # Hopf link: two circles, z = +y for A and -y for B
    cx = 410
    A, zA, B, zB = [], [], [], []
    for i in range(361):
        t = 2 * math.pi * i / 360
        ax, ay = -26 + 62 * math.cos(t), 62 * math.sin(t)
        bx, by = 26 + 62 * math.cos(t), 62 * math.sin(t)
        A.append((cx + ax, 165 + ay)); zA.append(ay)
        B.append((cx + bx, 165 + by)); zB.append(-by)
    def run(pts_, col, sel):
        path_runs(cv, pts_, list(sel), "#ffffff", 10)
        path_runs(cv, pts_, list(sel), col, 4.0)

    run(B, S.C["green"], range(360))
    run(A, S.C["orange"], range(360))
    run(B, S.C["green"], [k for k in range(360) if B[k][1] > 165 + 6])   # lower half of B over A at the lower crossing
    cv.text(cx, 290, "Hopf link  (L₀)", size=12.5, color=ink, anchor="middle", weight="bold")
    cv.text(cx, 310, "∇ = z", size=12, color=ink, anchor="middle")
    # unknot
    ux = 670
    pts = [(ux + 62 * math.cos(2 * math.pi * i / 120), 165 + 62 * math.sin(2 * math.pi * i / 120)) for i in range(121)]
    draw_curve(cv, pts, [0] * 121, S.C["vermillion"], 4.0)
    cv.text(ux, 290, "unknot  (L₋)", size=12.5, color=ink, anchor="middle", weight="bold")
    cv.text(ux, 310, "∇ = 1", size=12, color=ink, anchor="middle")
    cv.text(24, 346, "Check: (1 + z²) − 1 = z · z.   Crossing diagrams are drawn with the over-strand continuous.", size=11, color=S.C["grey"])
    save(cv, "ch07_fig4.svg")


def impression_7_1():
    W, H = 800, 520
    cv = M.Canvas(W, H, bg="#101c2c", title="A trefoil-wound tube with arrivals pushing on it")
    cv.text(24, 34, "A persistent form with the topology of a trefoil", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "A closed solid tube that cannot be undone without crossing itself; the arrivals push on the form from outside.", size=11, color="#c9d3dd")
    pts, zs = trefoil(n=900, scale=52)
    pts = [(400 + x, 290 + y) for x, y in pts]
    cv.glow(400, 290, 230, "#E69F00", 0.16)
    draw_curve(cv, pts, zs, "#f6d27a", 16, dark="#1b2a40")
    for k in range(16):
        a = 2 * math.pi * k / 16 + 0.2
        cv.arrow(400 + 330 * math.cos(a), 290 + 215 * math.sin(a), 400 + 270 * math.cos(a), 290 + 172 * math.sin(a), color="#f0b94a", width=2.0, head=7)
    M.impression_tag(cv)
    save(cv, "ch07_imp1.svg")


if __name__ == "__main__":
    figure_7_3()
    impression_7_1()
