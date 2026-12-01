"""Motif library for diagrams and artist's impressions (hand-authored SVG, deterministic).

Content rules of the edition's impressions: push arrows only (no pull or attraction glyphs), no field lines or
wavefunction clouds, no charge glyphs, matter drawn solid, no time arrow, no quarks. Every impression carries the
caption line "Artist's impression - schematic, not to scale, not data" inside the image.
"""
import math
from xml.sax.saxutils import escape

FONT = "DejaVu Sans, Arial, sans-serif"


class Canvas:
    def __init__(self, w, h, bg="#ffffff", title=""):
        self.w, self.h, self.parts, self.defs, self._id = w, h, [], [], 0
        self.bg, self.title = bg, title

    def uid(self, stem):
        self._id += 1
        return f"{stem}{self._id}"

    def add(self, s):
        self.parts.append(s)

    def sphere(self, cx, cy, r, light="#f4e3c1", dark="#9b6b3c", rim="#3b2a18"):
        g = self.uid("sph")
        self.defs.append(
            f'<radialGradient id="{g}" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="{light}"/>'
            f'<stop offset="1" stop-color="{dark}"/></radialGradient>')
        self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{g})" stroke="{rim}" stroke-width="1.2"/>')

    def glow(self, cx, cy, r, color="#56B4E9", opacity=0.35):
        g = self.uid("glw")
        self.defs.append(
            f'<radialGradient id="{g}"><stop offset="0" stop-color="{color}" stop-opacity="{opacity}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')
        self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{g})"/>')

    def arrow(self, x1, y1, x2, y2, color="#E69F00", width=2.0, head=7.0):
        """A push arrow: the head is at (x2, y2), the direction of the push."""
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
        px, py = -math.sin(a) * head * 0.45, math.cos(a) * head * 0.45
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')
        self.add(f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>')

    def line(self, x1, y1, x2, y2, color="#ffffff", width=1.0, dash=None, opacity=1.0):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"{d} opacity="{opacity}"/>')

    def circle(self, cx, cy, r, fill="none", stroke="#ffffff", width=1.0, opacity=1.0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" opacity="{opacity}"{d}/>')

    def text(self, x, y, s, size=12, color="#ffffff", anchor="start", weight="normal", opacity=1.0):
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
                 f'font-weight="{weight}" opacity="{opacity}">{escape(s)}</text>')

    def svg(self):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img">')
        t = f"<title>{escape(self.title)}</title>" if self.title else ""
        return (head + t + "<defs>" + "".join(self.defs) + "</defs>" + f'<rect width="100%" height="100%" fill="{self.bg}"/>'
                + "".join(self.parts) + "</svg>\n")


def impression_tag(cv, color="#c9d3dd"):
    cv.text(14, cv.h - 12, "Artist's impression - schematic, not to scale, not data", size=11, color=color)


def ray_hits_circle(ox, oy, dx, dy, cx, cy, r):
    """True if the ray from (ox, oy) in direction (dx, dy) (unit) meets the circle (cx, cy, r) ahead of the origin."""
    t = (cx - ox) * dx + (cy - oy) * dy
    if t <= 0:
        return False
    px, py = ox + t * dx, oy + t * dy
    return (px - cx) ** 2 + (py - cy) ** 2 < r * r
