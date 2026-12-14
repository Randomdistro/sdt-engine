"""Chapter 14 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch14_build.py"""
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


# Figure 14.3: group velocity (14.5)
def vg(s, k):
    return 1 / math.sqrt(1 - (s / ((1 - s) * math.sin(k))) ** 2)


assert abs(vg(0.1, math.pi / 2) - 1.006231) < 1e-6 and abs(vg(0.1, 0.6) - 1.019943) < 1e-6        # output of record, T3
kc3 = math.asin(0.3 / 0.7)
rows = []
for i in range(0, 121):
    k = kc3 + 0.004 + (math.pi - 2 * kc3 - 0.008) * i / 120
    rows.append((k, vg(0.1, k), vg(0.3, k)))
write_csv("ch14_fig3.csv", ["kappa", "s_0p1", "s_0p3"], rows)
write_json("ch14_fig3.json", {"csv": "figures/data/ch14_fig3.csv", "out": "figures/ch14_fig3.svg", "kind": "line", "x": "kappa", "ylim": [0.95, 4.0],
    "series": [{"y": "s_0p1", "label": "s = 0.1"}, {"y": "s_0p3", "label": "s = 0.3"}],
    "xlabel": "wavenumber kappa (rad per cell), inside the propagating band of both", "ylabel": "group velocity v_g (cells per count)",
    "marks": [{"x": math.pi / 2, "y": vg(0.1, math.pi / 2), "text": "s = 0.1, kappa = pi/2: 1.006231", "offset": [-60, 40]}], "legend": "upper center"})


# Figure 14.4: sigma^2(m)/(2m) -> D, (14.7)
def sig2(s, m):
    r = 1 - 2 * s
    return m * (1 + r) / (1 - r) - 2 * r * (1 - r ** m) / (1 - r) ** 2


for s, v in ((0.1, 8960.0), (0.3, 2331.111111), (0.5, 1000.0)):
    assert abs(sig2(s, 1000) - v) < 1e-5
ms = [1, 2, 3, 5, 8, 12, 20, 30, 50, 80, 120, 200, 300, 500, 800, 1000]
write_csv("ch14_fig4.csv", ["m", "s_0p1", "s_0p3", "s_0p5"], [(m, sig2(0.1, m) / (2 * m), sig2(0.3, m) / (2 * m), sig2(0.5, m) / (2 * m)) for m in ms])
write_json("ch14_fig4.json", {"csv": "figures/data/ch14_fig4.csv", "out": "figures/ch14_fig4.svg", "kind": "line", "x": "m", "logx": True,
    "series": [{"y": "s_0p1", "label": "s = 0.1 (D = 4.5)"}, {"y": "s_0p3", "label": "s = 0.3 (D = 1.166667)"}, {"y": "s_0p5", "label": "s = 0.5 (D = 0.5)"}],
    "xlabel": "number of counts m", "ylabel": "sigma^2(m) / (2m)", "legend": "center right"})

write_json("ch14_fig1.json", {"out": "figures/ch14_fig1.svg", "title": "Figure 14.1 - From a two-stream contact update to waves, diffusion and transfer",
  "nodes": [
   {"id": "u", "text": "(14.1) two-stream update\nreversal fraction s", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "f", "text": "(14.2)–(14.5) Fourier modes\nband edge sin κ_c = s/(1−s), v_g", "rank": 1, "col": 0, "kind": "equation"},
   {"id": "d", "text": "(14.6)–(14.7) diffusion D = (1−s)/2s\nautocorrelation route", "rank": 1, "col": 2, "kind": "equation"},
   {"id": "r", "text": "(14.8) ray response in a gradient\ndt/ds = ∇⊥ ln n", "rank": 2, "col": 0, "kind": "equation"},
   {"id": "a", "text": "(14.9)–(14.10) acoustic branch\nc_s/c = 1/√(3(1+R_load))", "rank": 2, "col": 2, "kind": "equation"},
   {"id": "t", "text": "(14.11) directional transfer\nI_out = I_in e^(−τ/μ) + S(1 − e^(−τ/μ))", "rank": 3, "col": 1, "kind": "result"},
   {"id": "k", "text": "50 checks, all met", "rank": 4, "col": 1, "kind": "check"}],
  "edges": [{"from": "u", "to": "f"}, {"from": "u", "to": "d"}, {"from": "f", "to": "r"}, {"from": "d", "to": "a"}, {"from": "r", "to": "t"}, {"from": "a", "to": "t"}, {"from": "t", "to": "k"}]})


def figure_14_4():
    cv = M.Canvas(820, 330, bg=S.PAPER, title="The two-stream update at one contact")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "The contact update (14.1): a fraction s of each stream reverses at every contact", size=13, color=ink, weight="bold")
    xs = [140, 410, 680]
    for i, x in enumerate(xs):
        cv.circle(x, 165, 30, fill="#fff4dc", stroke=S.C["orange"], width=2)
        cv.text(x, 169, f"cell {['i-1', 'i', 'i+1'][i]}", size=12, color=ink, anchor="middle")
    cv.arrow(xs[0] + 34, 150, xs[1] - 34, 150, color=blue, width=3.2, head=11); cv.text((xs[0] + xs[1]) / 2, 138, "R: continues, fraction 1 − s", size=11.5, color=blue, anchor="middle")
    cv.arrow(xs[1] - 34, 185, xs[0] + 34, 185, color=ver, width=3.2, head=11); cv.text((xs[0] + xs[1]) / 2, 208, "L: continues, fraction 1 − s", size=11.5, color=ver, anchor="middle")
    cv.arrow(xs[1] + 34, 150, xs[2] - 34, 150, color=blue, width=3.2, head=11); cv.arrow(xs[2] - 34, 185, xs[1] + 34, 185, color=ver, width=3.2, head=11)
    cv.line(xs[1] - 14, 112, xs[1] + 14, 112, color=S.C["grey"], width=1)
    cv.text(xs[1], 102, "at each contact the fraction s switches stream", size=11.5, color=S.C["grey"], anchor="middle")
    cv.text(24, 270, "R_(i+1)(m+1) = (1 − s) R_i(m) + s L_i(m)          L_(i−1)(m+1) = (1 − s) L_i(m) + s R_i(m)", size=12.5, color=ink)
    cv.text(24, 300, "s = 0: ballistic;  s = 1/2: symmetric random walk;  0 < s < 1/2 with sin κ > s/(1 − s): a wave band.", size=11.5, color=S.C["grey"])
    save(cv, "ch14_fig2.svg")


