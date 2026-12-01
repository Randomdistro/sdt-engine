"""Chapter 3 graphics: Figure 3.2 (relay speed against depth), Figure 3.4 (grazing-delay orders, parsed from the output of
record), Figure 3.3 (ray geometry diagram), flowchart spec (Figure 3.1), Impression 3.1 (hop length against depth).
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch03_build.py
Then:  python Textbook_Showcase/tools/sb_figs.py figures/specs/ch03_fig2.json figures/specs/ch03_fig4.json
       python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch03_fig1.json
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


# ---------------------------------------------------------------- Figure 3.2: c_far / c against depth, eq (3.5)
rows = []
for k in range(0, 51):
    z = k / 100.0
    rows.append((z, (1 - z) ** 2, 1 - 2 * z))
assert abs(rows[10][1] - 0.81) < 1e-12 and abs(rows[10][2] - 0.8) < 1e-12
# expansions of 1/c_far - 1/c: (2z + 3z^2 + ...) and (2z + 4z^2 + ...): agree at first order, differ by z/2 at second
z = 1e-3
d1 = 1 / (1 - z) ** 2 - 1
d2 = 1 / (1 - 2 * z) - 1
assert abs((d2 - d1) / d1 - z / 2) < 1e-5
write_csv("ch03_fig2.csv", ["z", "closure_squared", "shared_form"], rows)
write_json("ch03_fig2.json", {
    "csv": "figures/data/ch03_fig2.csv", "out": "figures/ch03_fig2.svg", "kind": "line", "x": "z",
    "series": [{"y": "closure_squared", "label": "c(1 - z)^2   (3.5)"}, {"y": "shared_form", "label": "c(1 - 2z)   shared form"}],
    "xlabel": "depth z = Om / r", "ylabel": "far-frame relay speed / c",
    "marks": [{"x": 0.1, "y": 0.81, "text": "z = 0.1: 0.81 and 0.80", "offset": [14, 12]}],
    "legend": "upper right"})

# ---------------------------------------------------------------- Figure 3.4: orders of the grazing delay (output of record)
out = open(os.path.join(ROOT, "validation", "ch03_output.txt"), encoding="utf-8-sig").read()
m = re.search(r"D1 = (\S+) s .*?D2 = (\S+) s .*?D3 = (\S+) s", out)
D1, D2, D3 = (float(x) for x in m.groups())
assert abs(D2 / D1 - 7.9531e-7) < 1e-10 and abs(D3 / D1 - 1.4368e-12) < 1e-15
write_csv("ch03_fig4.csv", ["order", "relative_to_first"], [(1, 1.0), (2, D2 / D1), (3, D3 / D1)])
write_json("ch03_fig4.json", {
    "csv": "figures/data/ch03_fig4.csv", "out": "figures/ch03_fig4.svg", "kind": "bar", "x": "order", "logy": True,
    "series": [{"y": "relative_to_first", "label": "term / first-order delay"}],
    "xlabel": "order k of the series (3.7)", "ylabel": "contribution relative to the first order",
    "ylim": [1e-14, 10], "marks": [], "legend": "upper right"})

# ---------------------------------------------------------------- flowchart: Figure 3.1
write_json("ch03_fig1.json", {
    "out": "figures/ch03_fig1.svg", "title": "Figure 3.1 - From a count of contacts to the delay of a grazing signal",
    "nodes": [
        {"id": "osc", "text": "duration is an oscillator count\n(3.1) c_relay = P_l / P_t", "rank": 0, "col": 1, "kind": "premise"},
        {"id": "six", "text": "Table 3.0 six speed roles\nTable 3.1 hop counts Λ/ℓ_P", "rank": 1, "col": 0, "kind": "equation"},
        {"id": "rec", "text": "(3.2) recurrence counts\nn_orb = 2πk r/ℓ_P  (T4)", "rank": 1, "col": 1.4, "kind": "equation"},
        {"id": "gam", "text": "(3.3) boundary circulation\nΓ = 2π c_b Om", "rank": 1, "col": 2.6, "kind": "equation"},
        {"id": "set", "text": "(3.4)–(3.5) depth set\nc_far = c (1 − z)²  (T1, E4)", "rank": 2, "col": 1, "kind": "equation"},
        {"id": "spec", "text": "(3.6) two spectral forms\nT2: exact rational identity", "rank": 3, "col": 0, "kind": "check"},
        {"id": "sun", "text": "Table 3.3 depths\nSun 2.123108e−6, H at a₀ α²", "rank": 3, "col": 2, "kind": "result"},
        {"id": "def", "text": "(3.7)–(3.9) integrated deficit\norders Δ₁, Δ₂, Δ₃  (V2, V3)", "rank": 4, "col": 1, "kind": "equation"},
        {"id": "tab", "text": "Table 3.4 grazing delay 123.655 μs\nT3, E1, E2: orders sum to exact", "rank": 5, "col": 1, "kind": "result"},
        {"id": "chk", "text": "35 checks, all met", "rank": 6, "col": 1, "kind": "check"}],
    "edges": [{"from": "osc", "to": "six"}, {"from": "osc", "to": "rec"}, {"from": "osc", "to": "gam"}, {"from": "six", "to": "set"},
              {"from": "rec", "to": "set"}, {"from": "gam", "to": "set"}, {"from": "set", "to": "spec"}, {"from": "set", "to": "sun"},
              {"from": "spec", "to": "def"}, {"from": "sun", "to": "def"}, {"from": "def", "to": "tab"}, {"from": "tab", "to": "chk"}]})


# ---------------------------------------------------------------- Figure 3.3: ray geometry (schematic)
def figure_3_4():
    cv = M.Canvas(820, 420, bg=S.PAPER, title="A ray of impact parameter b passing a body, with the two end radii")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "A straight path through a depth profile z = Om / r", size=13, color=ink, weight="bold")
    ox, oy, R = 170, 240, 62
    cv.circle(ox, oy, R, fill="#fff4dc", stroke=S.C["orange"], width=2)
    cv.text(ox - R - 10, oy + 4, "body", size=12, color=ink, anchor="end")
    by = oy - R
    x1, x2 = 50, 750
    cv.line(x1, by, x2, by, color=blue, width=2.4)
    cv.arrow(x2 - 80, by, x2, by, color=blue, width=2.4, head=9)
    cv.line(ox, oy, ox, by, color=ink, width=1.2, dash="4 3")
    cv.text(ox + 8, (oy + by) / 2 + 24, "b", size=14, color=ink, weight="bold")
    for (px, lab, off) in ((x1 + 30, "r1", -16), (x2 - 110, "r2", 8)):
        cv.line(ox, oy, px, by, color=ver, width=1.4)
        cv.circle(px, by, 4, fill=ver, stroke=ver)
        cv.text(px + off, by - 10, lab, size=13, color=ver, weight="bold")
    cv.line(x1 + 30, by + 26, ox, by + 26, color=S.C["grey"], width=1.2)
    cv.text((x1 + 30 + ox) / 2, by + 44, "l1 = √(r1² − b²)", size=11, color=S.C["grey"], anchor="middle")
    cv.line(ox, by + 26, x2 - 110, by + 26, color=S.C["grey"], width=1.2)
    cv.text((ox + x2 - 110) / 2, by + 44, "l2 = √(r2² − b²)", size=11, color=S.C["grey"], anchor="middle")
    cv.text(24, 340, "r² = l² + b²,   z = Om / r,   1/c_far − 1/c = (2z + 3z² + 4z³ + …) / c      (3.7)", size=12, color=ink)
    cv.text(24, 364, "Δ₁ = (2 Om / c) [ asinh(l1/b) + asinh(l2/b) ] ≈ (2 Om / c) ln(4 r1 r2 / b²)      (3.8)", size=12, color=ink)
    cv.text(24, 398, "Schematic, not to scale: the grazing case of Table 3.4 has b equal to the body's radius.", size=10.5, color=S.C["grey"])
    save(cv, "ch03_fig3.svg")


# ---------------------------------------------------------------- Impression 3.1: hop length shrinks with depth
def impression_3_1():
    W, H = 800, 480
    cv = M.Canvas(W, H, bg="#101c2c", title="A row of contacts whose hop length shrinks toward a solid body")
    cv.text(24, 34, "Near a solid body the hops are shorter and the local count runs slower", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Hop length l(1 − z): the row of spations narrows toward the body, where the depth z is largest.", size=11, color="#c9d3dd")
    cy = 250
    cv.glow(110, cy, 180, "#E69F00", 0.30)
    cv.sphere(110, cy, 82, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    x = 214
    r = 8.0
    k = 0
    pts = []
    while x < 690:
        r = 8 + 2.3 * math.sqrt(max(0.0, (x - 214))) * 0.62
        r = min(r, 34)
        cv.sphere(x + r, cy, r, light="#9db2cc", dark="#3a5578", rim="#1d3048")
        pts.append(x + r)
        x += 2 * r
    for a, b in zip(pts, pts[1:]):
        pass
    for k in range(0, len(pts) - 1, 2):
        cv.arrow(pts[k] + 6, cy - 52 - min(k, 6) * 2, pts[k + 1] - 6, cy - 52 - min(k, 6) * 2, color="#ffffff", width=1.8, head=6)
    for y in (140, 200, 260, 320, 380):
        cv.arrow(792, y, 752, y, color="#f0b94a", width=2.0, head=7)
    cv.text(24, H - 44, "The relay moves one contact per count of the local oscillator; local counts are shorter and slower where z is larger.", size=11, color="#c9d3dd")
    M.impression_tag(cv)
    save(cv, "ch03_imp1.svg")


if __name__ == "__main__":
    figure_3_4()
    impression_3_1()
