"""Render a layered flowchart / mechanism diagram from a JSON spec to SVG.

Usage (Git Bash, repo root):
    python Textbook_Showcase/tools/sb_diagram.py figures/specs/ch10_fig4.json
    python Textbook_Showcase/tools/sb_diagram.py --selftest

Spec: { "out": "figures/ch10_fig4.svg", "title": "...", "nodes": [{"id": "a", "text": "line1\\nline2",
        "rank": 0, "col": 0, "kind": "premise|equation|check|result|note"}], "edges": [{"from": "a", "to": "b",
        "label": "optional"}] }
Layout: rank = row (top to bottom); col = horizontal slot inside the row (may be fractional). Boxes are sized from
their text. The renderer refuses a layout in which two boxes overlap or an edge crosses a box it does not end on.
"""
import json
import sys
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

import sb_style as S

CHAR_W = 6.9  # px per character at 12 px sans-serif (conservative)
LINE_H = 16
PAD_X = 14
PAD_Y = 9
GAP_X = 34
GAP_Y = 52
MARGIN = 18


def layout(spec):
    nodes = {n["id"]: dict(n) for n in spec["nodes"]}
    for n in nodes.values():
        lines = n["text"].split("\n")
        n["lines"] = lines
        n["w"] = max(len(l) for l in lines) * CHAR_W + 2 * PAD_X
        n["h"] = len(lines) * LINE_H + 2 * PAD_Y
    ranks = sorted({n["rank"] for n in nodes.values()})
    colw = max(n["w"] for n in nodes.values()) + GAP_X
    row_h = {r: max(n["h"] for n in nodes.values() if n["rank"] == r) for r in ranks}
    y = MARGIN + (22 if spec.get("title") else 0)
    ypos = {}
    for r in ranks:
        ypos[r] = y
        y += row_h[r] + GAP_Y
    for n in nodes.values():
        n["cx"] = MARGIN + colw / 2 + n.get("col", 0) * colw
        n["x"] = n["cx"] - n["w"] / 2
        n["y"] = ypos[n["rank"]] + (row_h[n["rank"]] - n["h"]) / 2
    width = max(n["x"] + n["w"] for n in nodes.values()) + MARGIN
    height = y - GAP_Y + MARGIN
    return nodes, width, height


def seg_hits_box(p, q, n, eps=0.5):
    """True if the segment p-q passes through the interior of node box n."""
    x0, y0, x1, y1 = n["x"] + eps, n["y"] + eps, n["x"] + n["w"] - eps, n["y"] + n["h"] - eps
    steps = 200
    for i in range(1, steps):
        t = i / steps
        x = p[0] + (q[0] - p[0]) * t
        y = p[1] + (q[1] - p[1]) * t
        if x0 < x < x1 and y0 < y < y1:
            return True
    return False


def boxes_overlap(a, b):
    return not (a["x"] + a["w"] <= b["x"] or b["x"] + b["w"] <= a["x"] or a["y"] + a["h"] <= b["y"] or b["y"] + b["h"] <= a["y"])


def edge_points(a, b):
    """Anchor points on the facing sides of boxes a and b."""
    if b["y"] >= a["y"] + a["h"]:
        return (a["cx"], a["y"] + a["h"]), (b["cx"], b["y"])
    if a["y"] >= b["y"] + b["h"]:
        return (a["cx"], a["y"]), (b["cx"], b["y"] + b["h"])
    if b["cx"] > a["cx"]:
        return (a["x"] + a["w"], a["y"] + a["h"] / 2), (b["x"], b["y"] + b["h"] / 2)
    return (a["x"], a["y"] + a["h"] / 2), (b["x"] + b["w"], b["y"] + b["h"] / 2)