def impression_14_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="Two streams of relay along a chain of contacts, with a packet travelling through it")
    cv.text(24, 34, "Two streams along a chain of contacts, most continuing and a few reversing at each contact", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Gold: the stream going right. Blue: the stream going left. The bright spheres carry a packet.", size=11, color="#c9d3dd")
    R, n = 22, 16
    x0 = 70
    for i in range(n):
        x = x0 + i * 2 * R
        near = math.exp(-((i - 8) ** 2) / 8.0)
        cv.sphere(x, 290, R - 1, light="#9db2cc", dark="#3a5578", rim="#1d3048")
        if near > 0.05:
            cv.glow(x, 290, R * (1 + 1.6 * near), "#f6c35a", 0.25 + 0.6 * near)
        cv.arrow(x - 8, 245, x + 10, 245, color="#f0b94a", width=1.2 + 3 * 0.9 * near, head=6)
        cv.arrow(x + 8, 335, x - 10, 335, color="#56B4E9", width=1.0 + 1.4 * near, head=5)
    M.impression_tag(cv)
    save(cv, "ch14_imp1.svg")


figure_14_4()
impression_14_1()

kc = lambda s: math.asin(s / (1 - s)) if s / (1 - s) < 1 else float("nan")
tab = ["| $s$ | band edge $\\kappa_c=\\arcsin\\frac{s}{1-s}$ | $D=\\frac{1-s}{2s}$ | $\\sigma^2/(2m)$ at $m=1000$ |", "|---|---|---|---|"]
for s, v in ((0.1, 4.480), (0.3, 1.165556), (0.5, 0.500)):
    k = f"{kc(s):.5f}" if s < 0.5 else "none (the band closes at $\\kappa_c=\\pi/2$)"
    tab.append(f"| {s} | {k} | {(1 - s) / (2 * s):.6f} | {v} |")
blocks = r"""@@BEFORE ## 14.2 State space and contact update
![Impression 14.1: two streams along a chain of contacts with a packet travelling through](../figures/ch14_imp1.svg)

*Impression 14.1. Artist's impression: schematic, not to scale, not data. Two streams of relay along a chain of solid contacts: most of each continues and a fraction reverses at every contact. The bright spheres carry a packet.*

![Figure 14.1: flowchart from the two-stream update to waves, diffusion and transfer](../figures/ch14_fig1.svg)

*Figure 14.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

![Figure 14.2: the two-stream update at one contact, with a fraction s switching stream](../figures/ch14_fig2.svg)

*Figure 14.2. Diagram of the contact update (14.1): of each stream arriving at a contact a fraction $1-s$ continues and a fraction $s$ switches to the other stream.*

@@AFTER $$v_g=\frac{(1-s)\sin\kappa}
![Figure 14.3: group velocity against wavenumber inside the propagating band for two reversal fractions](../figures/ch14_fig3.svg)

*Figure 14.3. The group velocity (14.5) against the wavenumber, for $s=0.1$ and $s=0.3$, over the band $\kappa_c<\kappa<\pi-\kappa_c$ of the larger $s$ (121 points). The group velocity is the envelope velocity of a wave packet in a lossy band: it exceeds one cell per count near the band edge and is not a signal velocity. At $s=0.1$ and $\kappa=\pi/2$ it is $1.006231$.*

@@AFTER $$\sigma^2(m)=m\frac{1+\rho}{1-\rho}
![Figure 14.4: variance per count approaching the diffusion coefficient for three reversal fractions](../figures/ch14_fig4.svg)

*Figure 14.4. The variance per count $\sigma^2(m)/(2m)$ of (14.7) against the number of counts (16 points, logarithmic axis), for $s=0.1,0.3,0.5$, approaching the diffusion coefficients $D=4.5$, $1.166667$ and $0.5$. The variances at $m=1000$, $8960$, $2331.111111$ and $1000$, are those of the direct simulation.*

""" + "\n".join(tab) + r"""

Table 14.1. Comparison of the three reversal fractions: the band edge of (14.4), the diffusion coefficient (14.6) and the long-run variance per count of the simulation ($m=1000$). At $s=1/2$ the update is the symmetric random walk and the wave band is closed.
"""
open(os.path.join(HERE, "ch14_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch14_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 14 - prompt for a painterly version of Impression 14.1

Scene: a single row of sixteen slate-blue solid spheres touching in a line on a dark navy ground, a soft warm glow over the middle few. Above the row a line of short gold arrows pointing right, heavy over the glowing middle; below it a line of short blue arrows pointing left, thinner.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, sine waves drawn as the medium, gaps between touching spheres, any clock or time arrow, quarks.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
