"""Chapter 24 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch24_build.py"""
import csv, json, math, os, re, sys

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


out = open(os.path.join(ROOT, "validation", "ch24_output.txt"), encoding="utf-8-sig").read()


def parse(label):
    m = re.search(r"^\s+" + re.escape(label) + r"\s+(I1=.*)$", out, re.M)
    assert m, label
    vals = dict((k, float(v)) for k, v in re.findall(r"I(\d)=(\S+)", m.group(1)))
    return [0.0 if abs(vals[str(l)]) <= 1e-12 else vals[str(l)] for l in range(1, 7)]


solids = [("tetrahedron", "tetra"), ("cube", "cube"), ("octahedron", "octa"), ("icosahedron", "icosa")]
data = {k: parse(n) for n, k in solids}
assert data["tetra"][2] > 0.55 and data["tetra"][0] == 0 and data["tetra"][1] == 0
assert data["cube"][2] == 0 and data["cube"][3] > 0.25 and data["icosa"][4] == 0 and data["icosa"][5] > 0.4
write_csv("ch24_fig3.csv", ["rank_l"] + [k for _, k in solids], [(l + 1,) + tuple(data[k][l] for _, k in solids) for l in range(6)])
write_json("ch24_fig3.json", {"csv": "figures/data/ch24_fig3.csv", "out": "figures/ch24_fig3.svg", "kind": "bar", "x": "rank_l",
    "series": [{"y": "tetra", "label": "tetrahedron"}, {"y": "cube", "label": "cube"}, {"y": "octa", "label": "octahedron"}, {"y": "icosa", "label": "icosahedron"}],
    "xlabel": "multipole rank l", "ylabel": "rotation-invariant content I_l", "legend": "upper left"})
mods = [("accidental (Q = 0)", "accidental"), ("alpha ring", "alpha_ring"), ("pair", "pair"), ("bent triton 90deg", "bent_triton")]
md = {k: parse(n) for n, k in mods}
assert md["alpha_ring"][1] > 0.2 and md["alpha_ring"][2] == 0 and md["bent_triton"][2] > 0.4 and md["pair"][0] == 0 and md["accidental"][1] == 0
write_csv("ch24_fig4.csv", ["rank_l"] + [k for _, k in mods], [(l + 1,) + tuple(md[k][l] for _, k in mods) for l in range(6)])
write_json("ch24_fig4.json", {"csv": "figures/data/ch24_fig4.csv", "out": "figures/ch24_fig4.svg", "kind": "bar", "x": "rank_l",
    "series": [{"y": "accidental", "label": "accidental"}, {"y": "alpha_ring", "label": "alpha ring"}, {"y": "pair", "label": "pair"}, {"y": "bent_triton", "label": "bent triton"}],
    "xlabel": "multipole rank l", "ylabel": "rotation-invariant content I_l", "legend": "upper left"})
write_json("ch24_fig1.json", {"out": "figures/ch24_fig1.svg", "title": "Figure 24.1 - From rotation-invariant multipoles to symmetry, cancellation and inversion",
  "nodes": [
   {"id": "i", "text": "(24.1)–(24.3) invariants I_l\nrotation-invariant content", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "s", "text": "Table 24.1 symmetric solids\nfirst nonzero rank 3, 4, 4, 6", "rank": 1, "col": 0, "kind": "result"},
   {"id": "m", "text": "Table 24.2 module sets\nring, pair, bent triton", "rank": 1, "col": 2, "kind": "result"},
   {"id": "a", "text": "(24.4) orientation average\n⟨RQRᵀ⟩ = 0", "rank": 2, "col": 0, "kind": "equation"},
   {"id": "p", "text": "Table 24.3 inversion labels\ninvariant or not", "rank": 2, "col": 2, "kind": "result"},
   {"id": "k", "text": "checks T1–T4, V1", "rank": 3, "col": 1, "kind": "check"}],
  "edges": [{"from": "i", "to": "s"}, {"from": "i", "to": "m"}, {"from": "s", "to": "a"}, {"from": "m", "to": "p"}, {"from": "a", "to": "k"}, {"from": "p", "to": "k"}]})


