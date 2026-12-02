"""Chapter 19 graphics and text blocks. Run from the repository root:  python Textbook_Showcase/figures/impressions_src/ch19_build.py"""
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


out = open(os.path.join(ROOT, "validation", "ch19_output.txt"), encoding="utf-8-sig").read()
for tok in ("-1.9972e-02", "-2.8960e-02", "-5.9917e-02", "(Z,N) = (2,2): engine 6 ; exact 4", "0.782333555", "1.292581313"):
    assert tok in out, tok
mn, mp = 939.56542194, 938.27208943


def shift_eV(m):
    return -(mp * m + m * m / 2 / 1e6) / mn


for m, v in ((0.020, -0.019972), (0.029, -0.028960), (0.060, -0.059917)):
    assert abs(shift_eV(m) - v) < 1e-6, (m, shift_eV(m))
write_csv("ch19_fig2.csv", ["channel_mass_eV", "endpoint_shift_eV"], [(m / 1000, shift_eV(m / 1000)) for m in range(0, 71, 5)])
write_json("ch19_fig2.json", {"csv": "figures/data/ch19_fig2.csv", "out": "figures/ch19_fig2.svg", "kind": "line", "x": "channel_mass_eV",
    "series": [{"y": "endpoint_shift_eV", "label": "equation (19.4)"}],
    "xlabel": "channel mass m_chi (eV)", "ylabel": "endpoint shift (eV)",
    "marks": [{"x": 0.02, "y": shift_eV(0.02), "text": "0.020: -0.019972", "offset": [10, 10]}, {"x": 0.029, "y": shift_eV(0.029), "text": "0.029: -0.028960", "offset": [10, 10]}, {"x": 0.06, "y": shift_eV(0.06), "text": "0.060: -0.059917", "offset": [-120, -24]}], "legend": "upper right"})
ex = lambda z, n: min(3 * z, 3 * n, z * n)
en = lambda z, n: 3 * min(z, n)
assert [ex(1, 1), ex(1, 2), ex(2, 1), ex(2, 2)] == [1, 2, 2, 4] and [en(1, 1), en(1, 2), en(2, 1), en(2, 2)] == [3, 3, 3, 6]
assert all(ex(z, n) == en(z, n) for z in range(1, 13) for n in range(1, 13) if max(z, n) >= 3)
write_csv("ch19_fig4.csv", ["Z", "exact_maximum", "engine_contact_capacity"], [(z, ex(z, 2), en(z, 2)) for z in range(1, 9)])
write_json("ch19_fig4.json", {"csv": "figures/data/ch19_fig4.csv", "out": "figures/ch19_fig4.svg", "kind": "line", "x": "Z",
    "series": [{"y": "exact_maximum", "label": "exact maximum (19.5), N = 2"}, {"y": "engine_contact_capacity", "label": "engine 3 min(Z, N), N = 2"}],
    "xlabel": "proton count Z", "ylabel": "contacts", "legend": "lower right"})
write_json("ch19_fig1.json", {"out": "figures/ch19_fig1.svg", "title": "Figure 19.1 - From the conversion ledger to the contact graph of a converting neutron",
  "nodes": [
   {"id": "l", "text": "(19.1) conversion ledger\nenergy and momentum", "rank": 0, "col": 1, "kind": "premise"},
   {"id": "q", "text": "(19.2)–(19.3) Q and the endpoint\nQ = 0.782333555 MeV", "rank": 1, "col": 0, "kind": "equation"},
   {"id": "s", "text": "(19.4) endpoint shift with channel mass\n< 1e-7 of Q", "rank": 2, "col": 0, "kind": "equation"},
   {"id": "g", "text": "(19.5) contact graph, degree ≤ 3\nTable 19.1 fixtures", "rank": 1, "col": 2, "kind": "equation"},
   {"id": "c", "text": "engine capacity 3 min(Z,N)\nvs exact for Z,N ≤ 2", "rank": 2, "col": 2, "kind": "result"},
   {"id": "k", "text": "checks T1–T4, V1–V2", "rank": 3, "col": 1, "kind": "check"}],
  "edges": [{"from": "l", "to": "q"}, {"from": "l", "to": "g"}, {"from": "q", "to": "s"}, {"from": "g", "to": "c"}, {"from": "s", "to": "k"}, {"from": "c", "to": "k"}]})


