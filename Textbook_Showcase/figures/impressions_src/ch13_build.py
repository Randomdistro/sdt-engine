"""Chapter 13 graphics and text blocks (raw strings keep the LaTeX intact).
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch13_build.py
Then:  python Textbook_Showcase/tools/sb_figs.py figures/specs/ch13_fig2.json figures/specs/ch13_fig3.json
       python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch13_fig1.json
       python Textbook_Showcase/figures/impressions_src/ins_blocks.py <chapter.md> Textbook_Showcase/figures/impressions_src/ch13_blocks.txt
"""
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


chi = lambda b: math.sqrt(1 - b * b)
gam = lambda b: 1 / chi(b)
# Fig 13.2: directional resistance factors (13.16)
rows = [(b, gam(b) ** 3, gam(b)) for b in [k / 100 for k in range(0, 96)]]
assert abs(gam(0.8) - 5 / 3) < 1e-12 and abs(chi(0.8) ** 3 - 0.216) < 1e-12           # section 13.5 example
write_csv("ch13_fig2.csv", ["beta", "parallel_gamma3", "perpendicular_gamma"], rows)
write_json("ch13_fig2.json", {"csv": "figures/data/ch13_fig2.csv", "out": "figures/ch13_fig2.svg", "kind": "line", "x": "beta", "logy": True,
    "series": [{"y": "parallel_gamma3", "label": "F_par / (m0 a_par) = gamma^3"}, {"y": "perpendicular_gamma", "label": "F_perp / (m0 a_perp) = gamma"}],
    "xlabel": "speed over c, beta", "ylabel": "resistance factor", "legend": "upper left"})
# Fig 13.3: kinetic energy K/E0 = gamma - 1 against beta^2/2, (13.14)
rows = [(b, gam(b) - 1, b * b / 2, b * b / 2 + 3 * b ** 4 / 8) for b in [k / 100 for k in range(0, 96)]]
assert abs((gam(0.6) - 1) - 0.25) < 1e-12
write_csv("ch13_fig3.csv", ["beta", "exact", "newtonian", "two_terms"], rows)
write_json("ch13_fig3.json", {"csv": "figures/data/ch13_fig3.csv", "out": "figures/ch13_fig3.svg", "kind": "line", "x": "beta", "ylim": [0, 3.2],
    "series": [{"y": "exact", "label": "K / E0 = gamma - 1"}, {"y": "newtonian", "label": "beta^2 / 2"}, {"y": "two_terms", "label": "beta^2/2 + 3 beta^4/8"}],
    "xlabel": "speed over c, beta", "ylabel": "kinetic energy over the rest energy", "legend": "upper left"})
write_json("ch13_fig1.json", {"out": "figures/ch13_fig1.svg", "title": "Figure 13.1 - From the movement budget to directional resistance and the radiative endpoint",
  "nodes": [
   {"id": "b", "text": "(13.1)–(13.3) budget v_circ² + v² = c²\nχ² + β² = 1", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "r", "text": "(13.4)–(13.6) recurrence and\noscillator rate dτ/dt = χ", "rank": 1, "col": 0, "kind": "equation"},
   {"id": "c", "text": "(13.7)–(13.9) round-trip closure\nL = L₀/γ", "rank": 1, "col": 2, "kind": "equation"},
   {"id": "a", "text": "(13.10)–(13.14) action, E = γE₀\nE² − c²p² = E₀²", "rank": 2, "col": 1, "kind": "equation"},
   {"id": "d", "text": "(13.15)–(13.19) directional resistance\nγ³ along, γ across", "rank": 3, "col": 0, "kind": "result"},
   {"id": "z", "text": "(13.20)–(13.23) engine depth\nand the relay duration", "rank": 3, "col": 2, "kind": "equation"},
   {"id": "e", "text": "(13.24)–(13.27) changing environment,\ncircular branch, radiative endpoint", "rank": 4, "col": 1, "kind": "result"},
   {"id": "k", "text": "39 checks, all met", "rank": 5, "col": 1, "kind": "check"}],
  "edges": [{"from": "b", "to": "r"}, {"from": "b", "to": "c"}, {"from": "r", "to": "a"}, {"from": "c", "to": "a"}, {"from": "a", "to": "d"},
            {"from": "a", "to": "z"}, {"from": "d", "to": "e"}, {"from": "z", "to": "e"}, {"from": "e", "to": "k"}]})


def figure_13_4():
    cv = M.Canvas(820, 330, bg=S.PAPER, title="Round trip along a moving path of length L: outward at c - v, back at c + v")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "Round-trip closure along the direction of movement (13.7)–(13.9)", size=13, color=ink, weight="bold")
    x0, x1, y = 100, 620, 120
    cv.circle(x0, y + 8, 7, fill=S.C["orange"], stroke=ink); cv.circle(x1, y + 8, 7, fill=S.C["orange"], stroke=ink)
    cv.line(x0, y + 40, x1, y + 40, color=S.C["grey"], width=1.2); cv.text((x0 + x1) / 2, y + 58, "L (the extent in the frame of movement)", size=12, color=ink, anchor="middle")
    cv.arrow(x0 + 12, y - 20, x1 - 12, y - 20, color=blue, width=2.6, head=10); cv.text((x0 + x1) / 2, y - 30, "out:  t₊ = L / (c − v)", size=12.5, color=blue, anchor="middle", weight="bold")
    cv.arrow(x1 - 12, y + 96, x0 + 12, y + 96, color=ver, width=2.6, head=10); cv.text((x0 + x1) / 2, y + 120, "back:  t₋ = L / (c + v)", size=12.5, color=ver, anchor="middle", weight="bold")
    cv.arrow(x0, y + 150, x0 + 80, y + 150, color=ink, width=3, head=10); cv.text(x0 + 90, y + 154, "movement v", size=12, color=ink)
    cv.text(24, 290, "T_round = t₊ + t₋ = 2Lc / (c² − v²) = 2Lγ²/c      (13.8)        L = L₀ / γ      (13.9)", size=12.5, color=ink)
    save(cv, "ch13_fig4.svg")


