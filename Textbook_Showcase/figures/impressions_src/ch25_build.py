"""Chapter 25 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch25_build.py"""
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


out = open(os.path.join(ROOT, "validation", "ch25_output.txt"), encoding="utf-8-sig").read()
for tok in ("53.25 ppm", "47926.22 ppm", "Lyman-alpha 121.568446 nm", "Balmer-alpha 656.469606 nm", "0.17858 nm", "0.23797 nm", "0.05939 nm", "1.000272099179", "1.000090507239", "164.057915", "164.028069", "0.02985 nm"):
    assert tok in out, tok
alpha = 1 / 137.035999177
z = lambda Z, n: (Z * alpha / n) ** 2
assert abs(z(1, 1) * 1e6 - 53.25) < 0.01 and abs(z(30, 1) * 1e6 - 47926.22) < 5
write_csv("ch25_fig2.csv", ["n", "z_depth"], [(n, z(1, n)) for n in range(1, 11)])
write_json("ch25_fig2.json", {"csv": "figures/data/ch25_fig2.csv", "out": "figures/ch25_fig2.svg", "kind": "line", "x": "n", "logy": True,
    "series": [{"y": "z_depth", "label": "z = (Z alpha / n)^2, Z = 1, equation (25.2)"}],
    "xlabel": "level n", "ylabel": "depth z", "marks": [{"x": 1, "y": z(1, 1), "text": "n = 1: 53.25 ppm", "offset": [12, -22]}], "legend": "upper right"})
# first-order reduced-mass error
xs = [10 ** (k / 4) for k in range(0, 21)]  # m_nuc / m_e from 1 to 1e5
write_csv("ch25_fig4.csv", ["mass_ratio_nuc_over_e", "first_order_shift_x", "second_order_error"], [(x, 1 / x, (1 / x) ** 2 / (1 + 1 / x)) for x in xs])
write_json("ch25_fig4.json", {"csv": "figures/data/ch25_fig4.csv", "out": "figures/ch25_fig4.svg", "kind": "line", "x": "mass_ratio_nuc_over_e", "logx": True, "logy": True,
    "series": [{"y": "first_order_shift_x", "label": "x = m_e / m_nuc (first order, 25.9)"}, {"y": "second_order_error", "label": "x^2 / (1 + x) (25.7)"}],
    "xlabel": "nuclear mass over electron mass", "ylabel": "relative shift of the wavelength", "legend": "lower left"})
write_json("ch25_fig1.json", {"out": "figures/ch25_fig1.svg", "title": "Figure 25.1 - From the circulation ladder to spectral routes and isotope shifts",
  "nodes": [
   {"id": "l", "text": "(25.1)–(25.3) ladder\nv, r, z = (Zα/n)²", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "s", "text": "(25.4)–(25.5) spectral scale\ntwo routes, Lyα/Hα = 5/27", "rank": 1, "col": 0, "kind": "equation"},
   {"id": "m", "text": "(25.6)–(25.10) reduced mass\nisotope shifts", "rank": 1, "col": 2, "kind": "equation"},
   {"id": "t", "text": "Table 25.1 executed shifts\nH, D, T, He-3", "rank": 2, "col": 2, "kind": "result"},
   {"id": "a", "text": "25.4 approximation scale\n(Zα/n)² = 53.25 ppm", "rank": 2, "col": 0, "kind": "result"},
   {"id": "k", "text": "checks T1–T4, V1", "rank": 3, "col": 1, "kind": "check"}],
  "edges": [{"from": "l", "to": "s"}, {"from": "l", "to": "m"}, {"from": "s", "to": "a"}, {"from": "m", "to": "t"}, {"from": "a", "to": "k"}, {"from": "t", "to": "k"}]})


def figure_25_3():
    cv = M.Canvas(820, 330, bg=S.PAPER, title="Two routes to the same hydrogen wavelengths")
    ink, blue, ver, gr = S.INK, S.C["blue"], S.C["vermillion"], S.C["green"]
    cv.text(24, 28, "Two wavelength routes meet at the same value (25.4)–(25.5)", size=13, color=ink, weight="bold")
    cv.add(f'<rect x="30" y="70" width="270" height="70" rx="8" fill="#e6f0fa" stroke="{blue}" stroke-width="2"/>')
    cv.text(165, 100, "route 1: engine emission wavelength", size=12.5, color=ink, anchor="middle", weight="bold")
    cv.text(165, 122, "from the circulation ladder (25.1)", size=11.5, color=ink, anchor="middle")
    cv.add(f'<rect x="30" y="190" width="270" height="70" rx="8" fill="#fff4dc" stroke="{S.C["orange"]}" stroke-width="2"/>')
    cv.text(165, 220, "route 2: hc / (E_high − E_low)", size=12.5, color=ink, anchor="middle", weight="bold")
    cv.text(165, 242, "from level energies, Ry Z² (1/n_l² − 1/n_h²)", size=11.5, color=ink, anchor="middle")
    cv.arrow(300, 105, 470, 150, color=ink, width=2.4, head=9); cv.arrow(300, 225, 470, 180, color=ink, width=2.4, head=9)
    cv.add(f'<rect x="470" y="120" width="320" height="90" rx="10" fill="#e8f6ee" stroke="{gr}" stroke-width="2.4"/>')
    cv.text(630, 150, "Lyman-α 121.568446 nm", size=13, color=ink, anchor="middle", weight="bold")
    cv.text(630, 172, "Balmer-α 656.469606 nm", size=13, color=ink, anchor="middle", weight="bold")
    cv.text(630, 196, "agree to 1.1e-11 (test T2b); ratio 5/27", size=11.5, color=ink, anchor="middle")
    cv.text(24, 300, "leading order, nucleus mass m_p; not compared with a measured wavelength here", size=12, color=ink)
    save(cv, "ch25_fig3.svg")


