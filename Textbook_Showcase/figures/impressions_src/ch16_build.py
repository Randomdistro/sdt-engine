"""Chapter 16 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch16_build.py"""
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


out = open(os.path.join(ROOT, "validation", "ch16_output.txt"), encoding="utf-8-sig").read()
for tok in ("1.515e-02", "7.652e-03", "3.846e-03", "1.928e-03", "1.338e-01", "6.192e-02", "2.987e-02", "1.468e-02", "2.653e-04", "6.634e-05", "1.659e-05"):
    assert tok in out, tok
eps = [0.1, 0.05, 0.025, 0.0125]
e05 = [1.515e-2, 7.652e-3, 3.846e-3, 1.928e-3]
e20 = [1.338e-1, 6.192e-2, 2.987e-2, 1.468e-2]
write_csv("ch16_fig3.csv", ["eps", "k_0p5", "k_2p0"], list(zip(eps, e05, e20)))
write_json("ch16_fig3.json", {"csv": "figures/data/ch16_fig3.csv", "out": "figures/ch16_fig3.svg", "kind": "line", "x": "eps", "logx": True, "logy": True,
    "series": [{"y": "k_0p5", "label": "k = 0.5 (orders 0.985-0.996)"}, {"y": "k_2p0", "label": "k = 2.0 (orders 1.025-1.112)"}],
    "xlabel": "hop spacing epsilon", "ylabel": "error of the discrete root", "legend": "lower right"})
n = [64, 128, 256]
exp = [2.653e-4, 6.634e-5, 1.659e-5]
write_csv("ch16_fig4.csv", ["points", "expanded_form_drift", "flux_form_drift_floor"], [(a, b, 2.217e-16) for a, b in zip(n, exp)])
write_json("ch16_fig4.json", {"csv": "figures/data/ch16_fig4.csv", "out": "figures/ch16_fig4.svg", "kind": "line", "x": "points", "logx": True, "logy": True,
    "series": [{"y": "expanded_form_drift", "label": "expanded form (order 2.000)"}, {"y": "flux_form_drift_floor", "label": "flux form (round-off, 2.2e-16)"}],
    "xlabel": "grid points", "ylabel": "relative drift of the sum", "legend": "center right"})
write_json("ch16_fig1.json", {"out": "figures/ch16_fig1.svg", "title": "Figure 16.1 - From exact ring invariants to the telegraph limit and scheme conservation",
  "nodes": [
   {"id": "r", "text": "(16.1) exact ring ledger\ncontent kept, P decays (1−2s)^m", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "u", "text": "(16.2) two-field recurrence\nu = R+L, j = R−L", "rank": 1, "col": 1, "kind": "equation"},
   {"id": "t", "text": "(16.3)–(16.5) telegraph limit\nD = 1/(2γ)", "rank": 2, "col": 0, "kind": "equation"},
   {"id": "s", "text": "16.4 flux form telescopes\nexpanded form drifts", "rank": 2, "col": 2, "kind": "equation"},
   {"id": "c", "text": "Tables 16.1–16.2 first and second order", "rank": 3, "col": 1, "kind": "result"},
   {"id": "k", "text": "39 checks, all met", "rank": 4, "col": 1, "kind": "check"}],
  "edges": [{"from": "r", "to": "u"}, {"from": "u", "to": "t"}, {"from": "u", "to": "s"}, {"from": "t", "to": "c"}, {"from": "s", "to": "c"}, {"from": "c", "to": "k"}]})