def impression_13_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="A form dividing its budget between movement and persistence")
    cv.text(24, 34, "The budget is divided: what goes into movement is taken from persistence", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Long white arrow: movement v. Gold ring arrow: persistence v_circ. Here β = 0.8, so the ring share is χ = 0.6.", size=11, color="#c9d3dd")
    cx, cy = 330, 290
    cv.glow(cx, cy, 130, "#E69F00", 0.28)
    cv.sphere(cx, cy, 52, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    for k in range(0, 217, 6):
        a0, a1 = math.radians(k - 90), math.radians(k + 6 - 90)
        cv.line(cx + 90 * math.cos(a0), cy + 36 * math.sin(a0), cx + 90 * math.cos(a1), cy + 36 * math.sin(a1), color="#f6d27a", width=4)
    a = math.radians(216 - 90)
    cv.arrow(cx + 90 * math.cos(a) - 8, cy + 36 * math.sin(a) - 4, cx + 90 * math.cos(a) + 8, cy + 36 * math.sin(a) + 5, color="#f6d27a", width=4, head=12)
    cv.arrow(cx + 70, cy + 120, cx + 70 + 0.8 * 300, cy + 120, color="#ffffff", width=6, head=18)
    for y in (160, 220, 360, 420):
        cv.arrow(40, y, 120, y, color="#f0b94a", width=2.0, head=7)
    M.impression_tag(cv)
    save(cv, "ch13_imp1.svg")


figure_13_4()
impression_13_1()

tab = ["| $\\beta$ | $\\chi$ | $\\gamma$ | $F_\\parallel/(m_0a_\\parallel)=\\gamma^3$ | $F_\\perp/(m_0a_\\perp)=\\gamma$ | $a_\\parallel/a_{\\rm budget,\\parallel}=\\chi^3$ | $a_\\perp/a_{\\rm budget,\\perp}=\\chi$ |", "|---|---|---|---|---|---|---|"]
for b in (0.2, 0.6, 0.8, 0.9):
    tab.append(f"| {b} | {chi(b):.6f} | {gam(b):.6f} | {gam(b)**3:.6f} | {gam(b):.6f} | {chi(b)**3:.6f} | {chi(b):.6f} |")
blocks = r"""@@BEFORE ## 13.2 Recurrence and oscillator rate
![Impression 13.1: a solid form dividing a budget between movement and persistence](../figures/ch13_imp1.svg)

*Impression 13.1. Artist's impression: schematic, not to scale, not data. A solid form whose budget is divided between movement (the long white arrow) and persistence (the ring arrow). At $\beta=0.8$ the ring share is $\chi=0.6$; the arrivals push from the left.*

![Figure 13.1: flowchart from the movement budget to directional resistance and the radiative endpoint](../figures/ch13_fig1.svg)

*Figure 13.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER $$\mathbf F=\dot{\mathbf p}=m_0\gamma\mathbf a
![Figure 13.2: the parallel and perpendicular resistance factors against speed](../figures/ch13_fig2.svg)

*Figure 13.2. The resistance factors of (13.16), $\gamma^3$ along the movement and $\gamma$ across it, against $\beta$ on a logarithmic axis (96 points, $\beta=0,\dots,0.95$). At $\beta=0.8$ the factors are $4.629630$ and $1.666667$.*

| BLOCK_TABLE |

Table 13.1. Comparison of the directional resistance and the response to the budget at four speeds, from (13.16) and (13.17). The response along the movement is reduced by $\chi^3$ and across it by $\chi$; at $\beta=0.8$ these are the $0.216$ and $0.6$ of Section 13.5.

@@AFTER \tag{13.14}
![Figure 13.3: kinetic energy over the rest energy, exact and Newtonian, against speed](../figures/ch13_fig3.svg)

*Figure 13.3. The kinetic energy $K/E_0=\gamma-1$ of (13.14), the leading term $\beta^2/2$ and the two-term series $\beta^2/2+3\beta^4/8$, against $\beta$ (96 points). At $\beta=0.6$ the exact value is $0.25$.*

@@AFTER \tag{13.9}
![Figure 13.4: round trip along the movement, outward at c minus v and back at c plus v](../figures/ch13_fig4.svg)

*Figure 13.4. Diagram of the round-trip closure (13.7)–(13.9): outward in $t_+=L/(c-v)$ and back in $t_-=L/(c+v)$, so that $T_{\rm round}=2L\gamma^2/c$ and the extent is $L=L_0/\gamma$.*
""".replace("| BLOCK_TABLE |", "\n".join(tab))
open(os.path.join(HERE, "ch13_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch13_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 13 - prompt for a painterly version of Impression 13.1

Scene: a warm-gold solid sphere with a soft glow, a tilted gold ring arrow circling it (about three fifths of a turn), and a long bold white arrow beneath it pointing right, about one and a third times the ring's width. Short golden push arrows arrive from the left edge.
Style lock: flat, graphic, high-contrast on a dark navy ground, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, wave patterns, orbit paths drawn as electron balls, any clock face or time arrow, quarks.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
print("blocks written")
