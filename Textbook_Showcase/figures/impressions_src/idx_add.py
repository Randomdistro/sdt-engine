"""Append rows for one chapter to FIGURE_INDEX.md and the Record REGISTER.md.
Usage: python idx_add.py N  "kind|label|type|file|source" ...   (kind: row text pieces separated by |)
Paths are resolved from the repository root; rows go before the closing paragraph of FIGURE_INDEX.md.
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
n = int(sys.argv[1])
rows = [r.split("|") for r in sys.argv[2:]]
fi = os.path.join(ROOT, "Textbook_Showcase", "FIGURE_INDEX.md")
rg = os.path.join(ROOT, "Textbook_Showcase_Record", "REGISTER.md")
s = open(fi, encoding="utf-8").read()
marker = "\nThe pilot contact sheet"
assert s.count(marker) == 1 or "\nThe contact sheets" in s
tail_marker = marker if marker in s else "\nThe contact sheets"
new = "".join(f"| {n} | {r[0]} | {r[1]} | `{r[2]}` |\n" for r in rows if f"| {n} | {r[0]} |" not in s)
head, tail = s.split(tail_marker, 1)
s = head.rstrip("\n") + "\n" + new + tail_marker + tail
open(fi, "w", encoding="utf-8", newline="\n").write(s)
g = open(rg, encoding="utf-8").read()
m2 = "\nOutput-of-record check counts after the figure-data tests"
assert g.count(m2) == 1
newg = "".join(f"| {n} | {r[0]} | {r[1]} | {os.path.basename(r[2])} | {r[3] if len(r) > 3 else ''} |\n" for r in rows if f"| {n} | {r[0]} |" not in g)
h2, t2 = g.split(m2, 1)
g = h2.rstrip("\n") + "\n" + newg + m2 + t2
open(rg, "w", encoding="utf-8", newline="\n").write(g)
print("index rows added:", len(rows))
