"""Chapter 23 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch23_build.py"""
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


out = open(os.path.join(ROOT, "validation", "ch23_output.txt"), encoding="utf-8-sig").read()
for tok in ("B =   2.2246 MeV", "B =   8.4818 MeV", "B =   7.7180 MeV", "B =  28.2960 MeV", "B/A = 1.1123", "B/A = 2.8273", "B/A = 2.5727", "B/A = 7.0740",
            "bulk-law radius 1.4763 fm", "contact diameter 2 R_p = 1.6828 fm", "stored measured R_He = 1.6755 fm", "S_n(t) = B_t - B_d = 6.257230", "S_n(4He) = B_a - B_h = 20.578010"):
    assert tok in out, tok
# binding per nucleon by species (1 d, 2 t, 3 He-3, 4 He-4)
write_csv("ch23_fig2.csv", ["species_index", "B_per_A_MeV"], [(1, 1.1123), (2, 2.8273), (3, 2.5727), (4, 7.0740)])
write_json("ch23_fig2.json", {"csv": "figures/data/ch23_fig2.csv", "out": "figures/ch23_fig2.svg", "kind": "bar", "x": "species_index", "series": [{"y": "B_per_A_MeV"}],
    "xlabel": "species (1 = d, 2 = t, 3 = He-3, 4 = He-4)", "ylabel": "binding per nucleon B/A (MeV)"})
# bulk radius law
eta = math.pi / math.sqrt(18)
Rp = 0.8414
Rb = lambda A: Rp * (A / eta) ** (1 / 3)
assert abs(Rb(4) - 1.4763) < 5e-5 and abs(Rb(8) / Rb(1) - 2) < 1e-12
write_csv("ch23_fig4.csv", ["A", "bulk_radius_fm"], [(a, Rb(a)) for a in range(1, 209, 7)] + [(4, Rb(4))])
rows = sorted([(a, Rb(a)) for a in range(1, 209, 7)] + [(4, Rb(4))])
write_csv("ch23_fig4.csv", ["A", "bulk_radius_fm"], rows)
write_json("ch23_fig4.json", {"csv": "figures/data/ch23_fig4.csv", "out": "figures/ch23_fig4.svg", "kind": "line", "x": "A",
    "series": [{"y": "bulk_radius_fm", "label": "R(A) = R_p (A/η)^(1/3), equation (23.4)"}],
    "xlabel": "mass number A", "ylabel": "radius (fm)",
    "marks": [{"x": 4, "y": Rb(4), "text": "A = 4: 1.4763 fm", "offset": [12, 8]}], "legend": "upper left"})
write_json("ch23_fig1.json", {"out": "figures/ch23_fig1.svg", "title": "Figure 23.1 - From the mass difference to binding per contact, separation energy and radius",
  "nodes": [
   {"id": "b", "text": "(23.1) binding as a mass difference\nB(Z,N)", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "e", "text": "Table 23.1 energy per contact\nd, t, He-3, He-4", "rank": 1, "col": 0, "kind": "result"},
   {"id": "s", "text": "(23.2)–(23.3) separation energies\nS_n = B(Z,N) − B(Z,N−1)", "rank": 1, "col": 2, "kind": "equation"},
   {"id": "r", "text": "(23.4) bulk radius\nR(A) = R_p (A/η)^(1/3)", "rank": 2, "col": 0, "kind": "equation"},
   {"id": "h", "text": "(23.5)–(23.8) stability contract\nQ = B_L + B_H − B_P", "rank": 2, "col": 2, "kind": "equation"},
   {"id": "k", "text": "checks T1–T3, V1", "rank": 3, "col": 1, "kind": "check"}],
  "edges": [{"from": "b", "to": "e"}, {"from": "b", "to": "s"}, {"from": "e", "to": "r"}, {"from": "s", "to": "h"}, {"from": "r", "to": "k"}, {"from": "h", "to": "k"}]})


