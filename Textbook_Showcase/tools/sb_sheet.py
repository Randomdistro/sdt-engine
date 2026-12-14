"""Contact sheet for the render check: all graphics of one chapter on one page, screenshot by headless Edge.

Usage (Git Bash, repo root):  python Textbook_Showcase/tools/sb_sheet.py ch10
Writes the sheet and PNG into the session scratchpad given by environment variable SB_SCRATCH (or %TEMP%), and
prints the PNG path, which is then inspected.
"""
import glob
import os
import subprocess
import sys

import sb_style as S

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def main(chap):
    figs = sorted(glob.glob(S.path("figures", f"{chap}_*.svg")))
    if not figs:
        raise SystemExit(f"no figures for {chap}")
    scratch = os.environ.get("SB_SCRATCH") or os.environ.get("TEMP") or "."
    os.makedirs(scratch, exist_ok=True)
    html = os.path.join(scratch, f"{chap}_sheet.html")
    png = os.path.join(scratch, f"{chap}_sheet.png")
    cells = []
    for f in figs:
        cells.append(f'<div style="border:1px solid #ccc;margin:6px;padding:6px;width:640px;float:left;background:#fff">'
                     f'<div style="font:12px sans-serif;color:#333">{os.path.basename(f)}</div>'
                     f'<img src="file:///{f.replace(os.sep, "/")}" style="max-width:630px"></div>')
    with open(html, "w", encoding="utf-8") as fh:
        fh.write("<html><body style='background:#eee;margin:0'>" + "".join(cells) + "</body></html>")
    rows = (len(figs) + 1) // 2
    height = max(500, rows * 520)
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", f"--screenshot={png}", f"--window-size=1360,{height}",
                    "file:///" + html.replace(os.sep, "/")], check=False, capture_output=True, timeout=120)
    print(png if os.path.exists(png) else "SCREENSHOT FAILED")


if __name__ == "__main__":
    main(sys.argv[1])
