"""Figure 10.3 (diagram of the shadow plane) and Impression 10.1 (two solid spheres in an isotropic arrival).
Run from Git Bash at the repository root:  python Textbook_Showcase/figures/impressions_src/ch10_fig3_and_imp1.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import sb_motifs as M  # noqa: E402
import sb_style as S  # noqa: E402


def lens_area(R1, R2, d):
    if d >= R1 + R2:
        return 0.0
    if d <= abs(R1 - R2):
        return math.pi * min(R1, R2) ** 2
    a1 = math.acos((d * d + R1 * R1 - R2 * R2) / (2 * d * R1))
    a2 = math.acos((d * d + R2 * R2 - R1 * R1) / (2 * d * R2))
    k = (-d + R1 + R2) * (d + R1 - R2) * (d - R1 + R2) * (d + R1 + R2)
    return R1 * R1 * a1 + R2 * R2 * a2 - 0.5 * math.sqrt(max(k, 0.0))


def grid_area(R1, R2, d, n=1500):
    """Independent check of the lens area by a cell count."""
    h = 2.0 * max(R1, R2) / n
    cnt = 0
    x0 = -R1
    for i in range(n):
        x = x0 + (i + 0.5) * (R1 + d + R2) / n
        for j in range(n):
            y = -max(R1, R2) + (j + 0.5) * h
            if x * x + y * y < R1 * R1 and (x - d) ** 2 + y * y < R2 * R2:
                cnt += 1
    return cnt * h * (R1 + d + R2) / n


def figure_10_3():
    R1, R2, u = 1.0, 0.6, 1.1
    A = lens_area(R1, R2, u)
    G = grid_area(R1, R2, u, 700)
    assert abs(A - G) / A < 2e-3, (A, G)  # the plotted lens agrees with an independent cell count
    cv = M.Canvas(820, 360, bg=S.PAPER, title="Shadow plane of two spheres and the overlap of their projected outlines")
    ink = S.INK
    # left: plane perpendicular to the ray
    sc = 105.0
    c1 = (120, 180)
    c2 = (120 + u * sc, 180)
    cv.defs.append(f'<clipPath id="c1"><circle cx="{c1[0]}" cy="{c1[1]}" r="{R1 * sc}"/></clipPath>')
    cv.circle(*c1, R1 * sc, fill="#e8f1fa", stroke=S.C["blue"], width=2)
    cv.circle(*c2, R2 * sc, fill="#fff4dc", stroke=S.C["orange"], width=2)
    cv.add(f'<circle cx="{c2[0]:.1f}" cy="{c2[1]:.1f}" r="{R2 * sc:.1f}" fill="{S.C["vermillion"]}" fill-opacity="0.45" clip-path="url(#c1)"/>')
    for (cx, cy), r, col, nm in ((c1, R1, S.C["blue"], "R₁"), (c2, R2, S.C["orange"], "R₂")):
        cv.line(cx, cy, cx + r * sc * math.cos(math.radians(-130 if nm == "R₁" else -50)), cy + r * sc * math.sin(math.radians(-130 if nm == "R₁" else -50)), color=col, width=1.3)
        cv.circle(cx, cy, 2.5, fill=ink, stroke=ink)
    cv.text(c1[0] - 58, c1[1] - 42, "R₁", size=13, color=S.C["blue"])
    cv.text(c2[0] + 24, c2[1] - 28, "R₂", size=13, color=S.C["orange"])
    cv.line(c1[0], c1[1] + 128, c2[0], c2[1] + 128, color=ink, width=1.2)
    cv.line(c1[0], c1[1] + 120, c1[0], c1[1] + 136, color=ink, width=1.2)
    cv.line(c2[0], c2[1] + 120, c2[0], c2[1] + 136, color=ink, width=1.2)
    cv.text((c1[0] + c2[0]) / 2, c1[1] + 150, "u = r sin γ", size=13, color=ink, anchor="middle")
    cv.text(c1[0] + 70, c1[1] + 4, f"A_ov = {A:.4f}", size=12, color=S.C["vermillion"], anchor="middle")
    cv.text(30, 28, "Plane perpendicular to the ray", size=13, color=ink, weight="bold")
    cv.text(30, 46, "(R₁, R₂, u) = (1, 0.6, 1.1); A_ov from (10.2)", size=11, color=S.C["grey"])
    # right: side view
    ox, oy, r = 470, 215, 280
    g = math.radians(24)
    cv.line(ox, oy, ox + r + 60, oy, color=S.C["grey"], width=1.0, dash="5 4")
    cv.circle(ox, oy, 26, fill="#fff4dc", stroke=S.C["orange"], width=2)
    cv.circle(ox + r, oy, 52, fill="#e8f1fa", stroke=S.C["blue"], width=2)
    ex, ey = ox + 330 * math.cos(g), oy - 330 * math.sin(g)
    cv.line(ox, oy, ex, ey, color=ink, width=1.6)
    cv.arrow(ox + 250 * math.cos(g), oy - 250 * math.sin(g), ex, ey, color=ink, width=1.6)
    fx = ox + r * math.cos(g) * math.cos(g)
    fy = oy - r * math.cos(g) * math.sin(g)
    cv.line(ox + r, oy, fx, fy, color=S.C["vermillion"], width=2.0)
    cv.text(ox + r + 10, oy - 50, "body 1", size=12, color=S.C["blue"])
    cv.text(ox - 22, oy + 48, "target (body 2)", size=12, color=S.C["orange"])
    cv.text(ox + 110, oy + 34, "axis, distance r", size=11, color=S.C["grey"])
    cv.text(ex - 40, ey - 8, "ray n at angle γ", size=11, color=ink)
    cv.text(fx + 8, (fy + oy) / 2 + 2, "u", size=13, color=S.C["vermillion"])
    cv.text(ox + 62, oy - 8, "γ", size=13, color=ink)
    cv.text(440, 28, "Side view", size=13, color=ink, weight="bold")
    cv.text(440, 46, "u is the distance of body 1 from the ray; the ray carries cos γ", size=11, color=S.C["grey"])
    with open(os.path.join(ROOT, "figures", "ch10_fig3.svg"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(cv.svg())
    print("ch10_fig3: lens area", round(A, 6), "cell count", round(G, 6))


def impression_10_1():
    W, H = 760, 440
    cv = M.Canvas(W, H, bg="#101c2c", title="Two solid spheres in an isotropic arrival of content")
    cA, rA = (250, 220), 62
    cB, rB = (510, 220), 62
    cv.glow(380, 220, 330, "#2c5d8f", 0.35)
    N = 40
    for (cx, cy), (ox, oy), rr, orr in ((cA, cB, rA, rB), (cB, cA, rB, rA)):
        for k in range(N):
            th = 2 * math.pi * (k + 0.5) / N
            dx, dy = math.cos(th), math.sin(th)
            shadowed = M.ray_hits_circle(cx, cy, dx, dy, ox, oy, orr)
            if shadowed:
                continue
            x1, y1 = cx + (rr + 70) * dx, cy + (rr + 70) * dy
            x2, y2 = cx + (rr + 7) * dx, cy + (rr + 7) * dy
            cv.arrow(x1, y1, x2, y2, color="#f0b94a", width=1.8, head=7)
    # tangent boundaries of each shadow (faint)
    for (cx, cy), (ox, oy), orr in ((cA, cB, rB), (cB, cA, rA)):
        base = math.atan2(oy - cy, ox - cx)
        half = math.asin(orr / math.hypot(ox - cx, oy - cy))
        for s in (-1, 1):
            a = base + s * half
            cv.line(cx + 66 * math.cos(a), cy + 66 * math.sin(a), cx + 190 * math.cos(a), cy + 190 * math.sin(a), color="#9fc7ea", width=1.0, dash="4 4", opacity=0.7)
    cv.sphere(*cA, rA, light="#f6e6c6", dark="#8c6137", rim="#2b1d10")
    cv.sphere(*cB, rB, light="#d6e6f7", dark="#3d6a99", rim="#10243a")
    cv.text(380, 214, "removed", size=11, color="#cfe3f5", anchor="middle")
    cv.text(380, 229, "directions", size=11, color="#cfe3f5", anchor="middle")
    cv.text(250, 372, "body 2 (target)", size=12, color="#f6e6c6", anchor="middle")
    cv.text(510, 372, "body 1", size=12, color="#d6e6f7", anchor="middle")
    cv.text(380, 40, "Fewer arrivals reach the facing sides, so each body is pushed toward the other", size=14, color="#ffffff", anchor="middle", weight="bold")
    M.impression_tag(cv)
    with open(os.path.join(ROOT, "figures", "ch10_imp1.svg"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(cv.svg())
    print("ch10_imp1 written")


if __name__ == "__main__":
    figure_10_3()
    impression_10_1()
