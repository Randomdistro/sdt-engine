"""Chapter 9 graphics: Figure 9.2 (anisotropy of a displaced target, closed form (9.7) asserted against Table 9.1), Figure 9.3
(sphere in a beam, diagram), Figure 9.4 (plate and sphere coefficients against the albedo), flowchart spec (Figure 9.1),
Impression 9.1 (absorbing and specular plates in an isotropic arrival).
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch09_build.py
Then:  python Textbook_Showcase/tools/sb_figs.py figures/specs/ch09_fig2.json figures/specs/ch09_fig4.json
       python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch09_fig1.json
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


# ---------------------------------------------------------------- Figure 9.2: (Pi_par - Pi_perp)/Phi against s/R, eq (9.7)
def pi_par(e):
    return (1 + e * e) / (8 * e * e) - (1 - e * e) ** 2 / (8 * e ** 3) * math.atanh(e)


def phi(e):
    return 0.5 + (1 - e * e) / (2 * e) * math.atanh(e)


for e, par, perp, ph in ((0.1, 0.332665711, 0.331997130, 0.996659971), (0.5, 0.316015294, 0.297982157, 0.911979608),
                         (0.9, 0.270207969, 0.192596488, 0.655400946)):                       # Table 9.1
    assert abs(pi_par(e) - par) < 2e-9 and abs(0.5 * (phi(e) - pi_par(e)) - perp) < 2e-9 and abs(phi(e) - ph) < 2e-9, e
rows = []
for k in range(2, 100):
    e = k / 100.0
    pp = pi_par(e)
    pe = 0.5 * (phi(e) - pp)
    rows.append((e, (pp - pe) / phi(e), e * e / 15.0, 0.25))
assert abs(rows[8][1] - 0.000671) > 0 and abs(rows[8][1] - 0.000671) < 1e-5     # s/R = 0.10 (row index 8): Table 9.1
write_csv("ch09_fig2.csv", ["eps", "exact", "leading_s2_over_15R2", "edge_limit"], rows)
write_json("ch09_fig2.json", {
    "csv": "figures/data/ch09_fig2.csv", "out": "figures/ch09_fig2.svg", "kind": "line", "x": "eps",
    "series": [{"y": "exact", "label": "(Pi_par - Pi_perp) / Phi, exact (9.7)"}, {"y": "leading_s2_over_15R2", "label": "leading term s^2 / 15R^2"}],
    "xlabel": "displacement over domain radius, s/R", "ylabel": "anisotropy of the stress",
    "marks": [{"x": 0.5, "y": 0.019774, "text": "s/R = 0.5: 0.019774", "offset": [-130, 26]}, {"x": 0.9, "y": 0.118418, "text": "s/R = 0.9: 0.118418", "offset": [-130, 16]}],
    "legend": "upper left"})

# ---------------------------------------------------------------- Figure 9.4: plate and sphere coefficients against the albedo
rows = []
for k in range(0, 21):
    rho = k / 20.0
    rows.append((rho, 1 + rho, 1 + 4 * rho / 9))
for rho, v in ((0.25, 1.1111111111), (0.5, 1.2222222222), (1.0, 1.4444444444)):         # test T4
    assert abs(1 + 4 * rho / 9 - v) < 1e-9
write_csv("ch09_fig4.csv", ["albedo", "plate_over_absorbing", "sphere_over_absorbing"], rows)
write_json("ch09_fig4.json", {
    "csv": "figures/data/ch09_fig4.csv", "out": "figures/ch09_fig4.svg", "kind": "line", "x": "albedo",
    "series": [{"y": "plate_over_absorbing", "label": "plate normal traction: 1 + rho"}, {"y": "sphere_over_absorbing", "label": "sphere force: 1 + 4 rho / 9"}],
    "xlabel": "albedo rho of a diffusely re-emitting surface", "ylabel": "response relative to the absorbing surface",
    "marks": [{"x": 1.0, "y": 1 + 4 / 9, "text": "rho = 1: 1.444444 (executed T4)", "offset": [-150, -46]}, {"x": 1.0, "y": 2.0, "text": "rho = 1: 2 (the specular plate)", "offset": [-170, -4]}],
    "legend": "upper left"})

# ---------------------------------------------------------------- flowchart: Figure 9.1
write_json("ch09_fig1.json", {
    "out": "figures/ch09_fig1.svg", "title": "Figure 9.1 - From the arrival of content to the force that a shadow removes",
    "nodes": [
        {"id": "dist", "text": "(9.1)–(9.4) directional distribution\nM₁ = 0, Π = (Φ/3) δ", "rank": 0, "col": 1, "kind": "premise"},
        {"id": "tr", "text": "(9.5)–(9.6) tractions of a plane\nProposition 9.1  (T1, T2)", "rank": 1, "col": 0, "kind": "equation"},
        {"id": "dis", "text": "(9.7)–(9.8) displaced target\nProposition 9.2  (T3, E1)", "rank": 1, "col": 2, "kind": "equation"},
        {"id": "sph", "text": "Proposition 9.3: sphere in a beam\nq_b σ (1 + 4ρ/9)  (T4)", "rank": 2, "col": 0, "kind": "result"},
        {"id": "sh", "text": "(9.9)–(9.10) the force a shadow removes\nF = (π/4) U R₁² R₂² / r²", "rank": 2, "col": 2, "kind": "result"},
        {"id": "cas", "text": "(9.11)–(9.12) displacement cascade\nTable 9.3: t(r) = V / 4π r²", "rank": 3, "col": 1, "kind": "equation"},
        {"id": "em", "text": "emitting boundaries and the\noperator-level account", "rank": 4, "col": 1, "kind": "equation"},
        {"id": "chk", "text": "81 checks, all met", "rank": 5, "col": 1, "kind": "check"}],
    "edges": [{"from": "dist", "to": "tr"}, {"from": "dist", "to": "dis"}, {"from": "tr", "to": "sph"}, {"from": "dis", "to": "sh"},
              {"from": "sph", "to": "cas"}, {"from": "sh", "to": "cas"}, {"from": "cas", "to": "em"}, {"from": "em", "to": "chk"}]})


# ---------------------------------------------------------------- Figure 9.3: a sphere in a beam
def figure_9_3():
    cv = M.Canvas(820, 400, bg=S.PAPER, title="A sphere in a parallel beam: the lit hemisphere and a surface element")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "A sphere of radius a in a parallel beam of momentum flux q_b", size=13, color=ink, weight="bold")
    cx, cy, R = 300, 250, 105
    cv.add(f'<path d="M{cx - R},{cy} A{R},{R} 0 0 1 {cx + R},{cy} Z" fill="#fff4dc" stroke="none"/>')
    cv.circle(cx, cy, R, stroke=S.C["orange"], width=2.2)
    cv.line(cx - R, cy, cx + R, cy, color=S.C["grey"], width=1.0, dash="4 3")
    for k in range(-5, 6):
        x = cx + k * 19
        yb = cy - math.sqrt(max(0.0, R * R - (k * 19) ** 2))
        cv.arrow(x, 62, x, yb - 3, color=S.C["orange"], width=1.8, head=7)
    cv.text(cx - R - 12, 80, "beam, along −z", size=11, color=S.C["orange"], anchor="end")
    th = math.radians(40)
    px, py = cx + R * math.sin(th), cy - R * math.cos(th)
    cv.arrow(px, py, px + 52 * math.sin(th), py - 52 * math.cos(th), color=blue, width=2.4, head=9)
    cv.text(px + 58 * math.sin(th) + 4, py - 58 * math.cos(th), "m", size=14, color=blue, weight="bold")
    cv.circle(px, py, 3.5, fill=ink, stroke=ink)
    cv.text(cx, cy + 22, "unlit hemisphere", size=11, color=S.C["grey"], anchor="middle")
    cv.text(cx - 40, cy - 30, "lit: μ = m·ẑ > 0", size=11, color=ink)
    cv.text(560, 130, "element: presents the area μ dA to the beam", size=12, color=ink)
    cv.text(560, 170, "absorbing:   F = q_b π a² = q_b σ", size=12, color=ink)
    cv.text(560, 196, "specular:     F = q_b σ, transverse parts cancel", size=12, color=ink)
    cv.text(560, 222, "diffuse, albedo ρ:   F = q_b σ (1 + 4ρ/9)", size=12, color=ver, weight="bold")
    cv.text(560, 262, "A flat plate would give the coefficient 2ρ/3", size=11.5, color=S.C["grey"])
    cv.text(560, 280, "in place of 4ρ/9 (Proposition 9.3).", size=11.5, color=S.C["grey"])
    cv.text(24, 386, "Schematic, not to scale.", size=10.5, color=S.C["grey"])
    save(cv, "ch09_fig3.svg")


# ---------------------------------------------------------------- Impression 9.1: absorbing and specular plates
def impression_9_1():
    W, H = 800, 520
    cv = M.Canvas(W, H, bg="#101c2c", title="Two solid plates in an isotropic arrival: the specular plate receives twice the push of the absorbing one")
    cv.text(24, 34, "Same arrival, two responses: a surface that reverses the normal part receives twice the push", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Arrivals reach each plate from every direction of the hemisphere above it.", size=11, color="#c9d3dd")
    for cx, label, wd, col in ((210, "absorbing plate: U/6", 6, "#f0b94a"), (590, "specular plate: U/3 = tr Π / 3", 12, "#56B4E9")):
        cv.add(f'<rect x="{cx - 120}" y="400" width="240" height="30" rx="6" fill="#4a6688" stroke="#1d3048" stroke-width="1.4"/>')
        for k in range(-7, 8):
            a = math.radians(k * 11)
            ex, ey = cx + 20 * k * 0.35, 398
            sx, sy = ex - 230 * math.sin(a) * 0.9, ey - 230 * math.cos(a) * 0.9
            cv.arrow(sx, sy, ex, ey, color="#f0b94a", width=1.4, head=6)
        cv.arrow(cx, 300, cx, 392, color=col, width=wd, head=16)
        cv.text(cx, 458, label, size=13, color=col, anchor="middle", weight="bold")
    M.impression_tag(cv)
    save(cv, "ch09_imp1.svg")


if __name__ == "__main__":
    figure_9_3()
    impression_9_1()
