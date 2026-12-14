"""House style of the edition's graphics: one palette, one set of line weights, deterministic SVG output.

Palette: Okabe-Ito (colour-blind safe). Every SVG carries a light background rectangle so that it renders
the same in any Markdown viewer. Text in matplotlib figures is converted to paths (svg.fonttype 'path'), so the
files do not depend on installed fonts.
"""
import os

INK = "#1b2733"
GRID = "#d9dee3"
PAPER = "#ffffff"
SOFT = "#f3f5f7"
C = {
    "blue": "#0072B2",
    "orange": "#E69F00",
    "sky": "#56B4E9",
    "green": "#009E73",
    "vermillion": "#D55E00",
    "purple": "#CC79A7",
    "yellow": "#F0E442",
    "grey": "#6b7785",
}
CYCLE = [C["blue"], C["vermillion"], C["green"], C["orange"], C["purple"], C["sky"], C["grey"]]

# node kinds of flowcharts/diagrams: (fill, stroke)
KIND = {
    "premise": ("#e8f1fa", C["blue"]),
    "equation": ("#fff4dc", C["orange"]),
    "check": ("#e3f5ee", C["green"]),
    "result": ("#fbe6dc", C["vermillion"]),
    "note": (SOFT, C["grey"]),
}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # Textbook_Showcase/


def path(*parts):
    return os.path.join(ROOT, *parts)


def apply_matplotlib():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update(
        {
            "svg.fonttype": "path",
            "svg.hashsalt": "sdt-edition",
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "axes.edgecolor": INK,
            "axes.labelcolor": INK,
            "xtick.color": INK,
            "ytick.color": INK,
            "text.color": INK,
            "axes.grid": True,
            "grid.color": GRID,
            "grid.linewidth": 0.6,
            "axes.linewidth": 0.9,
            "lines.linewidth": 1.6,
            "axes.prop_cycle": matplotlib.cycler(color=CYCLE),
            "figure.facecolor": PAPER,
            "axes.facecolor": PAPER,
            "savefig.facecolor": PAPER,
            "legend.frameon": False,
        }
    )
    return plt
