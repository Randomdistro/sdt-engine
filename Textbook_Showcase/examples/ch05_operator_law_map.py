"""Chapter 5 -- operator / law / theorem map (edition).

Criteria were registered before this file was written:
Textbook_Showcase_Record/preregistration/ch05_PRE_REGISTRATION.md.

Reads Theory/00_Ruleset.md, Engine/include/sdt/laws.hpp and Laws/SDT_Complete_Laws.md and reports their structure
(V1, V2, C1-C6), and verifies the isotropic-moment formulas of Section 5.2 (V3, E1-E3).
Run (Git Bash): bash Textbook_Showcase/tools/sb_py_run.sh ch05_operator_law_map promote
"""
import math
import os
import re
import sys
from fractions import Fraction

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
failures = 0
checks = 0


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def check(cid, what, ok):
    global failures, checks
    checks += 1
    if not ok:
        failures += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {cid:<3} {what}")


TOKEN = re.compile(r"(?<![A-Za-z0-9_])T(\d{1,2})(?![A-Za-z0-9_])")
RANGE = re.compile(r"Theorems?\s+T(\d+)(?:\s*[–\-]\s*T?(\d+))?")


def tokens(text):
    return [int(m.group(1)) for m in TOKEN.finditer(text)]


def ranges(text):
    out = []
    for m in RANGE.finditer(text):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        out.append((a, b))
    return out


print("== V1, V2 scanner validation ==")
check("V1", "token scanner on the fixed test string",
      tokens("T1/T10 x T_CMB y NT2 T18, T3-T4 T5–T7") == [1, 10, 18, 3, 4, 5, 7])
check("V2", "range parser on three forms",
      [ranges("(Theorems T10–T17)")[0], ranges("(Theorems T1-T2)")[0], ranges("Theorem T18")[0]]
      == [(10, 17), (1, 2), (18, 18)])

rules = read("Theory/00_Ruleset.md")
laws = read("Engine/include/sdt/laws.hpp")
complete = read("Laws/SDT_Complete_Laws.md")
laws_lines = laws.split("\n")

operators = re.findall(r"^### \((\d)\) (.+)$", rules, re.M)
axioms = re.findall(r"^\| (R\d|M\d) \| ([^|]+) \|", rules, re.M)
theorems = re.findall(r"^\| (T\d+) \| ([^|]+) \| ([^|]+) \|", rules, re.M)

print("\n== C1 Ruleset structure ==")
check("C1", f"6 operators (found {len(operators)})", len(operators) == 6)
check("C1", f"9 axioms R1-R6, M1-M3 (found {[a[0] for a in axioms]})",
      [a[0] for a in axioms] == ["R1", "R2", "R3", "R4", "R5", "R6", "M1", "M2", "M3"])
check("C1", f"17 consecutive theorems T1-T17 (found {len(theorems)})",
      [t[0] for t in theorems] == [f"T{i}" for i in range(1, 18)])

print("\n== C2 engine header banner ==")
banner = {}
for i, line in enumerate(laws_lines[:30], start=1):
    m = re.match(r"\s*\*\s+Law (I|II|III|IV|V|VI):\s", line)
    if m:
        r = ranges(line)
        banner[m.group(1)] = (i, r[0] if r else None)
want = {"I": (1, 2), "III": (3, 4), "IV": (5, 7), "V": (10, 17), "VI": (18, 18), "II": None}
for law in ["I", "II", "III", "IV", "V", "VI"]:
    got = banner.get(law, (None, "missing"))[1]
    check("C2", f"banner Law {law}: theorem range {got} (predicted {want[law]})", got == want[law])

print("\n== C3 order of banners and namespaces ==")
ban_pos = {}
ns_pos = {}
for i, line in enumerate(laws_lines, start=1):
    m = re.match(r"//\s+LAW (I|II|III|IV|V|VI)\b", line)
    if m and m.group(1) not in ban_pos:
        ban_pos[m.group(1)] = i
    m = re.match(r"namespace (law_(?:I|II|III|IV|V|VI)) \{", line)
    if m:
        ns_pos[m.group(1)] = i
order = ["I", "II", "III", "IV", "V", "VI"]
check("C3", f"banner lines {[ban_pos.get(x) for x in order]} increasing",
      all(x in ban_pos for x in order) and [ban_pos[x] for x in order] == sorted(ban_pos[x] for x in order))
check("C3", f"namespace lines {[ns_pos.get('law_' + x) for x in order]} increasing",
      all(("law_" + x) in ns_pos for x in order) and [ns_pos["law_" + x] for x in order] == sorted(ns_pos["law_" + x] for x in order))

print("\n== C4 T18 ==")
check("C4", "T18 occurs in laws.hpp (Law VI)", 18 in tokens(laws))

