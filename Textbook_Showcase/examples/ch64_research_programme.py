"""Chapter 64 Showcase instrument: path-forward coverage and task register."""
import csv
import re
from pathlib import Path

ROOT = Path("Textbook_Showcase")
FILES = sorted(ROOT.glob("volume_*/ch*.md"))
TASKS = {
    "K": "contact response and constitutive closure",
    "P": "particle routing and persistence",
    "N": "nuclear seating and composite structure",
    "A": "atomic and detector mode response",
    "S": "stellar processing",
    "Z": "state progression and duration",
    "C": "cosmological history and distance",
    "B": "compact boundary closure",
}

def check(name, ok):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
    if not ok:
        raise SystemExit(1)

print("== V1 task graph known answers ==")
edges = {"K": (), "P": ("K",), "N": ("K",), "A": ("K",), "S": ("K",), "Z": ("K",), "C": ("K", "Z"), "B": ("K", "Z")}
check("all task dependencies refer to registered tasks", all(parent in TASKS for parents in edges.values() for parent in parents))

print("\n== T1 reader next-horizon coverage ==")
rows = []
all_text = []
missing = []
for path in FILES:
    text = path.read_text(encoding="utf-8")
    all_text.append(text)
    if "The next horizon" not in text:
        missing.append(path.name)
    for code, name in TASKS.items():
        if re.search(rf"(?<![A-Za-z]){code}(?![A-Za-z])", text):
            rows.append((path.stem, code, name))
print(f"reader chapters: {len(FILES)} ; chapters with a next-horizon section: {len(FILES) - len(missing)}")
check("every reader chapter states a future derivation route", not missing)
present = {row[1] for row in rows}
check("all eight closure tasks appear in the edition", present == set(TASKS))
out = ROOT / "sources" / "RESEARCH_PROGRAMME.csv"
out.parent.mkdir(parents=True, exist_ok=True)
with out.open("w", encoding="utf-8", newline="") as fh:
    writer = csv.writer(fh)
    writer.writerow(["chapter", "task", "closure target"])
    writer.writerows(sorted(set(rows)))
print("task counts:", {code: sum(row[1] == code for row in rows) for code in TASKS})
print("ALL CRITERIA MET")
