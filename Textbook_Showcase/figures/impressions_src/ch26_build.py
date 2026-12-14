"""Chapter 26 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch26_build.py"""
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


out = open(os.path.join(ROOT, "validation", "ch26_output.txt"), encoding="utf-8-sig").read()
for tok in ("radii for n = 1..4: p=2: 1.0000 4.0000 9.0000 16.0000 ; p=1: 1.0000 2.0000 3.0000 4.0000 ; p=2.9: 1 1.049e+06 3.487e+09 1.1e+12", "largest Z with v < c: 137", "(Z alpha)^2 at Z = 137: 0.999475", "-5.000000000000e-01"):
    assert tok in out, tok
r = lambda n, p: n ** (2 / (3 - p))
assert abs(r(3, 2) - 9) < 1e-12 and abs(r(4, 1) - 4) < 1e-12 and abs(r(2, 3.5) - 0.0625) < 1e-12
assert [round(r(n, 2), 4) for n in (1, 2, 3, 4)] == [1, 4, 9, 16] and abs(r(2, 2.9) - 1.049e6) / 1.049e6 < 2e-3 and abs(r(3, 2.9) - 3.487e9) / 3.487e9 < 2e-3 and abs(r(4, 2.9) - 1.1e12) / 1.1e12 < 6e-2
write_csv("ch26_fig2.csv", ["n", "p_0", "p_1", "p_2", "p_2p5"], [(n, r(n, 0), r(n, 1), r(n, 2), r(n, 2.5)) for n in range(1, 11)])
write_json("ch26_fig2.json", {"csv": "figures/data/ch26_fig2.csv", "out": "figures/ch26_fig2.svg", "kind": "line", "x": "n", "logx": True, "logy": True,
    "series": [{"y": "p_0", "label": "p = 0: r ~ n^(2/3)"}, {"y": "p_1", "label": "p = 1: r ~ n"}, {"y": "p_2", "label": "p = 2: r ~ n^2"}, {"y": "p_2p5", "label": "p = 2.5: r ~ n^4"}],
    "xlabel": "closure index n", "ylabel": "route radius r_n (normalised)", "legend": "upper left"})
alpha = 1 / 137.035999177
assert abs((137 * alpha) ** 2 - 0.999475) < 1e-6 and 138 * alpha > 1
write_csv("ch26_fig4.csv", ["Z", "v_over_c", "limit"], [(z, z * alpha, 1.0) for z in range(1, 141)])
write_json("ch26_fig4.json", {"csv": "figures/data/ch26_fig4.csv", "out": "figures/ch26_fig4.svg", "kind": "line", "x": "Z",
    "series": [{"y": "v_over_c", "label": "v / c = Z alpha, n = 1"}, {"y": "limit", "label": "v = c"}],
    "xlabel": "proton count Z", "ylabel": "leading-order speed over c",
    "marks": [{"x": 137, "y": 137 * alpha, "text": "Z = 137: (Z alpha)^2 = 0.999475", "offset": [-190, -26]}], "legend": "lower right"})
write_json("ch26_fig1.json", {"out": "figures/ch26_fig1.svg", "title": "Figure 26.1 - From closure of the circulation to the ladder, the kernel family and the speed domain",
  "nodes": [
   {"id": "c", "text": "(26.1)–(26.3) closure J_n = n J_1\nr ~ n², v ~ 1/n", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "k", "text": "(26.4)–(26.7) central-kernel family\nr_n = n^(2/(3−p)), κ²/ω² = 3 − p", "rank": 1, "col": 0, "kind": "equation"},
   {"id": "t", "text": "(26.8)–(26.9) transition ledger\nRitz combination", "rank": 1, "col": 2, "kind": "equation"},
   {"id": "b", "text": "Table 26.1 radii by kernel\n(26.10) domain Z < 1/α", "rank": 2, "col": 1, "kind": "result"},
   {"id": "x", "text": "checks T1–T4, V1", "rank": 3, "col": 1, "kind": "check"}],
  "edges": [{"from": "c", "to": "k"}, {"from": "c", "to": "t"}, {"from": "k", "to": "b"}, {"from": "t", "to": "b"}, {"from": "b", "to": "x"}]})


def figure_26_3():
    cv = M.Canvas(820, 360, bg=S.PAPER, title="Levels with the Ritz combination of three transitions")
    ink, blue, ver, gr = S.INK, S.C["blue"], S.C["vermillion"], S.C["green"]
    cv.text(24, 28, "Transition ledger (26.8)–(26.9): the n=1→3 gap is the sum of n=1→2 and n=2→3", size=13, color=ink, weight="bold")
    X0, X1 = 80, 460
    ys = {1: 290, 2: 290 - 100, 3: 290 - 160, 4: 290 - 190}
    for n, y in ys.items():
        cv.line(X0, y, X1, y, color=ink, width=2.2)
        cv.text(X0 - 12, y + 4, f"n = {n}", size=12, color=ink, anchor="end")
    cv.arrow(150, ys[1] - 4, 150, ys[2] + 6, color=blue, width=3, head=9); cv.text(160, 235, "1→2", size=12, color=blue, weight="bold")
    cv.arrow(250, ys[2] - 4, 250, ys[3] + 6, color=ver, width=3, head=9); cv.text(260, 160, "2→3", size=12, color=ver, weight="bold")
    cv.arrow(390, ys[1] - 4, 390, ys[3] + 6, color=gr, width=3.4, head=10); cv.text(400, 220, "1→3", size=12, color=gr, weight="bold")
    cv.text(500, 120, "ΔE(1→3) = ΔE(1→2) + ΔE(2→3)", size=13, color=ink, weight="bold")
    cv.text(500, 150, "ΔE(n_l → n_h) = Ry Z² (1/n_l² − 1/n_h²)", size=12.5, color=ink)
    cv.text(500, 180, "combination holds to 2.2e-16 (test T3)", size=12.5, color=ink)
    cv.text(500, 210, "series limit Ry Z²/n² to 2.2e-16", size=12.5, color=ink)
    save(cv, "ch26_fig3.svg")


