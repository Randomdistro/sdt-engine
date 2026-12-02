"""Draw data figures from instrument CSV files.

Usage (from Git Bash, repo root):
    python Textbook_Showcase/tools/sb_figs.py figures/specs/ch10_fig1.json [more specs ...]
    python Textbook_Showcase/tools/sb_figs.py --selftest

A spec is a JSON file:
{ "csv": "figures/data/ch10_fig1.csv", "out": "figures/ch10_fig1.svg", "kind": "line" | "bar",
  "x": "d", "series": [{"y": "A", "label": "..."}], "xlabel": "...", "ylabel": "...",
  "logx": false, "logy": false, "marks": [{"x": 1, "y": 1.2, "text": "..."}], "size": [6.4, 3.8] }
Paths are relative to Textbook_Showcase/. The CSV has a header row; every plotted point is a CSV row.
"""
import csv
import json
import sys
import xml.etree.ElementTree as ET

import sb_style as S


def read_csv(rel):
    with open(S.path(rel), newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    return rows


def draw(spec):
    plt = S.apply_matplotlib()
    rows = read_csv(spec["csv"])
    w, h = spec.get("size", [6.4, 3.8])
    fig, ax = plt.subplots(figsize=(w, h))
    xs = [float(r[spec["x"]]) for r in rows]
    npts = 0
    if spec.get("kind", "line") == "bar":
        n = len(spec["series"])
        width = 0.8 / n
        labels = [r[spec["x"]] for r in rows]
        for k, s in enumerate(spec["series"]):
            ys = [float(r[s["y"]]) for r in rows]
            ax.bar([i + (k - (n - 1) / 2) * width for i in range(len(rows))], ys, width, label=s.get("label"))
            npts += len(ys)
        ax.set_xticks(range(len(rows)))
        labels = spec.get("xticklabels", labels)
        ax.set_xticklabels(labels, rotation=spec.get("rotate", 0), ha="right" if spec.get("rotate") else "center")
    else:
        for s in spec["series"]:
            ys = [float(r[s["y"]]) for r in rows if r[s["y"]] != ""]
            xv = [float(r[spec["x"]]) for r in rows if r[s["y"]] != ""]
            style = s.get("style", "-")
            ax.plot(xv, ys, style, label=s.get("label"), marker=s.get("marker"), markersize=3.5)
            npts += len(ys)
    for m in spec.get("marks", []):
        ax.plot([m["x"]], [m["y"]], "o", color=S.C["vermillion"], markersize=5, zorder=5)
        ax.annotate(m["text"], (m["x"], m["y"]), textcoords="offset points", xytext=m.get("offset", (8, 8)), fontsize=8.5)
    if spec.get("logx"):
        ax.set_xscale("log")
    if spec.get("logy"):
        ax.set_yscale("log")
    if spec.get("ylim"):
        ax.set_ylim(*spec["ylim"])
    if spec.get("vlines"):
        for v in spec["vlines"]:
            ax.axvline(v["x"], color=S.C["grey"], linestyle="--", linewidth=1.0)
            lo, hi = ax.get_ylim()
            ypos = lo + (hi - lo) * v.get("ypos", 0.97) if not spec.get("logy") else (lo * (hi / lo) ** v.get("ypos", 0.97))
            ax.annotate(v["text"], (v["x"], ypos), textcoords="offset points", xytext=(4, -3), fontsize=8.5, color=S.C["grey"])
    ax.set_xlabel(spec.get("xlabel", ""))
    ax.set_ylabel(spec.get("ylabel", ""))
    if any(s.get("label") for s in spec["series"]):
        ax.legend(fontsize=8.5, loc=spec.get("legend", "best"))
    fig.tight_layout()
    out = S.path(spec["out"])
    fig.savefig(out, format="svg", metadata={"Date": None, "Creator": "sb_figs.py"})
    plt.close(fig)
    return npts, len(rows)


def check_svg(rel):
    root = ET.parse(S.path(rel)).getroot()
    assert root.tag.endswith("svg"), "root element is not svg"
    return root


def selftest():
    import tempfile

    tmp = tempfile.mkdtemp()
    data = "x,y,y2\n" + "\n".join(f"{i / 10},{(i / 10) ** 2},{(i / 10) ** 3}" for i in range(0, 21)) + "\n"
    cpath = tmp + "/known.csv"
    with open(cpath, "w") as fh:
        fh.write(data)
    spec = {
        "csv": cpath,
        "out": tmp + "/known.svg",
        "kind": "line",
        "x": "x",
        "series": [{"y": "y", "label": "x^2"}, {"y": "y2", "label": "x^3"}],
        "marks": [{"x": 1.0, "y": 1.0, "text": "(1, 1)"}],
    }
    # absolute paths pass through os.path.join unchanged
    npts, nrows = draw(spec)
    assert nrows == 21 and npts == 42, (nrows, npts)
    root = check_svg(spec["out"])
    txt = open(spec["out"], encoding="utf-8").read()
    assert "#ffffff" in txt.lower(), "background rectangle missing"
    # known answer: the same spec drawn twice is byte-identical (deterministic output)
    first = open(spec["out"], "rb").read()
    draw(spec)
    assert first == open(spec["out"], "rb").read(), "output is not deterministic"
    print("sb_figs selftest: 21 rows, 42 plotted points, well-formed SVG, white background, deterministic output")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        selftest()
        sys.exit(0)
    for p in sys.argv[1:]:
        with open(S.path(p), encoding="utf-8") as fh:
            spec = json.load(fh)
        npts, nrows = draw(spec)
        check_svg(spec["out"])
        print(f"{p}: {nrows} rows, {npts} plotted points -> {spec['out']}")