def figure_23_3():
    cv = M.Canvas(820, 320, bg=S.PAPER, title="Separation energy as a difference of binding energies")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "Separation energy (23.2): the neutron comes off a nucleus of binding B(Z,N)", size=13, color=ink, weight="bold")
    for cx, lab, sub, B in ((190, "(Z, N)", "binding B(Z,N)", True), (600, "(Z, N−1)  +  n", "binding B(Z,N−1)  +  free neutron", False)):
        pass
    cv.add(f'<circle cx="170" cy="150" r="60" fill="#fff4dc" stroke="{S.C["orange"]}" stroke-width="2.4"/>')
    cv.text(170, 156, "(Z, N)", size=16, color=ink, anchor="middle", weight="bold")
    cv.text(170, 238, "binding B(Z,N)", size=12.5, color=ink, anchor="middle")
    cv.arrow(250, 150, 410, 150, color=ver, width=3.4, head=11)
    cv.text(330, 135, "S_n = B(Z,N) − B(Z,N−1)", size=12.5, color=ver, anchor="middle", weight="bold")
    cv.add(f'<circle cx="520" cy="150" r="52" fill="#fff4dc" stroke="{S.C["orange"]}" stroke-width="2.4"/>')
    cv.text(520, 156, "(Z, N−1)", size=15, color=ink, anchor="middle", weight="bold")
    cv.add(f'<circle cx="680" cy="150" r="24" fill="#cfe8ff" stroke="{blue}" stroke-width="2.4"/>')
    cv.text(680, 156, "n", size=14, color=ink, anchor="middle", weight="bold")
    cv.text(600, 238, "binding B(Z,N−1)   +   free neutron", size=12.5, color=ink, anchor="middle")
    cv.text(24, 290, "executed: S_n(d) = 2.224566,  S_n(t) = 6.257230,  S_n(He-4) = 20.578010 MeV", size=12.5, color=ink)
    save(cv, "ch23_fig3.svg")


def impression_23_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="A tight cluster of four solid forms with the push arriving from outside and one form drawn off")
    cv.text(24, 34, "Binding: the work to take a form out of a seated cluster", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "A seated cluster of four and a separate form removed from it; the push from outside holds the cluster together.", size=11, color="#c9d3dd")
    cx, cy, r = 330, 300, 46
    for dx, dy in ((-r * 0.95, -r * 0.95), (r * 0.95, -r * 0.95), (-r * 0.95, r * 0.95), (r * 0.95, r * 0.95)):
        cv.glow(cx + dx, cy + dy, r * 1.7, "#E69F00", 0.22)
        cv.sphere(cx + dx, cy + dy, r, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    cv.glow(640, 300, 70, "#56B4E9", 0.3)
    cv.sphere(640, 300, 32, light="#e6f4ff", dark="#4aa3d8", rim="#a7d5f2")
    for k in range(16):
        a = 2 * math.pi * k / 16 + 0.1
        cv.arrow(cx + 300 * math.cos(a), cy + 205 * math.sin(a), cx + 260 * math.cos(a), cy + 178 * math.sin(a), color="#f0b94a", width=1.8, head=6)
    M.impression_tag(cv)
    save(cv, "ch23_imp1.svg")


figure_23_3()
impression_23_1()
blocks = r"""@@BEFORE ## 23.2 Energy per contact across four configurations
![Impression 23.1: a tight cluster of four solid forms with one form drawn off and the push arriving from outside](../figures/ch23_imp1.svg)

*Impression 23.1. Artist's impression: schematic, not to scale, not data. A tightly seated cluster of four solid forms (gold) and a single form (blue) removed from it; the push arriving from outside holds the cluster together.*

![Figure 23.1: flowchart from the mass difference to binding per contact, separation energy and radius](../figures/ch23_fig1.svg)

*Figure 23.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER Table 23.1. Binding values and registered graph counts.
![Figure 23.2: binding per nucleon for four species](../figures/ch23_fig2.svg)

*Figure 23.2. The binding per nucleon of Table 23.1 for the deuteron ($1.1123$), triton ($2.8273$), He-3 ($2.5727$) and He-4 ($7.0740$ MeV), from test T1.*

@@AFTER \tag{23.2}
![Figure 23.3: separation energy as a difference of binding energies](../figures/ch23_fig3.svg)

*Figure 23.3. Diagram of (23.2): removing one neutron from $(Z,N)$ leaves $(Z,N-1)$ and a free neutron, and the energy required is $B(Z,N)-B(Z,N-1)$. The executed values are $S_n(d)=2.224566$, $S_n(t)=6.257230$ and $S_n({}^4{\rm He})=20.578010$ MeV (test T2).*

@@AFTER \tag{23.4}
![Figure 23.4: bulk radius against mass number](../figures/ch23_fig4.svg)

*Figure 23.4. The bulk radius law (23.4) with the stored $R_p=0.8414$ fm and $\eta=\pi/\sqrt{18}$ for $A=1,\dots,204$ (30 points). At $A=4$ the law gives $1.4763$ fm, the contact diameter $2R_p$ gives $1.6828$ fm and the stored measured value is $1.6755$ fm (test T3).*
"""
open(os.path.join(HERE, "ch23_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch23_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 23 - prompt for a painterly version of Impression 23.1

Scene: four warm-gold solid spheres in a tight square on a dark navy ground, each with a soft glow; one blue-white sphere to the right, separated from the cluster; golden push arrows arriving from every direction toward the cluster from outside.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, springs or strings between the spheres, arrows pointing outward, quarks, any clock or time arrow.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
