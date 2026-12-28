#!/usr/bin/env python3
"""Write the shared foundations block (Release/PAPER_FOUNDATIONS.md, sections 1-8) into every
public paper as <section id="foundations">, placed directly after the scope section.

Idempotent: an existing foundations section is replaced. Section 9 (how the conflicts were
settled) stays in the source file and is linked, not copied. Run before build_site.py.
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Release" / "PAPER_FOUNDATIONS.md"
SITE = ROOT / "Release" / "HTML_SDT_Website"
REPO_URL = "https://github.com/Randomdistro/sdt-engine/blob/main/Release/PAPER_FOUNDATIONS.md"
SECTION_RE = re.compile(r'<section id="foundations".*?</section>\n?', re.S)
SCOPE_RE = re.compile(r'(<section id="scope".*?</section>\n?)', re.S)


def inline(text: str) -> str:
    out = html.escape(text, quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"\*(.+?)\*", r"<em>\1</em>", out)
    out = re.sub(r"`(.+?)`", r"<code>\1</code>", out)
    return out


def render(markdown: str) -> str:
    lines = markdown.splitlines()
    parts: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line or line == "---":
            i += 1
            continue
        if line.startswith("## "):
            parts.append(f"<h3>{inline(line[3:])}</h3>")
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, body = rows[0], rows[1:]
            table = ['<table class="foundations-table"><thead><tr>']
            table += [f"<th>{inline(c)}</th>" for c in head]
            table.append("</tr></thead><tbody>")
            for row in body:
                table.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>")
            table.append("</tbody></table>")
            parts.append("".join(table))
        elif line.startswith("- "):
            items = []
            while i < len(lines) and (lines[i].startswith("- ") or lines[i].startswith("  ")):
                if lines[i].startswith("- "):
                    items.append(lines[i][2:].strip())
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            parts.append("<ul>" + "".join(f"<li>{inline(t)}</li>" for t in items) + "</ul>")
        else:
            para = [line]
            i += 1
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("|", "- ", "## ", "---")):
                para.append(lines[i].strip())
                i += 1
            parts.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(parts)


def build_section() -> str:
    text = SOURCE.read_text(encoding="utf-8")
    start = text.index("## 1. Ontology")
    end = text.index("## 9.")
    naming = re.search(r"\*\*Naming\.\*\*.*?(?=\n\n)", text, re.S).group(0)
    body = render(naming + "\n\n" + text[start:end])
    return (
        '<section id="foundations" class="foundations">'
        '<span class="paper-kicker">Foundations</span>'
        "<h2>Foundations of Spatial Displacement Theory</h2>\n"
        "<p>Every paper in this corpus rests on the same ontology, axioms, laws, inputs and "
        "evidence labels, stated once below. The paper's own definitions follow and add to "
        "them; they do not replace them. How each conflict among the source documents was "
        f'settled is recorded in <a href="{REPO_URL}">PAPER_FOUNDATIONS.md</a> §9.</p>\n'
        f"{body}\n</section>\n"
    )


def main() -> int:
    section = build_section()
    papers = sorted(SITE.glob("paper-*.html"))
    changed = 0
    for path in papers:
        text = path.read_text(encoding="utf-8")
        stripped = SECTION_RE.sub("", text)
        if not SCOPE_RE.search(stripped):
            print(f"FAIL  {path.name}: no scope section")
            return 1
        updated = SCOPE_RE.sub(lambda m: m.group(1) + section, stripped, count=1)
        if updated != text:
            path.write_text(updated, encoding="utf-8")
            changed += 1
    print(f"foundations written into {len(papers)} papers ({changed} changed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
