"""Chapter 15 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch15_build.py"""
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


out = open(os.path.join(ROOT, "validation", "ch15_output.txt"), encoding="utf-8-sig").read()
vv = [7.196e-4, 1.801e-4, 4.503e-5]
rk = [6.572e-8, 4.606e-9, 3.041e-10]
for tok in ("7.196e-04", "1.801e-04", "4.503e-05", "6.572e-08", "4.606e-09", "3.041e-10"):          # Table 15.1 values are in the output
    assert tok in out, tok
write_csv("ch15_fig3.csv", ["steps_per_period", "velocity_verlet", "rk4"], list(zip([400, 800, 1600], vv, rk)))
write_json("ch15_fig3.json", {"csv": "figures/data/ch15_fig3.csv", "out": "figures/ch15_fig3.svg", "kind": "line", "x": "steps_per_period", "logx": True, "logy": True,
    "series": [{"y": "velocity_verlet", "label": "velocity-Verlet (order 1.999, 2.000)"}, {"y": "rk4", "label": "RK4 (order 3.835, 3.921)"}],
    "xlabel": "steps per period", "ylabel": "max relative energy deviation", "legend": "lower left"})
rows = [(e, e / 3) for e in [k / 20 for k in range(0, 21)]]
for e, v in ((0.5, 0.166667), (1.0, 0.333333), (0.001, 3.33333e-4)):
    assert abs(e / 3 - v) < 1e-6
write_csv("ch15_fig4.csv", ["epsilon", "momentum_flux_over_L_over_c"], rows)
write_json("ch15_fig4.json", {"csv": "figures/data/ch15_fig4.csv", "out": "figures/ch15_fig4.svg", "kind": "line", "x": "epsilon",
    "series": [{"y": "momentum_flux_over_L_over_c", "label": "epsilon / 3, equation (15.7)"}],
    "xlabel": "dipole strength epsilon of the intensity 1 + epsilon mu", "ylabel": "momentum flux over L / c",
    "marks": [{"x": 0.5, "y": 1 / 6, "text": "0.5: 0.166667", "offset": [10, -22]}, {"x": 1.0, "y": 1 / 3, "text": "1: 0.333333", "offset": [-90, -24]}], "legend": "upper left"})
write_json("ch15_fig1.json", {"out": "figures/ch15_fig1.svg", "title": "Figure 15.1 - From a regional balance to the invariants of a body and the flux of an emitter",
  "nodes": [
   {"id": "b", "text": "(15.1) balance for a region\nΔQ = F_in − F_out + S", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "l", "text": "(15.2)–(15.3) regional ledger\nrecoil = Σ 2s(R − L)", "rank": 1, "col": 0, "kind": "equation"},
   {"id": "p", "text": "(15.4)–(15.6) pair kernel\nP, L, E closed; weights ϖ", "rank": 1, "col": 2, "kind": "equation"},
   {"id": "s", "text": "Table 15.1 step order\nVerlet 2, RK4 ≈ 4", "rank": 2, "col": 2, "kind": "check"},
   {"id": "f", "text": "15.4 finite-body contact boundary", "rank": 2, "col": 0, "kind": "equation"},
   {"id": "e", "text": "(15.7) emitter momentum flux\nε/3 in units of L/c", "rank": 3, "col": 1, "kind": "result"},
   {"id": "k", "text": "22 checks, all met", "rank": 4, "col": 1, "kind": "check"}],
  "edges": [{"from": "b", "to": "l"}, {"from": "b", "to": "p"}, {"from": "l", "to": "f"}, {"from": "p", "to": "s"}, {"from": "f", "to": "e"}, {"from": "s", "to": "e"}, {"from": "e", "to": "k"}]})


def figure_15_2():
    cv = M.Canvas(820, 360, bg=S.PAPER, title="A region with interface fluxes, a source and the recoil of reversals")
    ink, blue, ver, gr = S.INK, S.C["blue"], S.C["vermillion"], S.C["green"]
    cv.text(24, 28, "Regional ledger for content and momentum (15.1)–(15.3)", size=13, color=ink, weight="bold")
    cv.add(f'<rect x="270" y="90" width="280" height="170" rx="10" fill="#fff4dc" stroke="{S.C["orange"]}" stroke-width="2"/>')
    cv.text(410, 178, "region V", size=15, color=ink, anchor="middle", weight="bold")
    cv.text(410, 200, "content Q_V, momentum P_V", size=11.5, color=ink, anchor="middle")
    cv.arrow(130, 175, 266, 175, color=blue, width=3.4, head=11); cv.text(130, 160, "F_in", size=13, color=blue, weight="bold")
    cv.arrow(554, 175, 690, 175, color=ver, width=3.4, head=11); cv.text(640, 160, "F_out", size=13, color=ver, weight="bold")
    cv.arrow(410, 52, 410, 86, color=gr, width=3.0, head=10); cv.text(424, 70, "source S_V", size=12.5, color=gr, weight="bold")
    cv.text(410, 300, "recoil_V = Σ over cells in V of 2s (R_i − L_i):  the momentum given to the medium by reversals", size=12, color=ink, anchor="middle")
    cv.text(24, 340, "Q_V(m+1) − Q_V(m) = F_in − F_out + S_V          ΔP_V + recoil_V = F_in^(P) − F_out^(P)", size=12.5, color=ink)
    save(cv, "ch15_fig2.svg")


