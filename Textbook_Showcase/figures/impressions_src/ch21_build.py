"""Chapter 21 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch21_build.py"""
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


out = open(os.path.join(ROOT, "validation", "ch21_output.txt"), encoding="utf-8-sig").read()
nuc = [("He-4", 2, 2, 4, 4), ("C-12", 6, 6, 18, 8), ("O-16", 8, 8, 24, 10), ("Ca-40", 20, 20, 60, 22), ("Fe-56", 26, 30, 78, 32), ("Pb-208", 82, 126, 246, 128)]
for nm, z, n, cap, ei in nuc:
    cap_f = min(3 * z, 3 * n, z * n); ei_f = n + 2
    assert cap_f == cap and ei_f == ei, nm
    assert f"{nm:<6} Z={z:>2} N={n:>3} : capacity {cap:>3} ; E_int {ei:>3}" in out or f"capacity {cap:>3} ; E_int {ei:>3}" in out, nm
write_csv("ch21_fig2.csv", ["A", "capacity", "internal_contacts"], [(z + n, cap, ei) for nm, z, n, cap, ei in nuc])
write_json("ch21_fig2.json", {"csv": "figures/data/ch21_fig2.csv", "out": "figures/ch21_fig2.svg", "kind": "line", "x": "A",
    "series": [{"y": "capacity", "label": "capacity min(3Z, 3N, ZN)"}, {"y": "internal_contacts", "label": "internal contacts N + 2 (21.4)"}],
    "xlabel": "mass number A (He-4, C-12, O-16, Ca-40, Fe-56, Pb-208)", "ylabel": "contacts", "legend": "upper left"})
d = lambda th: 4 * math.sin(math.radians(th) / 2)
assert abs(d(60) - 2) < 1e-12 and abs(d(90) - 2 * math.sqrt(2)) < 1e-12 and d(50) < 2
write_csv("ch21_fig4.csv", ["angle_deg", "neutron_separation", "contact_distance"], [(a, d(a), 2) for a in range(30, 121, 5)])
write_json("ch21_fig4.json", {"csv": "figures/data/ch21_fig4.csv", "out": "figures/ch21_fig4.svg", "kind": "line", "x": "angle_deg",
    "series": [{"y": "neutron_separation", "label": "neutron separation 4 sin(θ/2)"}, {"y": "contact_distance", "label": "contact distance 2"}],
    "xlabel": "bend angle of n–p–n (degrees)", "ylabel": "separation (unit radius)",
    "marks": [{"x": 50, "y": d(50), "text": "50°: overlap", "offset": [-20, -26]}, {"x": 60, "y": 2, "text": "60°: touch", "offset": [8, -26]}, {"x": 90, "y": d(90), "text": "90°: 2.828", "offset": [8, -22]}], "legend": "lower right"})
write_json("ch21_fig1.json", {"out": "figures/ch21_fig1.svg", "title": "Figure 21.1 - From the contact graph to the capacity, the module ledger and the geometry",
  "nodes": [
   {"id": "g", "text": "unlike-pair rule, degree cap 3\nbipartite contact graph", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "c", "text": "(21.1)–(21.3) exact capacity\nmin(3Z, 3N, ZN)", "rank": 1, "col": 0, "kind": "equation"},
   {"id": "m", "text": "(21.4) module contacts N + 2\nTable 21.1 slack", "rank": 2, "col": 0, "kind": "equation"},
   {"id": "e", "text": "Table 21.2 geometry\nbent n–p–n, shells", "rank": 1, "col": 2, "kind": "result"},
   {"id": "k", "text": "checks T1–T4, V1–V2", "rank": 3, "col": 1, "kind": "check"}],
  "edges": [{"from": "g", "to": "c"}, {"from": "g", "to": "e"}, {"from": "c", "to": "m"}, {"from": "m", "to": "k"}, {"from": "e", "to": "k"}]})