def figure_16_2():
    cv = M.Canvas(820, 330, bg=S.PAPER, title="A ring of cells with right and left movers and a reversal fraction s")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "Ring ledger (16.1): reversal moves content between R and L, never out of the cell", size=13, color=ink, weight="bold")
    for i in range(5):
        x = 80 + i * 140
        cv.add(f'<rect x="{x}" y="100" width="110" height="90" rx="8" fill="#fff4dc" stroke="{S.C["orange"]}" stroke-width="2"/>')
        cv.text(x + 55, 92, f"cell {i-2:+d}" if i != 2 else "cell 0", size=11.5, color=ink, anchor="middle")
        cv.arrow(x + 12, 128, x + 98, 128, color=blue, width=3, head=9); cv.text(x + 55, 120, "R", size=11, color=blue, anchor="middle", weight="bold")
        cv.arrow(x + 98, 166, x + 12, 166, color=ver, width=3, head=9); cv.text(x + 55, 184, "L", size=11, color=ver, anchor="middle", weight="bold")
    cv.arrow(335, 205, 335, 135, color=S.C["green"], width=2.2, head=8); cv.text(350, 222, "fraction s of R reverses to L, s of L to R", size=11.5, color=ink)
    cv.text(24, 270, "u = R + L is unchanged by reversal;  j = R − L is multiplied by ρ = 1 − 2s each count", size=12.5, color=ink)
    cv.text(24, 300, "P(m) = (1 − 2s)^m P(0):  the difference goes to the reversing agent as recoil", size=12.5, color=ink)
    save(cv, "ch16_fig2.svg")


def impression_16_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="A ring of solid cells passing content around while the directional part fades")
    cv.text(24, 34, "A ring of solid cells: total content is kept while its direction fades", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Each cell passes its content on; a fraction reverses at every count, so the directional part decays and the spread becomes diffusive.", size=11, color="#c9d3dd")
    cx, cy, R = 400, 300, 170
    N = 16
    for i in range(N):
        th = 2 * math.pi * i / N
        x, y = cx + R * math.cos(th), cy + R * math.sin(th)
        cv.glow(x, y, 30, "#E69F00", 0.22)
        cv.sphere(x, y, 17, light="#fff3cc", dark="#e0a030", rim="#f0c060")
        a = th + math.pi / 2
        L = 34 * math.exp(-i / 10.0)
        cv.arrow(x - L * math.cos(a), y - L * math.sin(a), x + L * math.cos(a), y + L * math.sin(a), color="#f0b94a", width=2.4, head=7)
    M.impression_tag(cv)
    save(cv, "ch16_imp1.svg")


figure_16_2()
impression_16_1()
blocks = r"""@@BEFORE ## 16.2 Exact ring ledger
![Impression 16.1: a ring of solid cells passing content around while the directional part fades](../figures/ch16_imp1.svg)

*Impression 16.1. Artist's impression: schematic, not to scale, not data. Sixteen solid cells on a ring pass content around; the arrow on each cell, which stands for its directional content, shortens around the ring as reversals act, while the total is kept.*

![Figure 16.1: flowchart from exact ring invariants through the telegraph limit to scheme conservation](../figures/ch16_fig1.svg)

*Figure 16.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER \tag{16.1}
![Figure 16.2: a ring of cells with right and left movers and a reversal fraction](../figures/ch16_fig2.svg)

*Figure 16.2. Diagram of the ring ledger. Each cell holds a right-moving part $R$ and a left-moving part $L$; a fraction $s$ of each reverses per count. The sum $u=R+L$ is unchanged and the difference $j=R-L$ is multiplied by $\rho=1-2s$, which gives (16.1).*

@@AFTER Table 16.1. Fourier convergence of the discrete chain to the telegraph relation.
![Figure 16.3: error of the discrete root against hop spacing for two wavenumbers](../figures/ch16_fig3.svg)

*Figure 16.3. The errors of Table 16.1 against hop spacing on logarithmic axes (4 points per wavenumber, from test T2 of the output of record). Both fall with slope near $+1$, the first-order scaling limit of (16.3).*

@@AFTER Table 16.2. Conservation under flux and expanded schemes.
![Figure 16.4: relative drift of the sum for flux and expanded schemes against grid points](../figures/ch16_fig4.svg)

*Figure 16.4. The drifts of Table 16.2 against the number of grid points on logarithmic axes (3 points, from test T4). The expanded form falls with slope $-2$; the flux form sits at the round-off floor $2.2\times10^{-16}$.*
"""
open(os.path.join(HERE, "ch16_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch16_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 16 - prompt for a painterly version of Impression 16.1

Scene: sixteen warm-gold solid spheres evenly spaced on a ring over a dark navy ground, each with a soft glow and a short golden arrow along the ring; the arrows are long on one side of the ring and shorten steadily around it.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, wave patterns, arrows leaving the ring, orbit paths, any clock or time arrow, quarks.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