def impression_15_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="Two solid forms of unequal weight, with the push arriving on their outer sides")
    cv.text(24, 34, "Two forms of unequal weight share a balance: what one gains the other gives", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Fewer arrivals reach the facing sides, so each form is pushed toward the other; the weighted centre is the ring.", size=11, color="#c9d3dd")
    a, b = (250, 300, 44), (520, 300, 76)
    for x, y, r in (a, b):
        cv.glow(x, y, r * 2.2, "#E69F00", 0.22)
        cv.sphere(x, y, r, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    cx = (a[0] * 1 + b[0] * 3) / 4
    cv.circle(cx, 300, 9, stroke="#ffffff", width=2.0)
    for k in range(10):
        th = math.radians(-70 + k * 15)
        cv.arrow(a[0] - 200 * math.cos(th) - 20, 300 - 200 * math.sin(th), a[0] - 70 * math.cos(th), 300 - 70 * math.sin(th), color="#f0b94a", width=2.0, head=7)
        cv.arrow(b[0] + 220 * math.cos(th), 300 - 220 * math.sin(th), b[0] + 110 * math.cos(th), 300 - 110 * math.sin(th), color="#f0b94a", width=2.0, head=7)
    for x in (340, 380, 420):
        cv.arrow(x + 12, 300, x - 12, 300, color="#f0b94a", width=1.0, head=5)
    M.impression_tag(cv)
    save(cv, "ch15_imp1.svg")


figure_15_2()
impression_15_1()
blocks = r"""@@BEFORE ## 15.2 Reference-model regional ledger
![Impression 15.1: two solid forms of unequal weight with the push arriving on their outer sides](../figures/ch15_imp1.svg)

*Impression 15.1. Artist's impression: schematic, not to scale, not data. Two solid forms of unequal weight, with their weighted centre marked by the ring. Fewer arrivals reach the facing sides than the outer sides, so each form is pushed toward the other.*

![Figure 15.1: flowchart from a regional balance to the invariants of a body and the flux of an emitter](../figures/ch15_fig1.svg)

*Figure 15.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER \tag{15.3}
![Figure 15.2: a region with interface fluxes, a source and the recoil of reversals](../figures/ch15_fig2.svg)

*Figure 15.2. Diagram of the regional ledger (15.1)–(15.3): content and momentum enter and leave a region through its interface, a source adds content, and the reversals inside the region give the medium the recoil of (15.2).*

@@AFTER Table 15.1. Energy deviation in the synthetic eccentric-pair fixture.
![Figure 15.3: maximum energy deviation against steps per period for velocity-Verlet and RK4](../figures/ch15_fig3.svg)

*Figure 15.3. The maximum relative energy deviation of Table 15.1 against the number of steps per period on logarithmic axes (3 points per method, from the output of record). Velocity-Verlet falls with slope $-2$ (observed orders $1.999$, $2.000$) and RK4 with slope near $-4$ ($3.835$, $3.921$).*

@@AFTER \tag{15.7}
![Figure 15.4: momentum flux of a dipole emitter against its strength](../figures/ch15_fig4.svg)

*Figure 15.4. The emitted momentum flux $\dot P/(\mathcal L/c)=\varepsilon/3$ of (15.7) against the dipole strength $\varepsilon$ of the intensity $1+\varepsilon\mu$ (21 points); the synthetic patterns $\varepsilon=0.001,0.5,1$ give $3.33333\times10^{-4}$, $0.166667$ and $0.333333$.*
"""
open(os.path.join(HERE, "ch15_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch15_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 15 - prompt for a painterly version of Impression 15.1

Scene: two warm-gold solid spheres on a dark navy ground, a small one on the left and a larger one on the right, with a small white ring marking their weighted centre nearer the larger one. Golden push arrows arrive on the outer sides of both spheres in fans; only a few thin arrows sit in the gap between them, pointing left.
Style lock: flat, graphic, high-contrast, soft glow around each sphere, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, wave patterns, arrows pointing away from the spheres, orbit paths, any clock or time arrow, quarks.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