def figure_21_3():
    cv = M.Canvas(820, 330, bg=S.PAPER, title="A neutron-proton-neutron triple at three bend angles")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "Bent n–p–n: the two neutrons touch at 60° and overlap below it (Table 21.2)", size=13, color=ink, weight="bold")
    s = 38.0
    for cx, ang, verdict, col in ((140, 90, "90°: valid, 2 unlike contacts", S.C["green"]), (410, 60, "60°: the neutrons touch", S.C["orange"]), (680, 50, "50°: the neutrons overlap", ver)):
        py = 120
        half = math.radians(ang) / 2
        n1 = (cx - 2 * s * math.sin(half), py + 2 * s * math.cos(half))
        n2 = (cx + 2 * s * math.sin(half), py + 2 * s * math.cos(half))
        cv.add(f'<circle cx="{cx}" cy="{py}" r="{s}" fill="#cfe8ff" stroke="{blue}" stroke-width="2.4"/>')
        for (x, y) in (n1, n2):
            cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s}" fill="#fff4dc" stroke="{S.C["orange"]}" stroke-width="2.4"/>')
        cv.text(cx, py + 5, "p", size=14, color=blue, anchor="middle", weight="bold")
        cv.text(n1[0], n1[1] + 5, "n", size=14, color=ink, anchor="middle", weight="bold"); cv.text(n2[0], n2[1] + 5, "n", size=14, color=ink, anchor="middle", weight="bold")
        cv.text(cx, 296, verdict, size=12, color=col, anchor="middle", weight="bold")
    save(cv, "ch21_fig3.svg")


def impression_21_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="A central solid form with three neighbouring forms seated on its slots")
    cv.text(24, 34, "Three slots: each solid form holds at most three unlike neighbours", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "A proton seats up to three neutrons in contact and a neutron up to three protons; the push arriving from outside keeps them seated.", size=11, color="#c9d3dd")
    cx, cy, r = 400, 300, 62
    cv.glow(cx, cy, 120, "#56B4E9", 0.25)
    cv.sphere(cx, cy, r, light="#e6f4ff", dark="#4aa3d8", rim="#a7d5f2")
    for k in range(3):
        a = math.radians(-90 + 120 * k)
        x, y = cx + 2 * r * math.cos(a), cy + 2 * r * math.sin(a)
        cv.glow(x, y, 100, "#E69F00", 0.22)
        cv.sphere(x, y, r, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    for k in range(18):
        a = 2 * math.pi * k / 18 + 0.1
        cv.arrow(cx + 330 * math.cos(a), cy + 228 * math.sin(a), cx + 292 * math.cos(a), cy + 200 * math.sin(a), color="#f0b94a", width=1.8, head=6)
    M.impression_tag(cv)
    save(cv, "ch21_imp1.svg")


figure_21_3()
impression_21_1()
blocks = r"""@@BEFORE ## 21.2 Module contacts inside the capacity
![Impression 21.1: a central solid form with three neighbouring forms seated on its slots](../figures/ch21_imp1.svg)

*Impression 21.1. Artist's impression: schematic, not to scale, not data. A proton (blue) with three neutrons (gold) touching it, one on each of its three slots; the push arriving from outside keeps them seated.*

![Figure 21.1: flowchart from the contact graph to the capacity, the module ledger and the geometry](../figures/ch21_fig1.svg)

*Figure 21.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER Table 21.1. Capacity and grammar contact ledger for six nuclei.
![Figure 21.2: capacity and internal contacts against mass number for six nuclei](../figures/ch21_fig2.svg)

*Figure 21.2. The capacity and the internal contacts of Table 21.1 against mass number for He-4, C-12, O-16, Ca-40, Fe-56 and Pb-208 (test T2). The two coincide at He-4 and separate with growing slack.*

@@AFTER Table 21.2. Executed geometric classifications.
![Figure 21.3: a neutron-proton-neutron triple at three bend angles](../figures/ch21_fig3.svg)

*Figure 21.3. Diagram of the bent n–p–n rows of Table 21.2 for unit-radius solids: at $90^\circ$ the neutrons are $2\sqrt2$ apart, at $60^\circ$ they touch and at $50^\circ$ they overlap.*

![Figure 21.4: neutron separation against bend angle](../figures/ch21_fig4.svg)

*Figure 21.4. The neutron separation $4\sin(\theta/2)$ against the bend angle of the n–p–n triple (19 points, $30^\circ$ to $120^\circ$) with the contact distance $2$; the curves cross at $60^\circ$ (test T3).*
"""
open(os.path.join(HERE, "ch21_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch21_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 21 - prompt for a painterly version of Impression 21.1

Scene: a blue-white solid sphere at the centre of a dark navy field with three warm-gold solid spheres touching it at 120-degree spacing, each with a soft glow; golden push arrows arrive from every direction on the outside.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, quark labels, wave patterns, arrows pointing outward, any clock or time arrow.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
