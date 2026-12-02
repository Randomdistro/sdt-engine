"""Chapter 4 graphics: Figure 4.2 (shell sums for four kernel exponents), Figure 4.4 (scalar content of a displaced observer,
closed form (4.14) asserted against Table 4.3), Figure 4.3 (displaced-observer geometry), flowchart spec (Figure 4.1),
Impression 4.1 (equal contribution of nested shells).
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch04_build.py
Then:  python Textbook_Showcase/tools/sb_figs.py figures/specs/ch04_fig2.json figures/specs/ch04_fig4.json
       python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch04_fig1.json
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


# ---------------------------------------------------------------- Figure 4.2: shell sums sum_{d<=N} d^(2-q), eq (4.8)
Ns = [1, 2, 4, 8, 16, 32, 64, 128, 256]
rows = []
for N in Ns:
    s = {q: sum(d ** (2 - q) for d in range(1, N + 1)) for q in (0, 1, 2, 3)}
    assert s[2] == N                                            # constant per shell: total linear in N
    assert s[1] == N * (N + 1) // 2                             # N^2/2
    rows.append((N, s[0], s[1], s[2], s[3]))
assert abs(rows[-1][4] - (math.log(256) + 0.5772156649 + 1 / 512)) < 1e-4   # q = 3: harmonic sum
write_csv("ch04_fig2.csv", ["N", "q0", "q1", "q2", "q3"], rows)
write_json("ch04_fig2.json", {
    "csv": "figures/data/ch04_fig2.csv", "out": "figures/ch04_fig2.svg", "kind": "line", "x": "N", "logx": True, "logy": True,
    "series": [{"y": "q0", "label": "q = 0:  N^3/3"}, {"y": "q1", "label": "q = 1:  N^2/2"},
               {"y": "q2", "label": "q = 2:  N   (inverse square)"}, {"y": "q3", "label": "q = 3:  ln N"}],
    "xlabel": "number of shells N", "ylabel": "total content (units of the first shell)", "legend": "upper left"})

# ---------------------------------------------------------------- Figure 4.4: Phi(s)/Phi(0) = <L>/R, eq (4.14)
def exact(e):
    return 0.5 + (1 - e * e) / (2 * e) * math.atanh(e)


def lead(e):
    return 1 - e * e / 3 - e ** 4 / 15


for e, v in ((0.1, 0.996659971), (0.5, 0.911979608), (0.9, 0.655400946)):            # Table 4.3
    assert abs(exact(e) - v) < 2e-9, (e, exact(e))
rows = [(k / 100.0, exact(k / 100.0), lead(k / 100.0)) for k in range(1, 100)]
rows.append((0.999, exact(0.999), lead(0.999)))
write_csv("ch04_fig4.csv", ["eps", "exact", "two_terms"], rows)
write_json("ch04_fig4.json", {
    "csv": "figures/data/ch04_fig4.csv", "out": "figures/ch04_fig4.svg", "kind": "line", "x": "eps",
    "series": [{"y": "exact", "label": "exact (4.14)"}, {"y": "two_terms", "label": "1 - e^2/3 - e^4/15"}],
    "xlabel": "displacement over domain radius, ε = s/R", "ylabel": "scalar content Φ(s) / Φ(0)",
    "marks": [{"x": 0.5, "y": exact(0.5), "text": "ε = 0.5: 0.911980", "offset": [10, 14]},
              {"x": 0.9, "y": exact(0.9), "text": "ε = 0.9: 0.655401", "offset": [-120, 12]}],
    "legend": "lower left"})

# ---------------------------------------------------------------- flowchart: Figure 4.1
write_json("ch04_fig1.json", {
    "out": "figures/ch04_fig1.svg", "title": "Figure 4.1 - From six premises to the content received at a point",
    "nodes": [
        {"id": "p", "text": "P1–P6: contiguous spations, conserved relay,\nspherical dilution, bounded domain", "rank": 0, "col": 1, "kind": "premise"},
        {"id": "ray", "text": "(4.1)–(4.4) ray-length form\nΦ = (κε/ℓ)⟨L⟩", "rank": 1, "col": 0, "kind": "equation"},
        {"id": "sh", "text": "(4.7)–(4.8) shell counting\nProposition 4.2: only q = 2", "rank": 1, "col": 2, "kind": "equation"},
        {"id": "p1", "text": "Proposition 4.1 (T2)\nΦ = κ N ε, no net direction", "rank": 2, "col": 1, "kind": "result"},
        {"id": "fin", "text": "(4.9)–(4.11) finite-shell offsets\nM = −2.837297  (T3, E2)", "rank": 3, "col": 0, "kind": "check"},
        {"id": "dis", "text": "(4.12)–(4.15) displaced observer\nF = −(κε/ℓ)(s/3)ŝ", "rank": 3, "col": 2, "kind": "equation"},
        {"id": "fid", "text": "(4.17)–(4.18) fidelity\nδ ≤ 3.4e−64 per pass  (T5)", "rank": 4, "col": 0, "kind": "equation"},
        {"id": "grad", "text": "(4.16) |∇P| = P_conv / 3R\nthe input of Chapters 9–12", "rank": 4, "col": 2, "kind": "result"},
        {"id": "chk", "text": "23 checks, all met", "rank": 5, "col": 1, "kind": "check"}],
    "edges": [{"from": "p", "to": "ray"}, {"from": "p", "to": "sh"}, {"from": "ray", "to": "p1"}, {"from": "sh", "to": "p1"},
              {"from": "p1", "to": "fin"}, {"from": "p1", "to": "dis"}, {"from": "fin", "to": "fid"}, {"from": "dis", "to": "grad"},
              {"from": "fid", "to": "chk"}, {"from": "grad", "to": "chk"}]})


# ---------------------------------------------------------------- Figure 4.3: displaced observer geometry
def figure_4_4():
    cv = M.Canvas(820, 400, bg=S.PAPER, title="A displaced observer in a ball: long rays on one side, short rays on the other")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "Rays from an observer displaced by s from the centre of a ball of radius R", size=13, color=ink, weight="bold")
    cx, cy, R, s = 300, 215, 150, 70
    ox, oy = cx + s, cy
    cv.circle(cx, cy, R, fill="#f3f5f7", stroke=S.C["grey"], width=1.6)
    cv.circle(cx, cy, 4, fill=ink, stroke=ink)
    cv.text(cx - 6, cy + 20, "centre", size=11, color=ink, anchor="end")
    cv.circle(ox, oy, 6, fill=S.C["orange"], stroke=ink, width=1.2)
    cv.text(ox + 4, oy + 22, "observer", size=11, color=ink)
    cv.line(cx, cy + 40, ox, oy + 40, color=ink, width=1.2)
    cv.text((cx + ox) / 2, cy + 56, "s", size=13, color=ink, anchor="middle", weight="bold")
    # short ray (theta = 0): outward along +x ; long ray (theta = pi): through the centre
    cv.line(ox, oy, cx + R, cy, color=blue, width=2.4)
    cv.text((ox + cx + R) / 2, cy - 12, "L = R − s", size=12, color=blue, anchor="middle", weight="bold")
    cv.line(ox, oy, cx - R, cy, color=ver, width=2.4)
    cv.text(cx - 64, cy - 12, "L = R + s", size=12, color=ver, anchor="middle", weight="bold")
    # general ray at angle theta from the +x axis
    th = math.radians(125)
    dx, dy = math.cos(th), -math.sin(th)
    a, b, c = 1.0, 2 * (dx * (ox - cx) + dy * (oy - cy)), (ox - cx) ** 2 + (oy - cy) ** 2 - R * R
    t = (-b + math.sqrt(b * b - 4 * a * c)) / 2
    cv.line(ox, oy, ox + t * dx, oy + t * dy, color=S.C["green"], width=1.8, dash="5 3")
    cv.text(ox + t * dx * 0.55 + 8, oy + t * dy * 0.55 - 4, "L(θ)", size=12, color=S.C["green"])
    # net push toward the centre
    cv.arrow(ox + 40, oy + 112, cx + 50, oy + 112, color=S.C["orange"], width=3.0, head=11)
    cv.text((ox + cx) / 2 + 18, oy + 130, "net push toward the centre", size=11, color=S.C["orange"], anchor="middle", weight="bold")
    cv.text(560, 120, "L(θ) = −s cos θ + √(R² − s² sin² θ)      (4.12)", size=12, color=ink)
    cv.text(560, 150, "⟨L cos θ⟩ = −s/3  ⇒  F = −(κε/ℓ)(s/3) ŝ      (4.13)", size=12, color=ink)
    cv.text(560, 180, "⟨L⟩/R = 1/2 + (1 − ε²)/(2ε) atanh ε      (4.14)", size=12, color=ink)
    cv.text(560, 230, "The side with the longer rays delivers more:", size=12, color=S.C["grey"])
    cv.text(560, 250, "the net direction points to the centre.", size=12, color=S.C["grey"])
    cv.text(24, 384, "Schematic, not to scale: θ is measured from ŝ, the direction from the centre to the observer.", size=10.5, color=S.C["grey"])
    save(cv, "ch04_fig3.svg")


# ---------------------------------------------------------------- Impression 4.1: nested shells with equal contribution
def impression_4_1():
    W, H = 800, 560
    cv = M.Canvas(W, H, bg="#101c2c", title="Nested shells around a solid centre: more spations in the outer shells, each pushing less")
    cv.text(24, 34, "Every shell contributes the same push to the centre", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Shell d holds spations in proportion to d², each delivering in proportion to 1/d²: dots grow in number, arrows thin.", size=11, color="#c9d3dd")
    cx, cy = 400, 310
    cv.glow(cx, cy, 120, "#E69F00", 0.35)
    for k in range(1, 6):
        cv.circle(cx, cy, 44 * k, stroke="#3a5578", width=1.0, opacity=0.9)
    cv.sphere(cx, cy, 22, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    for k in range(1, 6):
        n = 4 * k * k
        rr = 44 * k
        w = 0.7 + 2.6 / (k * k) ** 0.8
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * (k % 2)) / n
            x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
            cv.circle(x, y, 2.6, fill="#9db2cc", stroke="#9db2cc", width=0.5)
            if k <= 2 or i % (k - 1) == 0:
                cv.arrow(x, y, cx + (rr - 17) * math.cos(a), cy + (rr - 17) * math.sin(a), color="#f0b94a", width=w, head=5.5)
    M.impression_tag(cv)
    save(cv, "ch04_imp1.svg")


if __name__ == "__main__":
    figure_4_4()
    impression_4_1()
