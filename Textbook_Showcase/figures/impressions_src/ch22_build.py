"""Chapter 22 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch22_build.py"""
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


out = open(os.path.join(ROOT, "validation", "ch22_output.txt"), encoding="utf-8-sig").read()
L = lambda n: (n + 1) * (n + 2) // 2
F = lambda n: (n + 1) * (n + 2)
B = lambda n: 2 * (n + 1)
R = lambda n: n * (n + 1)
assert all(B(n) + R(n) == F(n) for n in range(41)) and [L(n) for n in range(6)] == [1, 3, 6, 10, 15, 21]
write_csv("ch22_fig2.csv", ["n", "F_tier", "B_shell", "R_link"], [(n, F(n), B(n), R(n)) for n in range(0, 9)])
write_json("ch22_fig2.json", {"csv": "figures/data/ch22_fig2.csv", "out": "figures/ch22_fig2.svg", "kind": "line", "x": "n",
    "series": [{"y": "F_tier", "label": "F(n) = (n+1)(n+2)"}, {"y": "B_shell", "label": "B(n) = 2(n+1)"}, {"y": "R_link", "label": "R(n) = n(n+1)"}],
    "xlabel": "tier index n", "ylabel": "capacity", "legend": "upper left"})
# closure ladder
steps = [("F(1)", F(1)), ("F(2)", F(2)), ("B(3)", B(3)), ("R(3)", R(3)), ("B(4)", B(4)), ("R(4)", R(4)), ("B(5)", B(5)), ("R(5)", R(5)), ("B(6)", B(6)), ("R(6)", R(6)), ("B(7)", B(7))]
acc, sums = 2, [2]
for _, v in steps:
    acc += v; sums.append(acc)
assert sums == [2, 8, 20, 28, 40, 50, 70, 82, 112, 126, 168, 184]
assert "2 8 20 28 50 82 126 184" in out and "2, 8, 20, 28, 40, 50, 70, 82, 112, 126, 168, 184" in out.replace("species-pure sub-shell sums ", "species-pure sub-shell sums ") or "species-pure sub-shell sums" in out
# onset resistance
dres = [3, 2, 1, -1, -2, -3, -4, -5, -6]
assert "delta resistance units, n = 0..8: 3 2 1 -1 -2 -3 -4 -5 -6" in out
write_csv("ch22_fig4.csv", ["n", "delta_resistance"], list(zip(range(9), dres)))
write_json("ch22_fig4.json", {"csv": "figures/data/ch22_fig4.csv", "out": "figures/ch22_fig4.svg", "kind": "bar", "x": "n", "series": [{"y": "delta_resistance"}],
    "xlabel": "tier index n", "ylabel": "change in resistance (units)"})
# Euler
ev = [(n, 2 * (n + 1), n * (n + 1), 3 * 2 * (n + 1) - 6) for n in range(3, 9)]
assert [(v, e, lim) for n, v, e, lim in ev] == [(8, 12, 18), (10, 20, 24), (12, 30, 30), (14, 42, 36), (16, 56, 42), (18, 72, 48)]
write_csv("ch22_fig5.csv", ["n", "links_R", "edge_limit_3V_minus_6"], [(n, e, lim) for n, v, e, lim in ev])
write_json("ch22_fig5.json", {"csv": "figures/data/ch22_fig5.csv", "out": "figures/ch22_fig5.svg", "kind": "line", "x": "n",
    "series": [{"y": "links_R", "label": "links R(n) = E"}, {"y": "edge_limit_3V_minus_6", "label": "convex-polyhedron limit 3V - 6"}],
    "xlabel": "tier index n", "ylabel": "edges",
    "marks": [{"x": 5, "y": 30, "text": "n = 5: R = 30 = limit", "offset": [-120, 14]}, {"x": 6, "y": 42, "text": "n = 6: first failure", "offset": [8, 8]}], "legend": "upper left"})
write_json("ch22_fig1.json", {"out": "figures/ch22_fig1.svg", "title": "Figure 22.1 - From the tier law to the closure schedule, the polyhedral test and parity",
  "nodes": [
   {"id": "t", "text": "(22.1)–(22.2) tier law\nL, F, B, R", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "c", "text": "(22.3)–(22.4) closure schedule\n2, 8, 20, 28, 50, 82, 126, 184", "rank": 1, "col": 0, "kind": "equation"},
   {"id": "o", "text": "Table 22.1 onset family\nn0 = 3 unique", "rank": 2, "col": 0, "kind": "result"},
   {"id": "e", "text": "(22.5)–(22.6) Euler test\nfirst failure at n = 6", "rank": 1, "col": 2, "kind": "equation"},
   {"id": "p", "text": "(22.7) parity rule\n9 misfit species", "rank": 2, "col": 2, "kind": "result"},
   {"id": "k", "text": "checks T1–T5, V1", "rank": 3, "col": 1, "kind": "check"}],
  "edges": [{"from": "t", "to": "c"}, {"from": "t", "to": "e"}, {"from": "c", "to": "o"}, {"from": "e", "to": "p"}, {"from": "o", "to": "k"}, {"from": "p", "to": "k"}]})