def render(spec):
    nodes, width, height = layout(spec)
    ids = list(nodes)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if boxes_overlap(nodes[a], nodes[b]):
                raise SystemExit(f"layout error: boxes {a} and {b} overlap")
    out = []
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" height="{height:.0f}" viewBox="0 0 {width:.0f} {height:.0f}" role="img">')
    if spec.get("title"):
        out.append(f"<title>{escape(spec['title'])}</title>")
    out.append('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
               f'<path d="M0,0 L10,5 L0,10 z" fill="{S.INK}"/></marker></defs>')
    out.append(f'<rect width="100%" height="100%" fill="{S.PAPER}"/>')
    if spec.get("title"):
        out.append(f'<text x="{MARGIN}" y="{MARGIN + 4}" font-family="DejaVu Sans, Arial, sans-serif" font-size="13" font-weight="bold" fill="{S.INK}">{escape(spec["title"])}</text>')
    for e in spec["edges"]:
        a, b = nodes[e["from"]], nodes[e["to"]]
        p, q = edge_points(a, b)
        for k, n in nodes.items():
            if k in (e["from"], e["to"]):
                continue
            if seg_hits_box(p, q, n):
                raise SystemExit(f"layout error: edge {e['from']}->{e['to']} crosses box {k}")
        out.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{S.INK}" stroke-width="1.3" marker-end="url(#ah)"/>')
        if e.get("label"):
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            lw = len(e["label"]) * 6.2 + 8
            out.append(f'<rect x="{mx - lw / 2 + 4:.1f}" y="{my - 9:.1f}" width="{lw:.1f}" height="16" fill="{S.PAPER}"/>')
            out.append(f'<text x="{mx + 4:.1f}" y="{my + 3:.1f}" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.5" fill="{S.INK}">{escape(e["label"])}</text>')
    for n in nodes.values():
        fill, stroke = S.KIND.get(n.get("kind", "note"), S.KIND["note"])
        out.append(f'<rect x="{n["x"]:.1f}" y="{n["y"]:.1f}" width="{n["w"]:.1f}" height="{n["h"]:.1f}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        for i, line in enumerate(n["lines"]):
            ty = n["y"] + PAD_Y + LINE_H * (i + 0.75)
            out.append(f'<text x="{n["cx"]:.1f}" y="{ty:.1f}" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="12" fill="{S.INK}">{escape(line)}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n", nodes


def selftest():
    spec = {
        "title": "known",
        "nodes": [
            {"id": "a", "text": "premise", "rank": 0, "col": 0, "kind": "premise"},
            {"id": "b", "text": "equation\n(1.1)", "rank": 1, "col": 0, "kind": "equation"},
            {"id": "c", "text": "check", "rank": 2, "col": 0, "kind": "check"},
        ],
        "edges": [{"from": "a", "to": "b"}, {"from": "b", "to": "c", "label": "T1"}],
    }
    svg, nodes = render(spec)
    ET.fromstring(svg)  # well-formed
    a, b, c = nodes["a"], nodes["b"], nodes["c"]
    p, q = edge_points(a, b)
    assert abs(p[1] - (a["y"] + a["h"])) < 1e-9 and abs(q[1] - b["y"]) < 1e-9, "edge anchors are not on the box sides"
    assert a["y"] + a["h"] < b["y"] < c["y"], "ranks are not ordered top to bottom"
    # refusal on a known-bad layout: an edge that must cross a box
    bad = {"nodes": [{"id": "a", "text": "a", "rank": 0, "col": 0}, {"id": "m", "text": "m", "rank": 1, "col": 0},
                     {"id": "c", "text": "c", "rank": 2, "col": 0}], "edges": [{"from": "a", "to": "c"}]}
    try:
        render(bad)
    except SystemExit as ex:
        assert "crosses" in str(ex)
    else:
        raise AssertionError("a crossing edge was not refused")
    ov = {"nodes": [{"id": "a", "text": "a", "rank": 0, "col": 0}, {"id": "b", "text": "b", "rank": 0, "col": 0}], "edges": []}
    try:
        render(ov)
    except SystemExit as ex:
        assert "overlap" in str(ex)
    else:
        raise AssertionError("overlapping boxes were not refused")
    print("sb_diagram selftest: well-formed SVG, anchors on box sides, rank order, crossing edge and overlapping boxes refused")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        selftest()
        sys.exit(0)
    for p in sys.argv[1:]:
        with open(S.path(p), encoding="utf-8") as fh:
            spec = json.load(fh)
        svg, _ = render(spec)
        with open(S.path(spec["out"]), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(svg)
        print(f"{p}: {len(spec['nodes'])} nodes, {len(spec['edges'])} edges -> {spec['out']}")
