"""Variant comparison (PRE_REGISTRATION_2_VARIANTS.md). Validation V3-V5 first."""
import math, itertools, sys
C = 299792458.0; MP = 1.67262192595e-27; ME = 9.1093837139e-31; HB = 1.054571817646156e-34
RP = 8.414e-16; ALPHA = 7.2973525643e-3; A0 = 5.29177210544e-11; RE_CL = 2.8179403205e-15
TCMB = 2.7255; A = 7.5657e-16; B = 2.8978e-3; BN = 3.670e-3; HC = 2 * math.pi * HB * C
RCMB = 9.527e26; PEFF = 5.227e31; MPC = 3.0857e22; G_OBS = 6.67430e-11; LP = 1.616255e-35
RD = 136.11 * MPC; CS = 1 / math.sqrt(3); KB = 1.380649e-23
out = []
def p(s=""): print(s); out.append(s)

# validation
re_ = ALPHA ** 2 * A0
Pform = 4 * ALPHA * HB * C / (math.pi * RP ** 2 * re_ ** 2)
V3 = abs(Pform / PEFF - 1) < 2e-3
V4 = abs(math.sqrt(HB * G_OBS / C ** 3) / LP - 1) < 1e-5
Ob = G_OBS * MP / C ** 2; sA = math.sqrt(Ob * RP / 4)
V5 = all(abs(n * (n / RCMB) ** pp / sA - 1) < 1e-9 for pp in (1/3, .5, 2/3, 1, 1.5, 2) for n in [(sA * RCMB ** pp) ** (1 / (1 + pp))])
p("V3 P_eff form %.4e vs stored %.4e (%s); V4 sqrt(hbar G/c^3)=%.6e vs l_P (%s); V5 algebra (%s); r_e=%.4e m" % (Pform, PEFF, V3, math.sqrt(HB * G_OBS / C ** 3), V4, V5, re_))
if not (V3 and V4 and V5): p("Validation not met."); sys.exit(1)

# T1 closure wake variants
lam_p = HB / (MP * C)
p("\n## Table 1 - closure s = sqrt(Ob w), Ob = G m_p/c^2 = %.4e m (OBSERVED)" % Ob)
p("| w | value (m) | s (m) | s / l_P |"); p("|---|---|---|---|")
for nm, w in (("R_p/4", RP / 4), ("hbar/(m_p c)", lam_p), ("R_p/2", RP / 2), ("R_p", RP), ("R_p/(2 pi)", RP / (2 * math.pi))):
    s = math.sqrt(Ob * w); p("| %s | %.4e | %.4e | %.5f |" % (nm, w, s, s / LP))
p("R_p/4 vs hbar/(m_p c): ratio %.5f ; R_p uncertainty (muonic H) about 0.2%%, so the two w are not separable by R_p" % ((RP / 4) / lam_p))
p("alpha_G = Ob/lam_p = %.4e ; s = lam_p sqrt(alpha_G) = %.4e m" % (Ob / lam_p, lam_p * math.sqrt(Ob / lam_p)))

# T2 jam scales
def Tj(P, k): return (k * P / A) ** .25
jam = {}
for k, lab in ((3, "P=u/3"), (1, "P=u")):
    T = Tj(PEFF, k); jam["Wien (%s)" % lab] = B / T; jam["photon-number peak (%s)" % lab] = BN / T
    jam["mean photon 2.701kT (%s)" % lab] = HC / (2.701 * KB * T); jam["1 peak photon/n^3 (%s)" % lab] = (HC / (k * PEFF)) ** .25
jam["V_int^(1/3)"] = (ME * C ** 2 / PEFF) ** (1 / 3)
p("\n## Table 2 - jam scale n from P_eff = %.4e Pa" % PEFF)
p("| variant | n (m) | T_jam (K) | octaves above T_CMB |"); p("|---|---|---|---|")
for k, n in jam.items():
    T = B / n if "Wien (P=u/3)" == k else (Tj(PEFF, 3) if "u/3" in k or "V_int" in k else Tj(PEFF, 1))
    p("| %s | %.4e | %.4e | %.2f |" % (k, n, T, math.log2(T / TCMB)))

# T3 required n* per p
cand = {"R_p": RP, "R_p/4": RP / 4, "hbar/(m_p c)": lam_p, "r_e": re_, "hbar/(m_e c)": HB / (ME * C)}
cand.update(jam)
ps = (1 / 3, .5, 2 / 3, 1, 1.5, 2)
p("\n## Table 3 - n* required for s = s_A under s = n (n/R)^p, and ratio of each candidate n to n*")
nstar = {pp: (sA * RCMB ** pp) ** (1 / (1 + pp)) for pp in ps}
p("| p | n* (m) | " + " | ".join(cand) + " |"); p("|---|---|" + "---|" * len(cand))
for pp in ps: p("| %.3f | %.4e | " % (pp, nstar[pp]) + " | ".join("%.3g" % (c / nstar[pp]) for c in cand.values()) + " |")

# T4 enumeration of trials
facs = {"1": 1, "1/4": .25, "1/2": .5, "2": 2, "4": 4, "pi": math.pi, "4pi": 4 * math.pi}
trials = []
for (cn, cv), (pp), (fn, fv) in itertools.product(cand.items(), ps, facs.items()):
    n = fv * cv; s = n * (n / RCMB) ** pp; trials.append((abs(math.log(s / sA)), cn, pp, fn, s / sA))
trials.sort()
lns = [math.log(t[4]) for t in trials]; spread = max(lns) - min(lns)
exp_chance = len(trials) * (2 * math.log(1.02)) / spread
p("\n## Table 4 - nearest variants of s = (f n)(f n / R)^p to s_A (%d trials; spread in ln s = %.1f; expected chance hits within 2%% = %.2f)" % (len(trials), spread, exp_chance))
p("| rank | candidate n | p | f | s / s_A |"); p("|---|---|---|---|---|")
for i, t in enumerate(trials[:12]): p("| %d | %s | %.3f | %s | %.4f |" % (i + 1, t[1], t[2], t[3], t[4]))
hits = [t for t in trials if t[0] < math.log(1.02)]
p("within 2%%: %d" % len(hits))

# T5 octave span variants
p("\n## Table 5 - coupled era span on the ladder (T0 = %.4f K)" % TCMB)
p("| z_drag | T_jam (P=u/3) | octaves jam->z_drag | uniform extent per octave (Mpc) | last-octave extent if ruler-weighted (Mpc) |"); p("|---|---|---|---|---|")
for zd in (1060, 1090):
    T = Tj(PEFF, 3); oc = math.log2(T / TCMB) - math.log2(1 + zd); r = RD / CS / MPC
    p("| %d | %.3e | %.2f | %.2f | %.1f |" % (zd, T, oc, r / oc, r / 2))
p("r_d/(c_s/c) hop-front advance = %.1f Mpc (r_d = 136.11 Mpc, SN-calibrated, H0 = 72.44)" % (RD / CS / MPC))
open("spation_variants_run.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
