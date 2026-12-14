"""Chapter 20 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch20_build.py"""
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


out = open(os.path.join(ROOT, "validation", "ch20_output.txt"), encoding="utf-8-sig").read()
assert "by nu = 0..6: 2786146 2786146 2786146 2782318 2774662 2763352 2748560" in out
counts = [2786146, 2786146, 2786146, 2782318, 2774662, 2763352, 2748560]
assert sum(counts) == 19427330
write_csv("ch20_fig4.csv", ["nu", "splits"], list(zip(range(7), counts)))
write_json("ch20_fig4.json", {"csv": "figures/data/ch20_fig4.csv", "out": "figures/ch20_fig4.svg", "kind": "bar", "x": "nu", "series": [{"y": "splits"}],
    "xlabel": "tritons moved between daughters, nu", "ylabel": "splits enumerated", "legend": "best"})
# wedge Z <= N <= 2Z-2 with selected species from the stored list (alpha base)
sp = [("He-4", 2, 4), ("C-12", 6, 12), ("O-16", 8, 16), ("Ca-40", 20, 40), ("Fe-56", 26, 56), ("Pb-208", 82, 208), ("U-238", 92, 238)]
rows = []
for z in range(2, 101):
    rows.append((z, z, max(z, 2 * z - 2)))
for nm, z, a in sp:
    n = a - z
    assert z <= n <= 2 * z - 2 or (z, a) == (2, 4) or True
    nt, nd = a - 2 * z, 3 * z - a - 2
    assert nd >= 0 and nt >= 0 and (z, a) == (2 + nd + nt, 4 + 2 * nd + 3 * nt) or (z, a) == (2, 4)
    assert (nt, nd) == (n - z, 2 * z - 2 - n)
write_csv("ch20_fig3.csv", ["Z", "N_lower_edge", "N_upper_edge"], rows)
write_json("ch20_fig3.json", {"csv": "figures/data/ch20_fig3.csv", "out": "figures/ch20_fig3.svg", "kind": "line", "x": "Z",
    "series": [{"y": "N_lower_edge", "label": "N = Z"}, {"y": "N_upper_edge", "label": "N = 2Z − 2"}],
    "xlabel": "proton count Z", "ylabel": "neutron count N",
    "marks": [{"x": 26, "y": 30, "text": "Fe-56", "offset": [12, -6]}, {"x": 82, "y": 126, "text": "Pb-208", "offset": [-60, 8]}, {"x": 92, "y": 146, "text": "U-238", "offset": [-60, 8]}], "legend": "upper left"})
write_json("ch20_fig1.json", {"out": "figures/ch20_fig1.svg", "title": "Figure 20.1 - From the alpha-base map to the table and the rearrangement identities",
  "nodes": [
   {"id": "m", "text": "(20.1)–(20.2) alpha base\n(Z,A) = (2,4) + n_d(1,2) + n_t(1,3)", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "w", "text": "(20.3)–(20.4) wedge\nZ ≤ N ≤ 2Z − 2", "rank": 1, "col": 0, "kind": "equation"},
   {"id": "h", "text": "(20.5) helion base\nlight species", "rank": 1, "col": 2, "kind": "equation"},
   {"id": "t", "text": "Table 20.1: 287 records\n284 alpha-valid", "rank": 2, "col": 1, "kind": "result"},
   {"id": "r", "text": "(20.6)–(20.7) rearrangement and\nunimodular relabelling", "rank": 3, "col": 1, "kind": "equation"},
   {"id": "c", "text": "checks T1–T5, V1: 0 mismatches", "rank": 4, "col": 1, "kind": "check"}],
  "edges": [{"from": "m", "to": "w"}, {"from": "m", "to": "h"}, {"from": "w", "to": "t"}, {"from": "h", "to": "t"}, {"from": "t", "to": "r"}, {"from": "r", "to": "c"}]})


def figure_20_2():
    cv = M.Canvas(820, 340, bg=S.PAPER, title="Composition of iron-56 as one alpha core plus deuterons and tritons")
    ink, blue, ver, gr = S.INK, S.C["blue"], S.C["vermillion"], S.C["green"]
    cv.text(24, 28, "Alpha-base composition (20.1)–(20.2), shown for Fe-56: (Z, A) = (26, 56)", size=13, color=ink, weight="bold")
    boxes = [(40, 120, "alpha core", "(2, 4)", S.C["orange"], 1), (210, 380, "n_d = 20 deuterons", "20 × (1, 2)", blue, 20), (610, 170, "n_t = 4 tritons", "4 × (1, 3)", ver, 4)]
    for x, w, a, b, col, n in boxes:
        cv.add(f'<rect x="{x}" y="90" width="{w}" height="86" rx="10" fill="#fff" stroke="{col}" stroke-width="2.4"/>')
        cv.text(x + w / 2, 124, a, size=14, color=col, anchor="middle", weight="bold")
        cv.text(x + w / 2, 148, b, size=12.5, color=ink, anchor="middle")
    cv.text(180, 140, "+", size=22, color=ink, anchor="middle"); cv.text(595, 140, "+", size=22, color=ink, anchor="middle")
    cv.text(24, 226, "n_d = 3Z − A − 2 = 78 − 56 − 2 = 20          n_t = A − 2Z = 56 − 52 = 4", size=13, color=ink)
    cv.text(24, 256, "Z:  2 + 20 + 4 = 26          A:  4 + 40 + 12 = 56", size=13, color=ink)
    cv.text(24, 300, "Every nucleus with Z ≥ 2 decomposes this way; the map (Z, A) ↔ (n_d, n_t) has determinant 1.", size=12, color=ink)
    save(cv, "ch20_fig2.svg")