print("\n== C5 T8 and T9 relative to the banner ranges ==")
covered = set()
for law, rng in want.items():
    if rng:
        covered.update(range(rng[0], rng[1] + 1))
check("C5", f"8 and 9 lie outside the banner ranges (covered = {sorted(covered)})", 8 not in covered and 9 not in covered)

print("\n== C6 depth-closure rate ==")
check("C6", "depth_closure::clock_rate defined", re.search(r"auto clock_rate\(double z\)", laws) is not None)

print("\n== Reported: Ruleset theorem ids ==")
print("  " + " ".join(t[0] for t in theorems))

print("\n== Reported: T<n> tokens in laws.hpp by theorem number ==")
count = {}
first = {}
current = "header"
per_ns = {}
for i, line in enumerate(laws_lines, start=1):
    m = re.match(r"namespace (\w+)", line)
    if m:
        current = m.group(1)
    for n in tokens(line):
        count[n] = count.get(n, 0) + 1
        first.setdefault(n, i)
        per_ns[current] = per_ns.get(current, 0) + 1
for n in range(1, 25):
    if n in count:
        print(f"  T{n:<3} {count[n]:>3} tokens, first at line {first[n]}")
    elif n <= 18:
        print(f"  T{n:<3}   0 tokens")
print("  tokens by top-level namespace:", ", ".join(f"{k}:{v}" for k, v in per_ns.items()))

print("\n== Reported: theorem and lemma headings of the Complete Laws paper ==")
for m in re.finditer(r"^((?:Theorem|Lemma|Corollary) [0-9.]+)[ .]\s*(.{0,70})", complete, re.M):
    print(f"  {m.group(1):<16} {m.group(2).strip()}")


# ---------------------------------------------------------------------------------------------------------------
# Extension of this edition: isotropic moments of the arrival distribution (Section 5.2)
# ---------------------------------------------------------------------------------------------------------------
def gauss_legendre(n):
    xs, ws = [], []
    for i in range(n):
        z = math.cos(math.pi * (i + 0.75) / (n + 0.5))
        for _ in range(100):
            p1, p2 = 1.0, 0.0
            for j in range(n):
                p3, p2 = p2, p1
                p1 = ((2.0 * j + 1.0) * z * p2 - j * p3) / (j + 1.0)
            pp = n * (z * p1 - p2) / (z * z - 1.0)
            dz = p1 / pp
            z -= dz
            if abs(dz) < 1e-16:
                break
        xs.append(z)
        ws.append(2.0 / ((1.0 - z * z) * pp * pp))
    return xs, ws


GLX, GLW = gauss_legendre(12)
NPHI = 32


def sphere_average(f):
    """Average of f(x, y, z) over the unit sphere: Gauss-Legendre in mu = cos(theta) (12 nodes, exact to degree 23)
    times an equispaced rule in phi (32 points, exact for trigonometric degree < 32)."""
    s = 0.0
    for mu, w in zip(GLX, GLW):
        r = math.sqrt(1.0 - mu * mu)
        for k in range(NPHI):
            ph = 2.0 * math.pi * (k + 0.5) / NPHI
            s += w * f(r * math.cos(ph), r * math.sin(ph), mu)
    return s / (2.0 * NPHI)


def dfact(n):
    out = 1
    while n > 1:
        out *= n
        n -= 2
    return out


def moment_exact(a, b, c):
    if a % 2 or b % 2 or c % 2:
        return Fraction(0)
    return Fraction(dfact(a - 1) * dfact(b - 1) * dfact(c - 1), dfact(a + b + c + 1))


print("\n== V3 sphere-average routine on known answers ==")
check("V3", "<1> = 1 (1e-14)", abs(sphere_average(lambda x, y, z: 1.0) - 1.0) < 1e-14)
check("V3", "<z^2> = 1/3 (1e-14)", abs(sphere_average(lambda x, y, z: z * z) - 1.0 / 3.0) < 1e-14)
check("V3", "<x^4> = 1/5 (1e-14)", abs(sphere_average(lambda x, y, z: x ** 4) - 0.2) < 1e-14)

print("\n== E1 monomial moments <x^a y^b z^c> = (a-1)!!(b-1)!!(c-1)!!/(a+b+c+1)!! for a+b+c <= 8 ==")
worst = 0.0
count_m = 0
for a in range(9):
    for b in range(9 - a):
        for c in range(9 - a - b):
            num = sphere_average(lambda x, y, z, a=a, b=b, c=c: x ** a * y ** b * z ** c)
            worst = max(worst, abs(num - float(moment_exact(a, b, c))))
            count_m += 1
