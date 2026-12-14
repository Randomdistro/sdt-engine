"""Age of this iteration (PRE_REGISTRATION_3_AGE.md). Validation V6-V8 first."""
import math, sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
C = 299792458.0; Gyr = 1e9 * 365.25 * 86400.0; Gpc = 3.0856775814913673e25
R = 9.527e26; T0 = 2.7255; TJ = (3 * 5.227e31 / 7.5657e-16) ** .25
H0 = 72.44e3 / (Gpc / 1e3 * 1e3 / 1e3) if False else 72.44 * 1e3 / 3.0856775814913673e22  # s^-1
B0 = 1.28; ZJ = TJ / T0 - 1
out = []
def p(s=""): print(s); out.append(s)

def pieces(zx, bh):
    """H_s(s)=H0 s^B0 for s>=sx ; H0 sx^(B0-bh) s^bh below. returns functions of u=ln(1+z)."""
    ux = math.log(1 + zx)
    def beta(u): return B0 if u <= ux else bh
    def Hs(u):  # s = exp(-u)
        return H0 * math.exp(-B0 * u) if u <= ux else H0 * math.exp(-B0 * ux) * math.exp(-bh * (u - ux))
    return ux, Hs
def chi_tau(z, zx=1e30, bh=B0):
    u1 = math.log(1 + z); ux, Hs = pieces(zx, bh)
    # dchi/dz = c/((1+z)^2 Hs) ; dz=(1+z)du  => dchi = c e^{-u}/Hs du ; dtau = (1+z)dchi/c = du/Hs
    pts = [ux] if 0 < ux < u1 else None
    chi = quad(lambda u: C * math.exp(-u) / Hs(u), 0, u1, points=pts, limit=400)[0]
    tau = quad(lambda u: 1.0 / Hs(u), 0, u1, points=pts, limit=400)[0]
    return chi, tau

# ---- validation
V6 = abs(R / C / Gyr - 100.70) < 1e-2
t = [chi_tau(z)[1] / Gyr for z in (0.5, 1.0, 1.5)]
V7 = all(abs(a / b - 1) < 5e-3 for a, b in zip(t, (7.17, 15.06, 23.53)))
c1099 = chi_tau(1099.7)[0] / Gpc; V8 = abs(c1099 / 90.00 - 1) < 5e-3
p("V6 R/c0 = %.4f Gyr (%s); V7 tau(0.5,1,1.5) = %.2f, %.2f, %.2f Gyr (%s); V8 chi(1099.7) = %.2f Gpc (%s)" % (R / C / Gyr, V6, *t, V7, c1099, V8))
if not (V6 and V7 and V8): p("Validation not met."); sys.exit(1)

N_log = math.log(R / 1.616255e-35)
p("\nT_jam = %.4e K ; z_jam = 1+z = %.4e ; octaves = %.2f ; 1/H0 = %.2f Gyr ; c/H0 = %.3f Gpc" % (TJ, TJ / T0, math.log2(TJ / T0), 1 / H0 / Gyr, C / H0 / Gpc))

# ---- F1 diagnostic
q = math.log(TJ / T0) / N_log
loc_data = H0 * R / C
p("\n## F1 power law s=(m/N)^q: q = %.4f ; local dz/d(chi/R) at z=0: F1 %.3f vs SN-fit H0 R/c = %.3f ; ratio %.1f -> %s" %
  (q, q, loc_data, loc_data / q, "REJECTED (R1, factor > 2)" if loc_data / q > 2 else "not rejected"))

# ---- F2
p("\n## F2 two regimes, beta=1.28 to z_x, beta_h solved so chi(z_jam)=R_CMB (%.3f Gpc)" % (R / Gpc))
p("| z_x | chi(z_x) Gpc | beta_h | age = tau(z_jam) Gyr | age / (R/c0) | tau(z=1099) Gyr | chi(z=1099) Gpc |"); p("|---|---|---|---|---|---|---|")
for zx in (1.6, 5, 20, 55, 100, 300):
    cx = chi_tau(zx)[0]
    if cx >= R: p("| %g | %.2f | no solution (chi(z_x) >= R_CMB) | - | - | - | - |" % (zx, cx / Gpc)); continue
    f = lambda bh: chi_tau(ZJ, zx, bh)[0] - R
    try: bh = brentq(f, -2.0, 1.2, xtol=1e-10)
    except ValueError: p("| %g | %.2f | no bracket in [-2,1.2] | - | - | - | - |" % (zx, cx / Gpc)); continue
    ch, ta = chi_tau(ZJ, zx, bh); c9, t9 = chi_tau(1099.7, zx, bh)
    flag = "" if ta / Gyr >= R / C / Gyr else " (BELOW BOUND: instrument error)"
    p("| %g | %.2f | %.4f | %.4g | %.4g | %.4g | %.2f |%s" % (zx, cx / Gpc, bh, ta / Gyr, ta / R * C, t9 / Gyr, c9 / Gpc, flag))
p("\nlow-z span: chi(1.5) = %.3f Gpc = %.4f of R_CMB under beta=1.28" % (chi_tau(1.5)[0] / Gpc, chi_tau(1.5)[0] / R))
open("spation_age_run.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