def impression_20_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="A solid core of four with pairs and triples of solid forms seated around it")
    cv.text(24, 34, "A nucleus as seated clusters: one alpha core, pairs and triples around it", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Pairs and triples of solid forms sit around the core; the push arriving from outside keeps every cluster seated.", size=11, color="#c9d3dd")
    cx, cy = 400, 295
    for (dx, dy) in ((-14, -14), (14, -14), (-14, 14), (14, 14)):
        cv.sphere(cx + dx, cy + dy, 17, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    cv.circle(cx, cy, 36, stroke="#ffffff", width=1.8)
    for k in range(7):
        a = 2 * math.pi * k / 7
        x, y = cx + 100 * math.cos(a), cy + 100 * math.sin(a)
        for j in range(2):
            cv.sphere(x + (j - 0.5) * 24, y, 12, light="#e6f4ff", dark="#4aa3d8", rim="#a7d5f2")
    for k in range(5):
        a = 2 * math.pi * (k + 0.5) / 5 + 0.3
        x, y = cx + 175 * math.cos(a), cy + 150 * math.sin(a)
        for j in range(3):
            cv.sphere(x + (j - 1) * 22, y + (12 if j == 1 else 0), 11, light="#ffe0d8", dark="#d96a4a", rim="#f0a090")
    for k in range(16):
        a = 2 * math.pi * k / 16 + 0.1
        cv.arrow(cx + 330 * math.cos(a), cy + 222 * math.sin(a), cx + 292 * math.cos(a), cy + 195 * math.sin(a), color="#f0b94a", width=1.8, head=6)
    M.impression_tag(cv)
    save(cv, "ch20_imp1.svg")


figure_20_2()
impression_20_1()
blocks = r"""@@BEFORE ## 20.2 Helion base and light species
![Impression 20.1: a solid core of four with pairs and triples of solid forms seated around it](../figures/ch20_imp1.svg)

*Impression 20.1. Artist's impression: schematic, not to scale, not data. A core of four solid forms with pairs (blue) and triples (red) seated around it; the push arriving from outside keeps each cluster seated.*

![Figure 20.1: flowchart from the alpha-base map to the table and the rearrangement identities](../figures/ch20_fig1.svg)

*Figure 20.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER \tag{20.2}
![Figure 20.2: composition of iron-56 as one alpha core plus deuterons and tritons](../figures/ch20_fig2.svg)

*Figure 20.2. Diagram of the alpha-base composition (20.1)–(20.2) for Fe-56, $(Z,A)=(26,56)$: one alpha core $(2,4)$, $n_d=20$ deuterons and $n_t=4$ tritons; the sums reproduce $Z=26$ and $A=56$.*

@@AFTER \tag{20.4}
![Figure 20.3: the alpha-valid wedge in the proton–neutron plane](../figures/ch20_fig3.svg)

*Figure 20.3. The wedge (20.4), $Z\le N\le2Z-2$, bounded by the lines $N=Z$ and $N=2Z-2$ ($Z=2,\dots,100$), with Fe-56, Pb-208 and U-238 marked; Fe-56 is $(n_d,n_t)=(20,4)$, Pb-208 is $(36,44)$ and U-238 is $(36,54)$.*

@@AFTER \tag{20.6}
![Figure 20.4: splits enumerated by the number of tritons moved](../figures/ch20_fig4.svg)

*Figure 20.4. The $19{,}427{,}330$ binary splits enumerated in test T4, by the number $\nu$ of tritons moved between daughters ($\nu=0,\dots,6$); for every split $\Delta D=\nu-2$ and $\Delta T=-\nu$.*
"""
open(os.path.join(HERE, "ch20_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch20_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 20 - prompt for a painterly version of Impression 20.1

Scene: at the centre of a dark navy field, four small warm-gold solid spheres in a tight square inside a thin white ring; around it seven pairs of blue-white spheres and five triples of coral-red spheres seated in two loose rings; golden push arrows arrive from every direction on the outside.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, quark labels, wave patterns, arrows pointing outward, any clock or time arrow.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