def impression_26_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="Closed circulation routes with whole numbers of turns of the circulating action")
    cv.text(24, 34, "Closure: only routes that close on a whole number of units persist", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "A core and three routes of one, two and three units; the longer routes carry proportionally more of the circulating action.", size=11, color="#c9d3dd")
    cx, cy = 400, 300
    for n, R in ((1, 50), (2, 110), (3, 170)):
        cv.circle(cx, cy, R, stroke="#f0b94a", width=1.4)
        for k in range(n):
            a = 2 * math.pi * k / n + 0.5 * n
            x, y = cx + R * math.cos(a), cy + R * math.sin(a)
            cv.glow(x, y, 20, "#56B4E9", 0.35)
            cv.sphere(x, y, 8, light="#e6f4ff", dark="#4aa3d8", rim="#a7d5f2")
    cv.glow(cx, cy, 44, "#E69F00", 0.3)
    cv.sphere(cx, cy, 12, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    for k in range(18):
        a = 2 * math.pi * k / 18 + 0.1
        cv.arrow(cx + 335 * math.cos(a), cy + 215 * math.sin(a), cx + 295 * math.cos(a), cy + 190 * math.sin(a), color="#f0b94a", width=1.6, head=6)
    M.impression_tag(cv)
    save(cv, "ch26_imp1.svg")


figure_26_3()
impression_26_1()
blocks = r"""@@BEFORE ## 26.2 Central-kernel reference family
![Impression 26.1: closed circulation routes carrying one, two and three units of circulating action](../figures/ch26_imp1.svg)

*Impression 26.1. Artist's impression: schematic, not to scale, not data. A core with three closed routes carrying one, two and three circulating forms for $J_n=nJ_1$ with $n=1,2,3$; the push arriving from outside holds each route closed.*

![Figure 26.1: flowchart from closure of the circulation to the ladder, the kernel family and the speed domain](../figures/ch26_fig1.svg)

*Figure 26.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER \tag{26.4}
![Figure 26.2: closure radius against closure index for four kernel exponents](../figures/ch26_fig2.svg)

*Figure 26.2. The radius $r_n=n^{2/(3-p)}$ of (26.4) against $n$ on logarithmic axes for $p=0,1,2,2.5$; the slopes are $2/(3-p)=2/3,\,1,\,2,\,4$. The executed radii at $p=2$ and $p=1$ for $n=1,\dots,4$ are $1,4,9,16$ and $1,2,3,4$ (test T2).*

@@AFTER \tag{26.5}
| closure index $n$ | $p=2$ | $p=1$ | $p=2.9$ |
| ---: | ---: | ---: | ---: |
| 1 | 1.0000 | 1.0000 | 1 |
| 2 | 4.0000 | 2.0000 | $1.049\times10^{6}$ |
| 3 | 9.0000 | 3.0000 | $3.487\times10^{9}$ |
| 4 | 16.0000 | 4.0000 | $1.1\times10^{12}$ |

Table 26.1. Closure radii for three kernel exponents (SYNTHETIC family, test T2). The slope of $\ln r_n$ against $\ln n$ is $2/(3-p)$, which is $2$, $1$ and $20$ for these exponents.

@@AFTER \tag{26.9}
![Figure 26.3: levels with the Ritz combination of three transitions](../figures/ch26_fig3.svg)

*Figure 26.3. Diagram of the transition ledger: the energy gap from $n=1$ to $n=3$ equals the sum of the gaps $1\to2$ and $2\to3$ (to $2.2\times10^{-16}$ relative, test T3).*

@@AFTER \tag{26.10}
![Figure 26.4: leading-order speed over c against proton count](../figures/ch26_fig4.svg)

*Figure 26.4. The leading-order ground-state speed $v/c=Z\alpha$ against $Z$ (140 points). The largest $Z$ with $v<c$ is $137$, where $(Z\alpha)^2=0.999475$ (test T4).*
"""
open(os.path.join(HERE, "ch26_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch26_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 26 - prompt for a painterly version of Impression 26.1

Scene: a small warm-gold solid sphere at the centre of a dark navy field; three solid golden circles around it, the inner carrying one small blue-white sphere, the middle carrying two, the outer carrying three, each set evenly around its circle; golden push arrows arriving from every direction on the outside.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: probability clouds, wave patterns, standing-wave sine curves, plus or minus signs, arrows pointing outward, any clock or time arrow, quarks.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
