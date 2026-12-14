"""Spation scale determination (PRE_REGISTRATION.md). Validation first, then routes A-E and the sensitivity table."""
import math, sys
C = 299792458.0; MP = 1.67262192595e-27; ME = 9.1093837139e-31; RP = 8.414e-16
TCMB = 2.7255; A = 7.5657e-16; B = 2.8978e-3; HC = 1.98644586e-25
RCMB = 9.527e26; PEFF = 5.227e31; MPC = 3.0857e22
G_OBS = 6.67430e-11           # MEASURED (CODATA 2022), used only as an observed value of Ob = G m_p/c^2
OM_SUN, R_SUN = 1476.63, 6.957e8
RD = 136.11 * MPC; CS = 1 / math.sqrt(3)
UCMB = A * TCMB ** 4; W = RP / 4; LP_STORED = 1.616255e-35
out = []
def p(s=""): print(s); out.append(s)

# ---- validation ----
V1a = abs(RCMB / LP_STORED - 5.894e61) / 5.894e61 < 1e-3
kb = LP_STORED ** 2 / W; V1b = abs(kb - 1.2419e-54) / 1.2419e-54 < 2e-3
def slope(f, s=1e-33, h=1e-3): return (math.log(f(s * math.exp(h))) - math.log(f(s * math.exp(-h)))) / (2 * h)
V2 = all(abs(slope(f) - e) < 1e-6 for f, e in ((lambda s: s * s, 2), (lambda s: 1 / s, -1), (lambda s: 7.0, 0)))
p("V1: N=%.3e (%s), koppa_per_baryon=%.4e m (%s); V2 slope recovery %s" % (RCMB / LP_STORED, V1a, kb, V1b, V2))
if not (V1a and V1b and V2): p("Validation not met: no routes reported."); sys.exit(1)

# ---- routes ----
Ob = G_OBS * MP / C ** 2
sA = math.sqrt(Ob * W)
Tj = (3 * PEFF / A) ** .25; nW = B / Tj; n1 = (HC / (3 * PEFF)) ** .25
sB = {"Wien": math.sqrt(nW ** 3 / RCMB), "1 photon/n^3": math.sqrt(n1 ** 3 / RCMB)}
sC = RCMB * UCMB / PEFF
p("\n== routes ==")
p("| route | inputs | implied s (m) | s / stored l_P |"); p("|---|---|---|---|")
p("| A closure | Ob = G m_p/c^2 = %.4e m (OBSERVED), w = R_p/4 = %.4e m | %.4e | %.5f |" % (Ob, W, sA, sA / LP_STORED))
for k, v in sB.items(): p("| B jam self-similarity (%s) | P_eff, R_CMB | %.4e | %.3f |" % (k, v, v / LP_STORED))
p("| C P_conv = N u_CMB = P_eff | P_eff, u_CMB, R_CMB | %.4e | %.3e |" % (sC, sC / LP_STORED))
p("route C: Ob implied by closure at s_C = %.3e m vs observed %.3e m (ratio %.2e)" % (sC ** 2 / W, Ob, sC ** 2 / W / Ob))
for k, v in sB.items(): p("route B (%s): Ob implied = %.3e m, ratio to observed %.3f" % (k, v ** 2 / W, v ** 2 / W / Ob))

# ---- sensitivity ----
NTOT = lambda s: RCMB / s
obs = {
 "H-alpha drag velocity (m/s) = Om_Sun c / R_Sun": lambda s: OM_SUN / R_SUN * C,
 "D_M H / c shape (SN/BOSS, dimensionless)": lambda s: 0.4057,
 "BAO hop fraction N_BAO/N_total": lambda s: (RD / (CS * s)) / NTOT(s),
 "G_out = c^2 s^2 / (w m_p)": lambda s: C ** 2 * s ** 2 / (W * MP),
 "P_conv = N u_CMB (Pa)": lambda s: NTOT(s) * UCMB,
 "koppa_per_baryon s^2/w (m)": lambda s: s ** 2 / W,
 "V_disp_e = 3 m_e c^2 s/(u_CMB R_CMB) (m^3)": lambda s: 3 * ME * C ** 2 * s / (UCMB * RCMB),
}
p("\n== sensitivity d ln O / d ln s over s in [1e-36, 1e-30] ==")
p("| observable | slope min | slope max | constrains s |"); p("|---|---|---|---|")
for k, f in obs.items():
    sl = [slope(f, 10 ** e) for e in (-36, -34, -32, -30)]
    p("| %s | %+.4f | %+.4f | %s |" % (k, min(sl), max(sl), "yes" if max(abs(x) for x in sl) > 0.01 else "no (slope 0)"))
p("\nBAO: N_BAO = %.3e hops at s_A, fraction of N = %.4f ; at s = 1e-30 the fraction is %.4f (unchanged)" % (RD / (CS * sA), (RD / (CS * sA)) / NTOT(sA), (RD / (CS * 1e-30)) / NTOT(1e-30)))
p("H-alpha: z_g = %.4e, drag = %.1f m/s, identical for every s" % (OM_SUN / R_SUN, OM_SUN / R_SUN * C))
p("Rejection R1: constraining routes within a factor 2 of each other: A vs B(Wien) %.2f, A vs B(1 photon) %.2f, A vs C %.2e" % (sB["Wien"] / sA, sB["1 photon/n^3"] / sA, sC / sA))
open("spation_scale_run.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
