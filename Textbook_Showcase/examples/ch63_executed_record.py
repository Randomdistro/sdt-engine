"""Chapter 63 Showcase instrument: edition file inventory and reproducibility manifest."""
import hashlib
from pathlib import Path

ROOT = Path("Textbook_Showcase")
RECORD = Path("Textbook_Showcase_Record")
VOLUMES = sorted(ROOT.glob("volume_*/ch*.md"))
EXAMPLES = sorted((ROOT / "examples").glob("ch*.*"))
OUTPUTS = sorted((ROOT / "validation").glob("ch*_output.txt"))
REGISTRATIONS = sorted((RECORD / "preregistration").glob("ch*_SHOWCASE_PRE_REGISTRATION.md"))
RUNS = sorted((RECORD / "runs").glob("ch*_run*_output.txt"))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def check(name, ok):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
    if not ok:
        raise SystemExit(1)

print("== V1 manifest known answer ==")
check("SHA-256 abc known answer", hashlib.sha256(b"abc").hexdigest() == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
print("\n== T1 edition record ==")
print(f"reader chapters: {len(VOLUMES)} ; companion files: {len(EXAMPLES)} ; promoted outputs: {len(OUTPUTS)}")
print(f"showcase registrations: {len(REGISTRATIONS)} ; preserved run records: {len(RUNS)}")
check("reader and companion inventories are nonempty", bool(VOLUMES) and bool(EXAMPLES))
check("each promoted output contains a completed criteria marker", all("ALL CRITERIA MET" in p.read_text(encoding="utf-8", errors="replace") for p in OUTPUTS))
print("\n== T2 run digests ==")
rows = [[p.name, digest(p)] for p in RUNS]
manifest = RECORD / "SHOWCASE_RUN_MANIFEST.csv"
manifest.write_text("run_file,sha256\n" + "".join(f"{name},{sha}\n" for name, sha in rows), encoding="utf-8", newline="")
check("each preserved run has a SHA-256 manifest row", len(rows) == len(RUNS) and manifest.exists())
print(f"manifest rows: {len(rows)} ; duplicate digests: {len(rows) - len({sha for _, sha in rows})}")
print("ALL CRITERIA MET")
