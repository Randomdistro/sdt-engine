"""Figure 11.3 (conversion of surfaces) and Impression 11.1 (one push on the surfaces of seven rungs).
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch11_fig3_and_imp1.py
Numbers in the figures are the executed values of validation/ch11_output.txt.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import sb_motifs as M  # noqa: E402
import sb_style as S  # noqa: E402

H_LOCK = 2.268662e39  # E3
R_INT = 1.539660e-15
L_P = 1.616255e-35


def figure_11_3():
    cv = M.Canvas(820, 330, bg=S.PAPER, title="Conversion of surfaces: the interaction disc against the surface of a spation")
    ink = S.INK
    cv.text(24, 28, "A pair presents a disc; gravity is the same law on a spation", size=13, color=ink, weight="bold")
    # left: disc of radius R_int
    cv.circle(150, 165, 92, fill="#e8f1fa", stroke=S.C["blue"], width=2)
    cv.line(150, 165, 150 + 92 * math.cos(math.radians(-40)), 165 + 92 * math.sin(math.radians(-40)), color=S.C["blue"], width=1.4)
    cv.text(168, 142, "R_int", size=13, color=S.C["blue"])
    cv.text(150, 170, "π R_int²", size=15, color=ink, anchor="middle")
    cv.text(150, 285, "interaction disc", size=12, color=ink, anchor="middle")
    cv.text(150, 302, "R_int = √(R_lock r_e) = 1.539660e-15 m", size=10.5, color=S.C["grey"], anchor="middle")
    # middle: the factor
    cv.text(335, 160, "÷", size=34, color=ink, anchor="middle")
    # right: sphere of radius l_P
    g = "sph"
    cv.defs.append(f'<radialGradient id="{g}" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="#fff4dc"/><stop offset="1" stop-color="{S.C["orange"]}"/></radialGradient>')
    cv.add(f'<circle cx="500" cy="165" r="46" fill="url(#{g})" stroke="{S.C["orange"]}" stroke-width="2"/>')
    cv.add(f'<ellipse cx="500" cy="165" rx="46" ry="14" fill="none" stroke="{S.C["orange"]}" stroke-width="1" stroke-dasharray="4 3"/>')
    cv.line(500, 165, 500 + 46 * math.cos(math.radians(-40)), 165 + 46 * math.sin(math.radians(-40)), color=ink, width=1.2)
    cv.text(528, 142, "ℓ_P", size=13, color=ink)
    cv.text(500, 232, "4π ℓ_P²", size=15, color=ink, anchor="middle")
    cv.text(500, 285, "surface of a spation", size=12, color=ink, anchor="middle")
    cv.text(500, 302, "ℓ_P = 1.616255e-35 m (stored)", size=10.5, color=S.C["grey"], anchor="middle")
    # result
    cv.add(f'<rect x="610" y="92" width="190" height="150" rx="8" fill="{S.SOFT}" stroke="{S.C["vermillion"]}" stroke-width="1.5"/>')
    cv.text(705, 118, "H = π R_int² / (4π ℓ_P²)", size=12, color=ink, anchor="middle")
    cv.text(705, 140, "= R_lock r_e / (4 ℓ_P²)", size=12, color=ink, anchor="middle")
    cv.text(705, 172, f"{H_LOCK:.6e}", size=15, color=S.C["vermillion"], anchor="middle", weight="bold")
    cv.text(705, 198, "F_C / F_grav of the pair", size=11, color=ink, anchor="middle")
    cv.text(705, 218, "factor 4: disc against sphere", size=11, color=S.C["grey"], anchor="middle")
    cv.text(24, 322, "Not to scale: the two radii differ by a factor 9.5e19.", size=10.5, color=S.C["grey"])
    assert abs(R_INT / L_P - 9.5258e19) / 9.5258e19 < 1e-3
    with open(os.path.join(ROOT, "figures", "ch11_fig3.svg"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(cv.svg())
    print("ch11_fig3 written")


def impression_11_1():
    W, H = 800, 560
    cv = M.Canvas(W, H, bg="#101c2c", title="One push arriving on the surfaces of seven nested structures")
    cx, cy = 280, 318
    # (name, (r/l_P)^2 executed in E2)
    rungs = [("spation", "1"), ("electron exclusion surface", "3.170e28"), ("proton exclusion surface", "4.753e30"),
             ("proton boundary R_p", "2.710e39"), ("interaction radius R_int", "9.075e39"),
             ("hydrogen c-boundary r_e", "3.040e40"), ("hydrogen route a0", "1.072e49")]
    radii = [12 + k * 29 for k in range(7)]  # equal steps in rank order (not a radius scale)
    fills = ["#f0b94a", "#e89a3c", "#d97c3a", "#b8604a", "#8a4f6a", "#4f5f8f", "#2c5d8f"]
    cv.glow(cx, cy, 280, "#2c5d8f", 0.30)
    for k in range(6, -1, -1):
        cv.circle(cx, cy, radii[k], fill=fills[k], stroke="#e6edf5", width=1.2, opacity=0.92)
    n = 18
    for k, col in ((6, "#f0b94a"), (3, "#f0b94a"), (0, "#ffffff")):
        for i in range(n):
            th = 2 * math.pi * (i + 0.5) / n
            dx, dy = math.cos(th), math.sin(th)
            r_in = radii[k] + 3
            r_out = radii[k] + 38
            cv.arrow(cx + r_out * dx, cy + r_out * dy, cx + r_in * dx, cy + r_in * dy, color=col, width=1.4, head=6)
    cv.text(24, 34, "The same push lands on whatever surface a structure presents", size=14, color="#ffffff", weight="bold")
    cv.text(24, 54, "Rungs drawn at equal spacing in rank order; the true radii span 24.5 orders of magnitude", size=11, color="#c9d3dd")
    cv.text(560, 112, "rung", size=11, color="#c9d3dd", weight="bold")
    cv.text(735, 112, "(r / l_P)^2", size=11, color="#c9d3dd", weight="bold", anchor="end")
    for k, (nm, ar) in enumerate(rungs):
        y = 140 + k * 34
        cv.add(f'<rect x="530" y="{y - 12}" width="16" height="16" rx="3" fill="{fills[k]}" stroke="#e6edf5" stroke-width="0.8"/>')
        cv.text(556, y + 1, nm, size=12, color="#e6edf5")
        cv.text(775, y + 1, ar, size=12, color="#e6edf5", anchor="end")
    for i, line in enumerate(["Arrows are drawn on three rungs", "(inner, middle, outer). The same number", "of arrivals lands on each, so the", "density of the push per unit area", "rises inward."]):
        cv.text(530, 400 + 17 * i, line, size=11, color="#c9d3dd")
    M.impression_tag(cv)
    with open(os.path.join(ROOT, "figures", "ch11_imp1.svg"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(cv.svg())
    print("ch11_imp1 written")


if __name__ == "__main__":
    figure_11_3()
    impression_11_1()
