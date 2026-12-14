"""Chapter 17 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch17_build.py"""
import csv, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.dirname(HERE)
ROOT = os.path.dirname(FIG)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import sb_motifs as M  # noqa: E402
import sb_style as S  # noqa: E402


def write_csv(name, header, rows):
    with open(os.path.join(FIG, "data", name), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh); w.writerow(header)
        for r in rows: w.writerow([f"{v:.12g}" for v in r])


def write_json(name, obj):
    with open(os.path.join(FIG, "specs", name), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False); fh.write("\n")


def save(cv, name):
    with open(os.path.join(FIG, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(cv.svg())
    print("written", name)


out = open(os.path.join(ROOT, "validation", "ch17_output.txt"), encoding="utf-8-sig").read()
for tok in ("kappa = 1.414214", "kappa = 1.000000", "kappa = 0.316228", "1.181337e-06", "7.383904e-08", "4.615026e-09", "18778.8651", "1.8302"):
    assert tok in out, tok
ps = [-1, 0, 1, 2, 2.5, 2.9, 3]
write_csv("ch17_fig3.csv", ["p", "kappa_over_omega"], [(p, math.sqrt(3 - p)) for p in ps])
for p, k in ((1, 1.414214), (2, 1.0), (2.9, 0.316228), (-1, 2.0)):
    assert abs(math.sqrt(3 - p) - k) < 1e-6
write_json("ch17_fig3.json", {"csv": "figures/data/ch17_fig3.csv", "out": "figures/ch17_fig3.svg", "kind": "line", "x": "p", "series": [{"y": "kappa_over_omega", "label": "kappa/omega = sqrt(3 - p), equation (17.5)"}],
    "xlabel": "central-law exponent p", "ylabel": "radial frequency over route frequency",
    "marks": [{"x": 1, "y": math.sqrt(2), "text": "p=1: 1.414214", "offset": [10, 8]}, {"x": 2, "y": 1.0, "text": "p=2: 1.000000", "offset": [10, 8]}, {"x": 2.9, "y": math.sqrt(0.1), "text": "p=2.9: 0.316228", "offset": [-110, -26]}], "legend": "upper right"})
write_csv("ch17_fig4.csv", ["h", "rk4_error_over_delta_half"], [(0.1, 1.181337e-6), (0.05, 7.383904e-8), (0.025, 4.615026e-9)])
write_json("ch17_fig4.json", {"csv": "figures/data/ch17_fig4.csv", "out": "figures/ch17_fig4.svg", "kind": "line", "x": "h", "logx": True, "logy": True,
    "series": [{"y": "rk4_error_over_delta_half", "label": "RK4 full-state error (order 3.99989)"}],
    "xlabel": "step size h", "ylabel": "error on the isotropic oscillator", "legend": "lower right"})
write_json("ch17_fig1.json", {"out": "figures/ch17_fig1.svg", "title": "Figure 17.1 - From the hydrogen route to radial response and the three radii",
  "nodes": [
   {"id": "r", "text": "(17.1) v_H² a₀ = c² r_e\nroute, boundary, ladder", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "l", "text": "(17.2)–(17.3) circulation ladder\nv, r, T for Z, n", "rank": 1, "col": 0, "kind": "equation"},
   {"id": "e", "text": "(17.4)–(17.5) equilibrium route\nκ² = (3−p) ω²", "rank": 1, "col": 2, "kind": "equation"},
   {"id": "k", "text": "(17.6) engine pair-kernel response\nδd = (u/ω) sin ωt", "rank": 2, "col": 2, "kind": "equation"},
   {"id": "t", "text": "Table 17.1 three radii\na₀ : r_e : R_int", "rank": 2, "col": 0, "kind": "result"},
   {"id": "c", "text": "checks T1–T6 and V0–V1", "rank": 3, "col": 1, "kind": "check"}],
  "edges": [{"from": "r", "to": "l"}, {"from": "r", "to": "e"}, {"from": "e", "to": "k"}, {"from": "l", "to": "t"}, {"from": "t", "to": "c"}, {"from": "k", "to": "c"}]})


def figure_17_2():
    cv = M.Canvas(820, 300, bg=S.PAPER, title="Three radii of the hydrogen route on a logarithmic ladder")
    ink = S.INK
    cv.text(24, 28, "Three radii on a logarithmic ladder (Table 17.1)", size=13, color=ink, weight="bold")
    items = [("a₀ = 5.29×10⁻¹¹ m", "circulation route", 5.291772105e-11, S.C["blue"]),
             ("r_e = 2.82×10⁻¹⁵ m", "hydrogen c-boundary", 2.817940320e-15, S.C["vermillion"]),
             ("R_int = 1.54×10⁻¹⁵ m", "engine interaction radius", 1.539659647e-15, S.C["green"]),
             ("R_p,lock = 8.41×10⁻¹⁶ m", "proton lock boundary", 8.412356402e-16, S.C["orange"])]
    lo, hi = math.log10(5e-16), math.log10(1e-10)
    x0, x1 = 60, 770
    cv.line(x0, 150, x1, 150, color=ink, width=1.6)
    for k, (lab, role, v, col) in enumerate(items):
        x = x0 + (math.log10(v) - lo) / (hi - lo) * (x1 - x0)
        cv.circle(x, 150, 7, fill=col, stroke=col)
        dx, y = [(-20, 60), (150, 215), (20, 100), (-40, 90)][k] if False else [(0, 215), (110, 215), (105, 70), (-50, 70)][k]
        ytxt = y
        lx = x + dx
        cv.line(x, 150, lx, ytxt + (6 if ytxt < 150 else -14) + (16 if ytxt < 150 else 0), color=col, width=1.2)
        cv.text(lx, ytxt, lab, size=11.5, color=col, anchor="middle", weight="bold")
        cv.text(lx, ytxt + 16, role, size=10.5, color=ink, anchor="middle")
    cv.text(24, 270, "a₀/r_e = 18778.8651 = 1/α²;   r_e/R_int = R_int/R_p,lock = 1.8302", size=12.5, color=ink)
    save(cv, "ch17_fig2.svg")


def impression_17_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="A small solid core with a circulating route far outside its boundary")
    cv.text(24, 34, "A persistent route around a small solid core", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "The route is far wider than the core's boundary; the push arrives from outside and holds the circulation on its route.", size=11, color="#c9d3dd")
    cx, cy = 400, 300
    cv.circle(cx, cy, 190, stroke="#f0b94a", width=1.6, dash="6 6")
    cv.glow(cx, cy, 60, "#E69F00", 0.3)
    cv.sphere(cx, cy, 16, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    cv.circle(cx, cy, 34, stroke="#ffffff", width=1.6)
    th = math.radians(-35)
    ex, ey = cx + 190 * math.cos(th), cy + 190 * math.sin(th)
    cv.glow(ex, ey, 26, "#56B4E9", 0.35)
    cv.sphere(ex, ey, 9, light="#e6f4ff", dark="#4aa3d8", rim="#a7d5f2")
    cv.arrow(ex - 4, ey - 12, ex + 40, ey + 14, color="#ffffff", width=2.2, head=8)
    for k in range(14):
        a = 2 * math.pi * k / 14 + 0.2
        cv.arrow(cx + 262 * math.cos(a), cy + 205 * math.sin(a), cx + 222 * math.cos(a), cy + 177 * math.sin(a), color="#f0b94a", width=1.8, head=6)
    M.impression_tag(cv)
    save(cv, "ch17_imp1.svg")


figure_17_2()
impression_17_1()
blocks = r"""@@BEFORE ## 17.2 Equilibrium and radial response
![Impression 17.1: a small solid core with a circulating route far outside its boundary](../figures/ch17_imp1.svg)

*Impression 17.1. Artist's impression: schematic, not to scale, not data. A small solid core with its boundary ring, and a circulating form on a route far wider than the boundary; push arrows arrive from outside and hold the circulation on its route.*

![Figure 17.1: flowchart from the hydrogen route to radial response and the three radii](../figures/ch17_fig1.svg)

*Figure 17.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER Table 17.1. Engine length roles.
![Figure 17.2: the three radii on a logarithmic ladder](../figures/ch17_fig2.svg)

*Figure 17.2. Diagram of Table 17.1: the route radius $a_0$, the boundary $r_e$, the interaction radius $R_{\rm int}$ and the lock boundary $R_{p,\rm lock}$ placed on a logarithmic length axis, with the ratios $18778.8651$ and $1.8302$ of test T5.*

@@AFTER \tag{17.5}
![Figure 17.3: radial frequency of a perturbed route against the central-law exponent](../figures/ch17_fig3.svg)

*Figure 17.3. The ratio $\kappa/\omega=\sqrt{3-p}$ of (17.5) against the exponent $p$ (7 points); the executed responses of test T3 give $1.414214$ at $p=1$, $1.000000$ at $p=2$ (the route closes) and $0.316228$ at $p=2.9$. Beyond $p=3$ the radial root is imaginary and the route departs.*

@@AFTER Table 17.2. Central-route reference-model contract.
![Figure 17.4: RK4 error against step size on the isotropic oscillator](../figures/ch17_fig4.svg)

*Figure 17.4. The full-state error of RK4 on the analytic oscillator ($p=-1$) at $h=0.1,0.05,0.025$ (test T6): $1.181\times10^{-6}$, $7.384\times10^{-8}$, $4.615\times10^{-9}$, observed order $3.99989$.*
"""
open(os.path.join(HERE, "ch17_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch17_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 17 - prompt for a painterly version of Impression 17.1

Scene: a small warm-gold solid sphere at the centre of a dark navy field with a thin white ring close around it; a wide dashed golden circle far outside; a small blue-white sphere on that circle with a short white arrow along the circle; golden push arrows arriving from every direction toward the circle from outside.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, probability clouds, wave patterns, arrows pointing outward, any clock or time arrow, quarks.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