def figure_19_2():
    cv = M.Canvas(820, 330, bg=S.PAPER, title="Contact graph of an alpha ring before and after one neutron converts")
    ink, blue, ver = S.INK, S.C["blue"], S.C["vermillion"]
    cv.text(24, 28, "Contact graph of the alpha ring p–n–p–n before and after one neutron converts (Table 19.1)", size=13, color=ink, weight="bold")
    for (cx, title, gone) in ((210, "before", False), (610, "after: n becomes p", True)):
        pts = {"p1": (cx - 90, 120), "n1": (cx + 90, 120), "p2": (cx + 90, 220), "n2": (cx - 90, 220)}
        edges = [("p1", "n1"), ("n1", "p2"), ("p2", "n2"), ("n2", "p1")]
        for a, b in edges:
            lost = gone and "n2" in (a, b)
            cv.line(*pts[a], *pts[b], color=ver if lost else ink, width=2.4, dash="6 5" if lost else None)
        for k, (x, y) in pts.items():
            isn = k.startswith("n")
            if gone and k == "n2":
                cv.add(f'<circle cx="{x}" cy="{y}" r="20" fill="#cfe8ff" stroke="{blue}" stroke-width="2.4"/>')
                cv.text(x, y + 5, "p", size=13, color=blue, anchor="middle", weight="bold")
            else:
                cv.add(f'<circle cx="{x}" cy="{y}" r="20" fill="{"#fff4dc" if isn else "#cfe8ff"}" stroke="{S.C["orange"] if isn else blue}" stroke-width="2.4"/>')
                cv.text(x, y + 5, "n" if isn else "p", size=13, color=ink, anchor="middle", weight="bold")
        cv.text(cx, 270, title, size=12.5, color=ink, anchor="middle", weight="bold")
    cv.text(610, 296, "2 contacts lost, 2 survive, daughter holds up to 3, 1 re-formed", size=11.5, color=ink, anchor="middle")
    cv.text(210, 296, "4 contacts, degree 2 at every vertex", size=11.5, color=ink, anchor="middle")
    save(cv, "ch19_fig3.svg")


def impression_19_1():
    cv = M.Canvas(800, 520, bg="#101c2c", title="A solid form leaving a ring of four with two lighter forms departing")
    cv.text(24, 34, "A neutron seat converts: the ring keeps its other contacts", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "The converting form sheds contacts it can no longer hold and releases two light outgoing forms; the others stay seated.", size=11, color="#c9d3dd")
    cx, cy = 340, 270
    for (dx, dy, hot) in ((-70, -70, False), (70, -70, False), (70, 70, False), (-70, 70, True)):
        cv.glow(cx + dx, cy + dy, 90, "#E69F00" if not hot else "#56B4E9", 0.22)
        cv.sphere(cx + dx, cy + dy, 52, light="#fff3cc" if not hot else "#e6f4ff", dark="#e0a030" if not hot else "#4aa3d8", rim="#f0c060" if not hot else "#a7d5f2")
    cv.arrow(cx - 120, cy + 110, cx - 250, cy + 170, color="#ffffff", width=2.4, head=9)
    cv.arrow(cx - 95, cy + 125, cx - 170, cy + 195, color="#c9d3dd", width=1.6, head=7)
    for k in range(12):
        a = 2 * math.pi * k / 12 + 0.2
        cv.arrow(cx + 290 * math.cos(a), cy + 215 * math.sin(a), cx + 250 * math.cos(a), cy + 183 * math.sin(a), color="#f0b94a", width=1.8, head=6)
    M.impression_tag(cv)
    save(cv, "ch19_imp1.svg")


figure_19_2()
impression_19_1()
blocks = r"""Figure 19.3EFORE ## 19.2 Endpoint sensitivity to a channel mass
![Impression 19.1: a solid form leaving a ring of four with two lighter forms departing](../figures/ch19_imp1.svg)

*Impression 19.1. Artist's impression: schematic, not to scale, not data. One of four solid forms in a ring changes seat and sends out two lighter forms; the three that remain stay seated under the push arriving from outside.*

![Figure 19.1: flowchart from the conversion ledger to the contact graph of a converting neutron](../figures/ch19_fig1.svg)

*Figure 19.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

ch19_fig3FTER \tag{19.4}
![Figure 19.2: endpoint shift against channel mass](../figures/ch19_fig2.svg)

*Figure 19.2. The endpoint shift of (19.4) against the channel mass (15 points). The convention values $0.020$, $0.029$ and $0.060\ {\rm eV}/c^2$ give $-0.019972$, $-0.028960$ and $-0.059917\ {\rm eV}$ (test T2).*

ch19_fig3FTER Table 19.1. Registered graph fixtures for converting one neutron.
![Figure 19.3: contact graph of the alpha ring before and after one neutron converts](../figures/ch19_fig3.svg)

*Figure 19.3. Diagram of the last row of Table 19.1: the alpha ring $p$–$n$–$p$–$n$ has four contacts; when one neutron converts, the two contacts it carried are lost, two survive, the daughter can hold up to three, and one is re-formed.*

![Figure 19.4: exact contact maximum and engine capacity for two neutrons](../figures/ch19_fig4.svg)

*Figure 19.4. The exact maximum (19.5) and the engine capacity $3\min(Z,N)$ at $N=2$ for $Z=1,\dots,8$ (test T4): they coincide once $\max(Z,N)\ge3$ and differ at $Z=1$ and $Z=2$ ($2$ against $3$, $4$ against $6$).*
"""
open(os.path.join(HERE, "ch19_blocks.txt"), "w", encoding="utf-8", newline="\n").write(blocks)
open(os.path.join(FIG, "prompts", "ch19_prompt.md"), "w", encoding="utf-8", newline="\n").write(
"""# Chapter 19 - prompt for a painterly version of Impression 19.1

Scene: four warm-gold solid spheres in a square ring on a dark navy ground, with the lower-left sphere recoloured blue-white and moving away to the lower left; one bold white arrow and one thinner pale arrow leave from it; golden push arrows arrive from every direction on the outside.
Style lock: flat, graphic, high-contrast, soft glow, no gradients that imply depth beyond a soft vignette.
Must not appear: field lines, plus or minus signs, wave patterns, quarks, gluons, any clock or time arrow.
Caption to place beside it: "Artist's impression: schematic, not to scale, not data."
""")