def impression_25_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="A small solid core with circulation routes at one, four and nine route radii")
    cv.text(24, 34, "Circulation routes at n = 1, 2, 3: radii in the ratio 1 : 4 : 9", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "A small solid core and three circulation routes; the route radius grows as n², the push arrives from outside.", size=11, color="#c9d3dd")
    cx, cy = 400, 300
    for n, R in ((1, 22), (2, 88), (3, 198)):
        cv.circle(cx, cy, R, stroke="#f0b94a", width=1.4, dash="6 6")
        a = math.radians(-40 - 70 * n)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        cv.glow(x, y, 22, "#56B4E9", 0.35)
        cv.sphere(x, y, 8, light="#e6f4ff", dark="#4aa3d8", rim="#a7d5f2")
    cv.glow(cx, cy, 50, "#E69F00", 0.3)
    cv.sphere(cx, cy, 13, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    for k in range(18):
        a = 2 * math.pi * k / 18 + 0.1
        cv.arrow(cx + 340 * math.cos(a), cy + 220 * math.sin(a), cx + 300 * math.cos(a), cy + 195 * math.sin(a), color="#f0b94a", width=1.6, head=6)
    M.impression_tag(cv)
    save(cv, "ch25_imp1.svg")


figure_25_3()
impression_25_1()
blocks = r"""@@BEFORE ## 25.2 Spectral scale and two wavelength routes
![Impression 25.1: a small solid core with circulation routes at one, four and nine route radii](../figures/ch25_imp1.svg)

*Impression 25.1. Artist's impression: schematic, not to scale, not data. A small solid core and three circulation routes whose radii stand in the ratio $1:4:9$, with one circulating form on each; the push arriving from outside holds each form on its route.*

![Figure 25.1: flowchart from the circulation ladder to spectral routes and isotope shifts](../figures/ch25_fig1.svg)

*Figure 25.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER \tag{25.2}
![Figure 25.2: depth against level for hydrogen](../figures/ch25_fig2.svg)

*Figure 25.2. The depth $z=(Z\alpha/n)^2$ of (25.2) for $Z=1$ and $n=1,\dots,10$ on a logarithmic axis; at $n=1$ it is $53.25$ ppm, the size scale quoted in Section 25.4 (test T4).*

@@AFTER \tag{25.5}
![Figure 25.3: two wavelength routes meeting at the same value](../figures/ch25_fig3.svg)

*Figure 25.3. Diagram of the two wavelength routes of this section: the engine emission wavelength and the energy-difference route give Lyman-$\alpha$ $121.568446$ nm and Balmer-$\alpha$ $656.469606$ nm and agree to $1.1\times10^{-11}$ (test T2b).*

@@AFTER \tag{25.7}
![Figure 25.4: first-order shift and second-order error of the reduced-mass factor](../figures/ch25_fig4.svg)

*Figure 25.4. The first-order shift $x=m_e/m_{\rm nuc}$ and the second-order error $x^2/(1+x)$ of (25.7) against the nuclear-to-electron mass ratio (21 points, $1$ to $10^5$) on logarithmic axes. The error falls with slope $-2$ against the shift's slope $-1$ (test T3).*

@@AFTER \tag{25.10}
| quantity | executed value |
| --- | ---: |
| $\lambda_H/\lambda_D=\mu_D/\mu_H$ | $1.000272099179$ |
| $\lambda_D/\lambda_T=\mu_T/\mu_D$ | $1.000090507239$ |
| Balmer-$\alpha$ $\lambda_H-\lambda_D$ | $0.17858$ nm |
| Balmer-$\alpha$ $\lambda_H-\lambda_T$ | $0.23797$ nm |
| Balmer-$\alpha$ $\lambda_D-\lambda_T$ | $0.05939$ nm |
| He-3 ion, $n=2\to3$, helion mass | $164.057915$ nm |
| He-3 ion, $n=2\to3$, infinite nucleus | $164.028069$ nm |
| shift due to the helion mass | $0.02985$ nm |

Table 25.1. Isotope and finite-nuclear-mass shifts from one reduced-mass response (test T3). The three Balmer-$\alpha$ differences obey $0.17858+0.05939=0.23797$ nm.
"""
open(os.path.join(HERE, "ch25_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch25_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 25 - prompt for a painterly version of Impression 25.1

Scene: a small warm-gold solid sphere at the centre of a dark navy field; three concentric dashed golden circles at radii in the ratio 1:4:9, the second four times and the third nine times the first, a small blue-white sphere on each circle; golden push arrows arriving from every direction on the outside.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: probability clouds, orbital lobes, wave patterns, plus or minus signs, arrows pointing outward, any clock or time arrow, quarks.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