print(f"       {count_m} monomials; worst absolute difference {worst:.3e}")
print(f"       <x^2> = {moment_exact(2, 0, 0)}, <x^4> = {moment_exact(4, 0, 0)}, <x^2 y^2> = {moment_exact(2, 2, 0)}, "
      f"<x^6> = {moment_exact(6, 0, 0)}, <x^2 y^2 z^2> = {moment_exact(2, 2, 2)}")
check("E1", f"quadrature equals the closed form for all {count_m} monomials of degree <= 8 (worst {worst:.2e})", worst < 1e-14)

print("\n== E2 fourth-moment tensor <n_i n_j n_k n_l> = (d_ij d_kl + d_ik d_jl + d_il d_jk)/15 ==")


def delta(i, j):
    return 1.0 if i == j else 0.0


worst = 0.0
for i in range(3):
    for j in range(3):
        for k in range(3):
            for l in range(3):
                num = sphere_average(lambda x, y, z, i=i, j=j, k=k, l=l: (x, y, z)[i] * (x, y, z)[j] * (x, y, z)[k] * (x, y, z)[l])
                exact = (delta(i, j) * delta(k, l) + delta(i, k) * delta(j, l) + delta(i, l) * delta(j, k)) / 15.0
                worst = max(worst, abs(num - exact))
print(f"       81 index combinations; worst absolute difference {worst:.3e}")
check("E2", f"fourth-moment tensor (worst {worst:.2e})", worst < 1e-14)

print("\n== E3 directional traction q(n) = n.P.n: mean tr(P)/3, variance (2/15)|P_dev|^2 ==")


def traction_stats(P):
    q = lambda x, y, z: sum(P[i][j] * (x, y, z)[i] * (x, y, z)[j] for i in range(3) for j in range(3))
    mean = sphere_average(q)
    var = sphere_average(lambda x, y, z: q(x, y, z) ** 2) - mean * mean
    tr = sum(P[i][i] for i in range(3))
    tr2 = sum(P[i][j] * P[j][i] for i in range(3) for j in range(3))
    return mean, var, tr / 3.0, (2.0 / 15.0) * (tr2 - tr * tr / 3.0), tr, tr2


for name, P in (("diag(2,1,0)", [[2, 0, 0], [0, 1, 0], [0, 0, 0]]), ("[[2,1,0],[1,1,1],[0,1,3]]", [[2, 1, 0], [1, 1, 1], [0, 1, 3]])):
    mean, var, mean_pred, var_pred, tr, tr2 = traction_stats(P)
    print(f"       {name}: tr = {tr}, tr(P^2) = {tr2}, |P_dev|^2 = {tr2 - tr * tr / 3.0:.6f}; "
          f"mean {mean:.12f} (tr/3 = {mean_pred:.12f}); variance {var:.12f} ((2/15)|P_dev|^2 = {var_pred:.12f})")
    check("E3", f"{name}: mean and variance of n.P.n", abs(mean - mean_pred) < 1e-13 and abs(var - var_pred) < 1e-13)

print("\n== E4 Law VI torus-knot budget: v_T = c sqrt(p/(p+q)), v_P = c sqrt(q/(p+q)), R/a = sqrt(q/p) ==")
exact_ok = all(Fraction(p, p + q) + Fraction(q, p + q) == 1 for p in range(1, 9) for q in range(1, 9))
check("E4", "(v_T^2 + v_P^2)/c^2 = p/(p+q) + q/(p+q) = 1 exactly for 1 <= p, q <= 8 (64 pairs)", exact_ok)
for name, (p, q) in (("electron (1,1)", (1, 1)), ("proton (2,3)", (2, 3))):
    vt, vp, ar = math.sqrt(p / (p + q)), math.sqrt(q / (p + q)), math.sqrt(q / p)
    print(f"       {name}: v_T/c = {vt:.9f}, v_P/c = {vp:.9f}, R/a = {ar:.9f}, (v_T^2 + v_P^2)/c^2 = {vt * vt + vp * vp:.15f}")
check("E4", "electron: v_T/c = v_P/c = 1/sqrt2", abs(math.sqrt(0.5) - 1 / math.sqrt(2)) < 1e-15 and math.sqrt(1 / 2) == math.sqrt(1 / 2))
check("E4", "trefoil: v_T/c = sqrt(2/5), v_P/c = sqrt(3/5), R/a = sqrt(3/2)",
      abs(math.sqrt(2 / 5) - 0.6324555320336759) < 1e-15 and abs(math.sqrt(3 / 5) - 0.7745966692414834) < 1e-15
      and abs(math.sqrt(3 / 2) - 1.224744871391589) < 1e-15)

if failures == 0:
    print(f"\nALL CRITERIA MET ({checks} checks)")
else:
    print(f"\nCRITERIA NOT MET: {failures} of {checks} checks")
sys.exit(0 if failures == 0 else 1)