def figure_24_2():
    cv = M.Canvas(820, 320, bg=S.PAPER, title="First nonzero multipole rank of four symmetric solids")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "First nonzero rank of the invariant content by symmetry (Table 24.1)", size=13, color=ink, weight="bold")
    items = [("tetrahedron", 3, "I1 = I2 = 0"), ("cube", 4, "I1 = I2 = I3 = 0"), ("octahedron", 4, "I1 = I2 = I3 = 0"), ("icosahedron", 6, "I1 … I5 = 0")]
    for k, (nm, rk, sub) in enumerate(items):
        x = 40 + k * 195
        cv.add(f'<rect x="{x}" y="80" width="170" height="150" rx="10" fill="#fff" stroke="{S.C["orange"]}" stroke-width="2.4"/>')
        cv.text(x + 85, 112, nm, size=14, color=ink, anchor="middle", weight="bold")
        cv.text(x + 85, 168, f"l = {rk}", size=34, color=ver, anchor="middle", weight="bold")
        cv.text(x + 85, 200, sub, size=11.5, color=ink, anchor="middle")
        cv.text(x + 85, 222, "", size=10, color=ink)
    cv.text(24, 270, "the more symmetric the solid, the higher the first rank that carries content", size=12.5, color=ink)
    cv.text(24, 296, "all lower-rank content is zero to within 1e-12 under the registered normalization", size=12.5, color=ink)
    save(cv, "ch24_fig2.svg")


def impression_24_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="A symmetric ring of solid forms seen from several orientations")
    cv.text(24, 34, "Orientation washes out structure: a ring seen from three directions", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "The same four-form ring turned to three orientations; its average over orientation has no direction left in it.", size=11, color="#c9d3dd")
    for cx, sx in ((160, 1.0), (400, 0.62), (640, 0.25)):
        for k in range(4):
            a = math.pi / 4 + k * math.pi / 2
            x, y = cx + 70 * math.cos(a) * sx, 300 + 70 * math.sin(a)
            cv.glow(x, y, 46, "#E69F00", 0.2)
            cv.sphere(x, y, 26, light="#fff3cc", dark="#e0a030", rim="#f0c060")
    for k in range(14):
        a = 2 * math.pi * k / 14 + 0.1
        cv.arrow(400 + 385 * math.cos(a), 300 + 205 * math.sin(a), 400 + 345 * math.cos(a), 300 + 180 * math.sin(a), color="#f0b94a", width=1.6, head=6)
    M.impression_tag(cv)
    save(cv, "ch24_imp1.svg")


figure_24_2()
impression_24_1()
blocks = r"""@@BEFORE ## 24.2 Symmetry and the first nonzero rank
![Impression 24.1: a symmetric ring of solid forms seen from several orientations](../figures/ch24_imp1.svg)

*Impression 24.1. Artist's impression: schematic, not to scale, not data. One ring of four solid forms shown at three orientations, from face-on to nearly edge-on; the push arriving from outside is the same from every direction.*

![Figure 24.1: flowchart from rotation-invariant multipoles to symmetry, cancellation and inversion](../figures/ch24_fig1.svg)

*Figure 24.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

@@AFTER \tag{24.3}
![Figure 24.2: first nonzero multipole rank of four symmetric solids](../figures/ch24_fig2.svg)

*Figure 24.2. Diagram of the symmetry rule behind Table 24.1: the first rank with content is 3 for the tetrahedron, 4 for the cube and the octahedron and 6 for the icosahedron (test T1).*

@@AFTER Table 24.1. Multipole content through rank 6.
![Figure 24.3: multipole content of four symmetric solids by rank](../figures/ch24_fig3.svg)

*Figure 24.3. The invariant content $I_l$ for $l=1,\dots,6$ of the four solids of Table 24.1 (test T1); values at most $10^{-12}$ are drawn as zero.*

@@AFTER Table 24.2. Rank content for three module point sets.
![Figure 24.4: multipole content of four module point sets by rank](../figures/ch24_fig4.svg)

*Figure 24.4. The invariant content $I_l$ for $l=1,\dots,6$ of the accidental set, the alpha ring, the pair and the bent triton (test T2). The alpha ring has $I_3=0$ and the bent triton carries odd ranks.*
"""
open(os.path.join(HERE, "ch24_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch24_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 24 - prompt for a painterly version of Impression 24.1

Scene: three side-by-side views of the same ring of four warm-gold solid spheres on a dark navy ground, the left view face-on (a square), the middle view tilted (a squashed rhombus), the right view nearly edge-on (a thin line); a ring of golden push arrows arrives evenly from every direction around all three.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, probability clouds, spin arrows, quarks, any clock or time arrow.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
