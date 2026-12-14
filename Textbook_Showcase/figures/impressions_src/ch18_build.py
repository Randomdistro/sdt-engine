"""Chapter 18 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch18_build.py"""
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


out = open(os.path.join(ROOT, "validation", "ch18_output.txt"), encoding="utf-8-sig").read()
for tok in ("0.224744871392", "0.414213562373", "0.045407685", "0.426406871", "9.3906", "0.7407", "7/27", "3.000782", "1.000195"):
    assert tok in out, tok
rt, ro, rc = math.sqrt(1.5) - 1, math.sqrt(2) - 1, math.sqrt(3) - 1
assert abs(rt - 0.224744871392) < 1e-11 and abs(ro - 0.414213562373) < 1e-11
Pt, Po = 4 * rt ** 3, 6 * ro ** 3
assert abs(Pt - 0.045407685) < 1e-9 and abs(Po - 0.426406871) < 1e-9 and abs(Po / Pt - 9.3906) < 1e-4


def m4(n):
    nx, ny, nz = n
    r = math.sqrt(nx * nx + ny * ny + nz * nz); nx, ny, nz = nx / r, ny / r, nz / r
    return (1 + 4 * (nx * nx * ny * ny + nx * nx * nz * nz + ny * ny * nz * nz)) / 9


rows = [(t / 20, m4((1, t / 20, t / 20))) for t in range(0, 21)]
assert abs(rows[0][1] - 1 / 9) < 1e-14 and abs(rows[-1][1] - 7 / 27) < 1e-14
write_csv("ch18_fig3.csv", ["t", "M4"], rows)
write_json("ch18_fig3.json", {"csv": "figures/data/ch18_fig3.csv", "out": "figures/ch18_fig3.svg", "kind": "line", "x": "t", "series": [{"y": "M4", "label": "M4 along (1, t, t) from the axis to (1,1,1), equation (18.4)"}],
    "xlabel": "t  (t = 0: [100] axis, t = 1: [111])", "ylabel": "fourth directional moment",
    "marks": [{"x": 0, "y": 1 / 9, "text": "1/9", "offset": [8, 8]}, {"x": 1, "y": 7 / 27, "text": "7/27", "offset": [-40, -18]}], "legend": "lower right"})
write_csv("ch18_fig4.csv", ["coordination", "void_ratio"], [(4, rt), (6, ro), (8, rc)])
write_json("ch18_fig4.json", {"csv": "figures/data/ch18_fig4.csv", "out": "figures/ch18_fig4.svg", "kind": "bar", "x": "coordination", "series": [{"y": "void_ratio", "label": "void ratio, tetrahedral 4, octahedral 6, simple-cubic 8"}],
    "xlabel": "coordination of the void", "ylabel": "void radius over sphere radius"})
write_json("ch18_fig1.json", {"out": "figures/ch18_fig1.svg", "title": "Figure 18.1 - From void pricing to the lock length and the interaction volume",
  "nodes": [
   {"id": "v", "text": "(18.1) void ratios\nρ_t, ρ_o from coordinates", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "p", "text": "(18.2) price qρ³\nlower price selects q = 4", "rank": 1, "col": 0, "kind": "equation"},
   {"id": "m", "text": "(18.3)–(18.4) directional moments\nM2 = 1/3, M4 ∈ [1/9, 7/27]", "rank": 1, "col": 2, "kind": "equation"},
   {"id": "l", "text": "(18.5)–(18.6) lock length\nR_p,lock = 4ħ/(m_p c)", "rank": 2, "col": 0, "kind": "equation"},
   {"id": "w", "text": "(18.7)–(18.9) wake closure\nV_int, P_eff", "rank": 3, "col": 1, "kind": "result"},
   {"id": "c", "text": "checks T1–T5", "rank": 4, "col": 1, "kind": "check"}],
  "edges": [{"from": "v", "to": "p"}, {"from": "v", "to": "m"}, {"from": "p", "to": "l"}, {"from": "l", "to": "w"}, {"from": "m", "to": "w"}, {"from": "w", "to": "c"}]})