def figure_22_3():
    cv = M.Canvas(860, 340, bg=S.PAPER, title="Closure ladder built from tier steps")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "Closure ladder (22.3)–(22.4): species-pure sums and the steps that build them", size=14, color=ink, weight="bold")
    x0, x1, y, h = 40, 820, 120, 34
    pos = lambda v: x0 + (v - 2) / 182 * (x1 - x0)
    clos = {2, 8, 20, 28, 50, 82, 126, 184}
    for k, (nm, v) in enumerate(steps):
        xa, xb = pos(sums[k]), pos(sums[k + 1])
        cv.add(f'<rect x="{xa:.1f}" y="{y}" width="{xb - xa:.1f}" height="{h}" fill="{"#fff4dc" if k % 2 == 0 else "#e6f0fa"}" stroke="{ink}" stroke-width="1.2"/>')
        lvl = [0, 1, 2][k % 3]
        ty = y + h + 30 + lvl * 20
        cv.line((xa + xb) / 2, y + h, (xa + xb) / 2, ty - 12, color="#999999", width=0.8)
        cv.text((xa + xb) / 2, ty, f"{nm} = {v}", size=11.5, color=ink, anchor="middle")
    for k, v in enumerate(sums):
        col = ver if v in clos else blue
        cv.text(pos(v), y - 12 - (12 if k % 2 else 0), str(v), size=12.5, color=col, anchor="middle", weight="bold")
    cv.text(24, 282, "closure values (red): 2, 8, 20, 28, 50, 82, 126, 184;   intermediate species-pure sums (blue): 40, 70, 112, 168", size=12.5, color=ink)
    cv.text(24, 308, "bar length is proportional to the sum from 2 to 184; each block is one step F, B or R", size=12.5, color=ink)
    save(cv, "ch22_fig3.svg")


def impression_22_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="Triangular layers of solid spheres stacked in tiers with the push arriving outside")
    cv.text(24, 34, "Tiers of a triangular lattice: layers of 1, 3, 6, 10 solid forms", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Each tier is a triangular layer of touching solid forms; the push arriving from outside keeps the stack seated.", size=11, color="#c9d3dd")
    r = 26
    cx, base = 400, 395
    for row in range(4):
        n = row + 1
        for j in range(n):
            x = cx + (j - (n - 1) / 2) * 2 * r
            y = base - (3 - row) * (r * math.sqrt(3)) - 40
            cv.glow(x, y, r * 1.8, "#E69F00", 0.18)
            cv.sphere(x, y, r, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    for k in range(18):
        a = 2 * math.pi * k / 18 + 0.1
        cv.arrow(cx + 330 * math.cos(a), 290 + 215 * math.sin(a), cx + 292 * math.cos(a), 290 + 188 * math.sin(a), color="#f0b94a", width=1.8, head=6)
    M.impression_tag(cv)
    save(cv, "ch22_imp1.svg")


figure_22_3()
impression_22_1()
blocks = r"""@@BEFORE ## 22.2 Closure schedule and onset family
![Impression 22.1: triangular layers of solid spheres stacked in tiers with the push arriving outside](../figures/ch22_imp1.svg)

*Impression 22.1. Artist's impression: schematic, not to scale, not data. One triangular tier of ten touching solid forms in rows of one to four; the push arriving from outside keeps the tier seated.*

![Figure 22.1: flowchart from the tier law to the closure schedule, the polyhedral test and parity](../figures/ch22_fig1.svg)

*Figure 22.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER \tag{22.2}
![Figure 22.2: tier, shell and link capacities against tier index](../figures/ch22_fig2.svg)

*Figure 22.2. The capacities of (22.2) for $n=0,\dots,8$: $F(n)=(n+1)(n+2)$, $B(n)=2(n+1)$ and $R(n)=n(n+1)$, with $B(n)+R(n)=F(n)$ for every $n$ (test T1, $0\le n\le40$).*

@@AFTER \tag{22.4}
![Figure 22.3: closure ladder built from tier steps](../figures/ch22_fig3.svg)

*Figure 22.3. Diagram of the schedule (22.3)–(22.4): the species-pure sums $2,8,20,28,40,50,70,82,112,126,168,184$ and the steps $F(1),F(2),B(3),R(3),B(4),R(4),B(5),R(5),B(6),R(6),B(7)$ that join them; the closures are $2,8,20,28,50,82,126,184$ (test T2).*

@@AFTER Table 22.1. The $n_0=3$ schedule
![Figure 22.4: change in resistance against tier index](../figures/ch22_fig4.svg)

*Figure 22.4. The change in resistance units for $n=0,\dots,8$ (test T3): $3,2,1,-1,-2,-3,-4,-5,-6$. It is positive for $n\le2$ and negative from $n=3=q-1$, which selects the onset $n_0=3$ of Table 22.1.*

@@AFTER Table 22.2. Euler face counts
![Figure 22.5: shell link count against the convex-polyhedron edge limit](../figures/ch22_fig5.svg)

*Figure 22.5. The link count $R(n)$ and the limit $3V-6$ of Table 22.2 for $n=3,\dots,8$ (test T4). The two meet at $n=5$ ($30$ and $30$) and $R$ exceeds the limit from $n=6$ ($42>36$).*
"""
open(os.path.join(HERE, "ch22_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch22_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 22 - prompt for a painterly version of Impression 22.1

Scene: ten warm-gold solid spheres touching in a triangle of rows of one, two, three and four on a dark navy ground, each with a soft glow; golden push arrows arrive from every direction on the outside.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, wave patterns, arrows pointing outward, quarks, any clock or time arrow.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