def figure_18_2():
    cv = M.Canvas(820, 380, bg=S.PAPER, title="Tetrahedral and octahedral voids between touching spheres")
    ink, ver = S.INK, S.C["vermillion"]
    cv.text(24, 28, "Voids between touching spheres: the price qρ³ selects q = 4 (18.1)–(18.2)", size=13, color=ink, weight="bold")
    s = 50.0
    for (cx, label, pts, rho, sub) in ((220, "tetrahedral void, q = 4", [(a, b) for a in (0.7071, -0.7071) for b in (0.7071, -0.7071)], rt, "projection along a cube axis; ρ_t = 0.224745"),
                                       (600, "octahedral void, q = 6", [(1.4142, 0), (-1.4142, 0), (0, 1.4142), (0, -1.4142)], ro, "section through four of six; ρ_o = 0.414214")):
        cy = 178
        for (px, py) in pts:
            cv.add(f'<circle cx="{cx + px * s:.1f}" cy="{cy + py * s:.1f}" r="{s:.1f}" fill="#fff4dc" stroke="{S.C["orange"]}" stroke-width="2"/>')
        cv.add(f'<circle cx="{cx}" cy="{cy}" r="{rho * s:.1f}" fill="{ver}" fill-opacity="0.35" stroke="{ver}" stroke-width="2"/>')
        cv.text(cx, 318, label, size=13, color=ink, anchor="middle", weight="bold")
        cv.text(cx, 338, sub, size=11, color=ink, anchor="middle")
    cv.text(24, 362, "P_t = 4ρ_t³ = 0.045408,  P_o = 6ρ_o³ = 0.426407,  P_o/P_t = 9.3906", size=12.5, color=ink)
    save(cv, "ch18_fig2.svg")


def impression_18_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="Four touching solid spheres around a small central gap with the push arriving outside")
    cv.text(24, 34, "A lock of four solid forms around a small gap", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Four touching forms hold the smaller gap between them; the push arrives from outside and keeps them seated.", size=11, color="#c9d3dd")
    cx, cy, r = 400, 295, 74
    pts = [(-r * 0.92, -r * 0.92), (r * 0.92, -r * 0.92), (-r * 0.92, r * 0.92), (r * 0.92, r * 0.92)]
    for (dx, dy) in pts:
        cv.glow(cx + dx, cy + dy, r * 1.5, "#E69F00", 0.22)
        cv.sphere(cx + dx, cy + dy, r, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    cv.circle(cx, cy, 24, stroke="#ffffff", width=1.8, dash="4 4")
    for k in range(16):
        a = 2 * math.pi * k / 16 + 0.1
        cv.arrow(cx + 300 * math.cos(a), cy + 205 * math.sin(a), cx + 255 * math.cos(a), cy + 175 * math.sin(a), color="#f0b94a", width=1.8, head=6)
    M.impression_tag(cv)
    save(cv, "ch18_imp1.svg")


figure_18_2()
impression_18_1()
blocks = r"""@@BEFORE ## 18.2 Directional moments
![Impression 18.1: four touching solid forms around a small gap with the push arriving outside](../figures/ch18_imp1.svg)

*Impression 18.1. Artist's impression: schematic, not to scale, not data. Four touching solid forms hold a small gap between them, seen in projection; the push arrives from outside and keeps them seated.*

![Figure 18.1: flowchart from void pricing to the lock length and the interaction volume](../figures/ch18_fig1.svg)

*Figure 18.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER \tag{18.2}
![Figure 18.2: tetrahedral and octahedral voids between touching spheres](../figures/ch18_fig2.svg)

*Figure 18.2. Diagram of the two voids priced in (18.2). The tetrahedral void (four surrounding centres, shown in projection along a cube axis) has ratio $\rho_t=0.224745$; the octahedral void (six centres, four of them in the section shown) has $\rho_o=0.414214$. The lower price $4\rho_t^3$ selects coordination 4.*

| quantity | tetrahedral void | octahedral void | simple-cubic cell |
| --- | ---: | ---: | ---: |
| coordination $q$ | 4 | 6 | 8 |
| void ratio $\rho$ | $0.224745$ | $0.414214$ | $0.732051$ |
| price $q\rho^3$ | $0.045408$ | $0.426407$ | — |
| selected by the price rule | yes | no | not priced |

Table 18.1. Void geometry from the coordinate instrument (test T1 and V1). The price ratio is $P_o/P_t=9.3906$.

@@AFTER \tag{18.4}
![Figure 18.3: fourth directional moment of the four channels from the axis to the body diagonal](../figures/ch18_fig3.svg)

*Figure 18.3. The moment $M_4$ of (18.4) along the direction $(1,t,t)$ from the $[100]$ axis ($1/9$) to the body diagonal $[111]$ ($7/27$), 21 points; the isotropic value is $1/5$ and the relative range is $0.7407$ (test T2).*

![Figure 18.4: void ratio against coordination for three sphere arrangements](../figures/ch18_fig4.svg)

*Figure 18.4. Void ratios of Table 18.1 against coordination: $0.224745$ (4), $0.414214$ (6), $0.732051$ (8).*
"""
open(os.path.join(HERE, "ch18_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch18_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 18 - prompt for a painterly version of Impression 18.1

Scene: four touching warm-gold solid spheres arranged in a square on a dark navy ground, each with a soft glow, with a small dashed white circle in the gap at their centre; golden push arrows arrive from every direction around the outside, pointing inward.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, wave patterns, arrows pointing outward, quarks, gluons, any clock or time arrow.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
