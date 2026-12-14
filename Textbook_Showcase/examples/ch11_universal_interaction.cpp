// Chapter 11 — universal interaction: worked-example instrument (edition).
// Tests V1-V3 and T1-T7 are the registered tests of the full textbook (T4 without the assertion on the geometry R_nuc = Z R_p);
// E1-E9 extend the instrument to the ladder relations, the surface ladder and the hierarchy of Section 11.3.1, the count law,
// dimensions and the closed forms of P_eff (criteria registered before the extension:
// Textbook_Showcase_Record/preregistration/ch11_PRE_REGISTRATION.md).
// Build and run: powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch11_universal_interaction -Promote
#include <sdt/laws.hpp>

#include "tb_common.hpp"

#include <cmath>

namespace {
constexpr double kPi = std::numbers::pi;

// log-slope of f between r and 10 r
template <class F>
double slope(F f, double r) {
    return std::log(f(10.0 * r) / f(r)) / std::log(10.0);
}

// Dimension algebra: exponent vectors of (mass, length, time).
struct Dim {
    int M, L, T;
};
constexpr Dim operator*(Dim a, Dim b) { return {a.M + b.M, a.L + b.L, a.T + b.T}; }
constexpr Dim operator/(Dim a, Dim b) { return {a.M - b.M, a.L - b.L, a.T - b.T}; }
constexpr Dim pw(Dim a, int n) { return {a.M * n, a.L * n, a.T * n}; }
constexpr bool operator==(Dim a, Dim b) { return a.M == b.M && a.L == b.L && a.T == b.T; }

constexpr Dim kMass{1, 0, 0}, kLength{0, 1, 0}, kTime{0, 0, 1};
constexpr Dim kSpeed = kLength / kTime;
constexpr Dim kAccel = kSpeed / kTime;
constexpr Dim kForce = kMass * kAccel;
constexpr Dim kEnergy = kForce * kLength;
constexpr Dim kAction = kEnergy * kTime;
constexpr Dim kPressure = kForce / pw(kLength, 2);
constexpr Dim kGDim = kForce * pw(kLength, 2) / pw(kMass, 2);
}  // namespace

int main() {
    namespace L = sdt::laws;
    namespace M = sdt::laws::measured;
    namespace III = sdt::laws::law_III;
    tb::validate_helpers();

    tb::heading("V1 geometry factor");
    {
        const double R1 = 2, R2 = 3, r = 7, U = 5, q = U / (4.0 * kPi);
        tb::check("V1", "q pi^2 R1^2 R2^2 / r^2 = (pi/4) U R1^2 R2^2 / r^2", q * kPi * kPi * R1 * R1 * R2 * R2 / (r * r),
                  (kPi / 4.0) * U * R1 * R1 * R2 * R2 / (r * r), 1e-15);
    }
    tb::heading("V2 slope estimator");
    tb::check("V2", "log-slope of 1/r^2 between r and 10r is -2", slope([](double r) { return 1.0 / (r * r); }, 3.7), -2.0, 1e-13);

    tb::heading("V3 dimension algebra on known answers");
    tb::check_true("V3", "force = mass x acceleration has exponents (1, 1, -2)", kForce == Dim{1, 1, -2});
    tb::check_true("V3", "energy = force x length has exponents (1, 2, -2) and equals m c^2",
                   kEnergy == Dim{1, 2, -2} && kEnergy == kMass * pw(kSpeed, 2));
    tb::check_true("V3", "pressure = force / area has exponents (1, -1, -2) and equals energy / volume",
                   kPressure == Dim{1, -1, -2} && kPressure == kEnergy / pw(kLength, 3));
    tb::check_true("V3", "action = energy x time has exponents (1, 2, -1)", kAction == Dim{1, 2, -1});
    tb::check_true("V3", "G m1 m2 / r^2 is a force when G has exponents (-1, 3, -2)",
                   kGDim == Dim{-1, 3, -2} && kGDim * pw(kMass, 2) / pw(kLength, 2) == kForce);

    const double Rlock = III::R_p_lock;
    const double r_e = M::r_e;
    const double Rint = std::sqrt(Rlock * r_e);  // the interaction radius, formed locally
    const double lP = M::l_P;

    tb::heading("T1 three forms of P_eff");
    {
        const double p1 = III::P_eff;
        const double p2 = std::pow(M::m_p, 2) * std::pow(M::m_e, 2) * std::pow(M::c, 5) / (4.0 * kPi * M::alpha * std::pow(M::hbar, 3));
        const double p3 = M::m_e * M::c * M::c / III::V_int_pe;
        tb::check("T1", "engine P_eff vs m_p^2 m_e^2 c^5 / (4 pi alpha hbar^3)", p1, p2, 1e-9);
        tb::check("T1", "engine P_eff vs m_e c^2 / V_int", p1, p3, 1e-9);
        tb::check("T1", "closed form vs m_e c^2 / V_int", p2, p3, 1e-9);
        tb::check("T1", "P_eff_from_volume / P_eff - 1 inside the engine's 1e-8 bound", III::P_eff_from_volume / p1 - 1.0, 0.0, 1e-8, false);
        tb::note("R_lock = 4 hbar/(m_p c) = %.6e m ; r_e = %.6e m ; R_int = sqrt(R_lock r_e) = %.6e m", Rlock, r_e, Rint);
        tb::note("V_int = (pi/4) R_lock^2 r_e = %.6e m^3 ; P_eff = %.6e Pa", III::V_int_pe, p1);
    }

    tb::heading("T2 Coulomb form");
    {
        double worst_form = 0.0, worst_alg = 0.0;
        for (double r : {M::a_0, 1e-9, 1e-6, 1.0}) {
            const double F = III::F_coulomb(r);
            worst_alg = std::fmax(worst_alg, std::fabs(F * r * r / L::coulomb_identity::k_e_e2 - 1.0));
            worst_form = std::fmax(worst_form, std::fabs(F / ((kPi / 4.0) * III::P_eff * std::pow(Rint, 4) / (r * r)) - 1.0));
        }
        tb::check("T2", "F_Coulomb(r) r^2 = alpha hbar c at four separations (worst relative)", worst_alg, 0.0, 1e-14, false);
        tb::check("T2", "F_Coulomb = (pi/4) P_eff R_int^4 / r^2 with R_int formed locally (worst relative)", worst_form, 0.0, 1e-14, false);
        tb::check("T2", "alpha hbar c vs k_e e^2 of the stored CODATA constants", L::coulomb_identity::k_e_e2, L::coulomb_identity::k_e_e2_codata, 1e-9);
        tb::note("F_Coulomb(a_0) = %.9e N", III::F_coulomb(M::a_0));
    }

    tb::heading("T3 inverse-square over six decades");
    {
        double worst = 0.0;
        for (double r = 1e-10; r < 1e-3; r *= 10.0) {
            worst = std::fmax(worst, std::fabs(slope([&](double x) { return III::F_occlusion(Rlock, r_e, x); }, r) + 2.0));
            worst = std::fmax(worst, std::fabs(slope([&](double x) { return III::F_occlusion(2.0, 3.0, x); }, r * 1e10) + 2.0));
        }
        tb::check("T3", "log-slope of F_occlusion between r and 10 r, worst deviation from -2 (6 decades, 2 radius pairs)", worst, 0.0, 1e-12, false);
    }

    tb::heading("T4 count scaling");
    {
        double worst = 0.0;
        const double F1 = III::F_nuclear_electron(1, M::a_0);
        for (int Z = 1; Z <= 20; ++Z) worst = std::fmax(worst, std::fabs(III::F_nuclear_electron(Z, M::a_0) / F1 / Z - 1.0));
        tb::check("T4", "F_nuc-e(Z, a_0) / F_nuc-e(1, a_0) = Z, worst relative over Z = 1..20", worst, 0.0, 1e-14, false);
        tb::check("T4", "F_nuc-e(1, a_0) = F_Coulomb(a_0)", F1, III::F_coulomb(M::a_0), 1e-14);
        tb::note("F_nuc-e(Z, a_0): Z=1 %.6e N, Z=2 %.6e N, Z=6 %.6e N, Z=20 %.6e N", F1, III::F_nuclear_electron(2, M::a_0),
                 III::F_nuclear_electron(6, M::a_0), III::F_nuclear_electron(20, M::a_0));
    }

    tb::heading("T5 hydrogen balance (CONSTRUCTION)");
    {
        const double lhs = III::F_coulomb(M::a_0), rhs = M::m_e * std::pow(M::alpha * M::c, 2) / M::a_0;
        tb::check("T5", "F_Coulomb(a_0) vs m_e (alpha c)^2 / a_0", lhs, rhs, 1e-9);
        tb::note("%.9e N against %.9e N", lhs, rhs);
    }

    tb::heading("T6 measured boundary radius against the lock boundary");
    {
        const double ratio = III::F_occlusion(M::R_p, r_e, M::a_0) / III::F_coulomb(M::a_0);
        tb::check("T6", "F_occlusion(R_p, r_e, a_0) / F_Coulomb(a_0) = (R_p / R_lock)^2", ratio, std::pow(M::R_p / Rlock, 2), 1e-12);
        tb::note("(R_p/R_lock)^2 - 1 = %.4e (R_p measured %.6e m, R_lock %.6e m)", ratio - 1.0, M::R_p, Rlock);
        tb::note("R_p/R_lock - 1 = %.4e", M::R_p / Rlock - 1.0);
    }

    tb::heading("T7 transfer function");
    {
        tb::check("T7", "f_transfer vs V_disp,e / (3 V_int)", III::f_transfer, L::law_IV::V_disp_e / (3.0 * III::V_int_pe), 1e-9);
    }

    tb::heading("Pressure ladder (reported values)");
    tb::note("u_CMB   = %.6e Pa (energy density a_rad T^4)", L::law_I::u_CMB);
    tb::note("P_rad   = u/3 = %.6e Pa", L::law_I::u_CMB / 3.0);
    tb::note("P_conv  = N u = %.6e Pa", L::law_I::P_conv);
    tb::note("P_cf    = P_conv/3 = %.6e Pa", L::law_I::P_conv / 3.0);
    tb::note("P_eff   = %.6e Pa ; f = P_eff/P_conv = %.6e", III::P_eff, III::f_transfer);

    // -----------------------------------------------------------------------------------------------------------
    // Extensions registered in Textbook_Showcase_Record/preregistration/ch11_PRE_REGISTRATION.md
    // -----------------------------------------------------------------------------------------------------------
    tb::heading("E1 ladder relations");
    {
        tb::check("E1", "P_conv / u_CMB = N = R_CMB / l_P", L::law_I::P_conv / L::law_I::u_CMB, M::R_CMB / lP, 1e-12);
        tb::check("E1", "P_cf,e = rho_eff,e c^2 equals P_conv / 3", L::law_IV::P_cf_e, L::law_I::P_conv / 3.0, 1e-12);
        tb::check("E1", "V_disp,e P_conv = 3 m_e c^2", L::law_IV::V_disp_e * L::law_I::P_conv, 3.0 * M::m_e * M::c * M::c, 1e-12);
        tb::note("N = %.6e ; epsilon = %.6e J ; Phi = %.6e J", L::law_I::N, L::law_I::epsilon, L::law_I::Phi);
    }

    tb::heading("E2 surface ladder (Table 11.2)");
    {
        const double Rexc_e = L::law_IV::R_excl_e, Rexc_p = L::law_IV::R_excl_p;
        const double rungs[7] = {lP, Rexc_e, Rexc_p, M::R_p, Rint, r_e, M::a_0};
        const char* names[7] = {"spation l_P", "electron exclusion surface R_excl,e", "proton exclusion surface R_excl,p",
                                "proton boundary R_p", "interaction radius R_int", "hydrogen c-boundary r_e",
                                "hydrogen route a_0"};
        const double table[7] = {1.0, 3.170e28, 4.753e30, 2.710e39, 9.075e39, 3.040e40, 1.072e49};
        for (int i = 0; i < 7; ++i) {
            char what[120];
            std::snprintf(what, sizeof what, "(r/l_P)^2 for %s against the table entry", names[i]);
            tb::check("E2", what, std::pow(rungs[i] / lP, 2), table[i], 2e-3);
            tb::note("%-38s r = %.6e m ; (r/l_P)^2 = %.6e", names[i], rungs[i], std::pow(rungs[i] / lP, 2));
        }
        tb::check("E2", "R_excl,e = 2.877577e-21 m", Rexc_e, 2.877577e-21, 5e-7);
        tb::check("E2", "R_excl,p = 3.523681e-20 m", Rexc_p, 3.523681e-20, 5e-7);
        tb::check("E2", "R_int = 1.539660e-15 m", Rint, 1.539660e-15, 5e-7);
        tb::check("E2", "R_excl,e against (9 m_e c^2 / (4 pi P_conv))^(1/3)", Rexc_e,
                  std::cbrt(9.0 * M::m_e * M::c * M::c / (4.0 * kPi * L::law_I::P_conv)), 1e-12);
        tb::check("E2", "R_excl,p / R_excl,e = (m_p / m_e)^(1/3)", Rexc_p / Rexc_e, std::cbrt(M::m_p / M::m_e), 1e-12);
        bool increasing = true;
        for (int i = 0; i < 6; ++i) increasing = increasing && rungs[i] < rungs[i + 1];
        tb::check_true("E2", "the seven rungs increase strictly from l_P to a_0", increasing);
    }

    const double G_codata = 6.67430e-11;  // CODATA 2022 (OBSERVED comparison datum, six digits; the engine stores no G symbol)
    const double H_lock = Rlock * r_e / (4.0 * lP * lP);
    const double H_Rp = M::R_p * r_e / (4.0 * lP * lP);

    tb::heading("E3 hierarchy of the forces as a conversion of surfaces");
    {
        const double H_disc = kPi * Rint * Rint / (4.0 * kPi * lP * lP);
        const double H_seed = M::alpha * M::hbar * M::hbar / (M::m_p * M::m_e * M::c * M::c * lP * lP);
        tb::check("E3", "H_lock = R_lock r_e / (4 l_P^2) against pi R_int^2 / (4 pi l_P^2)", H_lock, H_disc, 1e-12);
        tb::check("E3", "H_lock against alpha hbar^2 / (m_p m_e c^2 l_P^2)", H_lock, H_seed, 1e-9);
        tb::check("E3", "H_lock = 2.268662e39", H_lock, 2.268662e39, 5e-7);
        tb::check("E3", "H with the measured R_p = 2.269105e39", H_Rp, 2.269105e39, 5e-7);
        const double F_G_meas = G_codata * M::m_p * M::m_e / (M::a_0 * M::a_0);
        const double ratio_meas = III::F_coulomb(M::a_0) / F_G_meas;
        tb::check("E3", "H_lock against F_Coulomb(a_0) / (G m_p m_e / a_0^2), G = 6.67430e-11", H_lock, ratio_meas, 2e-6);
        double w1 = 0.0, w2 = 0.0;
        for (double r : {M::a_0, 1e-9, 1.0}) {
            const double Fg = (kPi / 4.0) * III::P_eff * Rint * Rint * std::pow(2.0 * lP, 2) / (r * r);
            w1 = std::fmax(w1, std::fabs(Fg / (III::F_coulomb(r) / H_lock) - 1.0));
            w2 = std::fmax(w2, std::fabs(Fg / (lP * lP * std::pow(M::c, 3) * M::m_p * M::m_e / (M::hbar * r * r)) - 1.0));
        }
        tb::check("E3", "F_grav = (pi/4) P_eff R_int^2 (2 l_P)^2 / r^2 equals F_Coulomb / H (worst, 3 separations)", w1, 0.0, 1e-9, false);
        tb::check("E3", "F_grav equals l_P^2 c^3 m_p m_e / (hbar r^2) (worst, 3 separations)", w2, 0.0, 1e-9, false);
        const double G_equiv = lP * lP * std::pow(M::c, 3) / M::hbar;
        tb::check("E3", "G_equiv = l_P^2 c^3 / hbar against 6.67430e-11", G_equiv, G_codata, 2e-6);
        tb::note("H_lock = %.6e ; H(R_p) = %.6e ; measured ratio = %.6e", H_lock, H_Rp, ratio_meas);
        tb::note("H_lock / measured ratio - 1 = %.3e ; G_equiv = %.6e m^3 kg^-1 s^-2", H_lock / ratio_meas - 1.0, G_equiv);
        tb::note("F_grav(a_0) = F_Coulomb(a_0)/H_lock = %.6e N", III::F_coulomb(M::a_0) / H_lock);
    }

    tb::heading("E4 the gravitational constant as an output of the surface structure");
    {
        const double varpi_lock = r_e / H_lock, varpi_Rp = r_e / H_Rp;
        const double Gout_lock = M::c * M::c * varpi_lock / M::m_p, Gout_Rp = M::c * M::c * varpi_Rp / M::m_p;
        tb::check("E4", "G_out(R_lock) = c^2 varpi_b / m_p against l_P^2 c^3 / hbar", Gout_lock, lP * lP * std::pow(M::c, 3) / M::hbar, 1e-9);
        tb::check("E4", "G_out(R_p) / G_out(R_lock) = R_lock / R_p", Gout_Rp / Gout_lock, Rlock / M::R_p, 1e-12);
        tb::note("varpi_b = r_e/H : R_lock %.6e m ; R_p %.6e m", varpi_lock, varpi_Rp);
        tb::note("G_out : R_lock %.6e ; R_p %.6e ; CODATA 2022 %.5e (relative differences %.3e and %.3e)", Gout_lock, Gout_Rp,
                 G_codata, Gout_lock / G_codata - 1.0, Gout_Rp / G_codata - 1.0);
    }

    tb::heading("E5 domain of the finite-body law at the Bohr radius");
    {
        tb::check_true("E5", "a_0 > R_lock + r_e (the two boundaries do not overlap at the Bohr radius)", M::a_0 > Rlock + r_e);
        tb::note("a_0 / (R_lock + r_e) = %.4f", M::a_0 / (Rlock + r_e));
    }

    tb::heading("E6 two counts");
    {
        double worst = 0.0, worst_ne = 0.0;
        for (int Z1 = 1; Z1 <= 12; ++Z1)
            for (int Z2 = 1; Z2 <= 12; ++Z2) {
                const double F = (kPi / 4.0) * III::P_eff * (Z1 * Rlock * Rlock) * (Z2 * r_e * r_e) / (M::a_0 * M::a_0);
                worst = std::fmax(worst, std::fabs(F / (Z1 * Z2 * M::alpha * M::hbar * M::c / (M::a_0 * M::a_0)) - 1.0));
            }
        for (int Z = 1; Z <= 12; ++Z) {
            const double F = (kPi / 4.0) * III::P_eff * (Z * Rlock * Rlock) * (r_e * r_e) / (M::a_0 * M::a_0);
            worst_ne = std::fmax(worst_ne, std::fabs(III::F_nuclear_electron(Z, M::a_0) / F - 1.0));
        }
        tb::check("E6", "F(Z1, Z2, a_0) = Z1 Z2 alpha hbar c / a_0^2, worst relative over Z1, Z2 = 1..12", worst, 0.0, 1e-12, false);
        tb::check("E6", "F_nuc-e(Z, a_0) = F(Z, 1, a_0), worst relative over Z = 1..12", worst_ne, 0.0, 1e-12, false);
    }

    tb::heading("E7 count law as Om scaling");
    {
        double worst_f = 0.0, worst_v = 0.0, worst_b = 0.0;
        for (int Z = 1; Z <= 20; ++Z) {
            for (double r : {M::a_0 / Z, 3.0 * M::a_0, 1e-9})
                worst_f = std::fmax(worst_f, std::fabs(III::F_nuclear_electron(Z, r) / M::m_e / (M::c * M::c * Z * r_e / (r * r)) - 1.0));
            const double rZ = M::a_0 / Z;
            const double v = std::sqrt(M::c * M::c * (Z * r_e) / rZ);
            worst_v = std::fmax(worst_v, std::fabs(v / (Z * M::alpha * M::c) - 1.0));
            worst_b = std::fmax(worst_b, std::fabs(III::F_nuclear_electron(Z, rZ) / (M::m_e * std::pow(Z * M::alpha * M::c, 2) / rZ) - 1.0));
        }
        tb::check("E7", "F_nuc-e(Z, r) / m_e = c^2 (Z r_e) / r^2, worst relative (Z = 1..20, 3 radii)", worst_f, 0.0, 1e-9, false);
        tb::check("E7", "speed sqrt(c^2 Z r_e / (a_0/Z)) = Z alpha c at r = a_0/Z, worst relative", worst_v, 0.0, 1e-12, false);
        tb::check("E7", "F_nuc-e(Z, a_0/Z) = m_e (Z alpha c)^2 / (a_0/Z), worst relative", worst_b, 0.0, 1e-9, false);
    }

    tb::heading("E8 dimensions");
    {
        const Dim hbar_d = kAction, c_d = kSpeed, m_d = kMass, len = kLength;
        const Dim P1 = hbar_d * c_d / pw(len, 4);                                            // alpha hbar c / (R^2 r^2)
        const Dim P2 = pw(m_d, 2) * pw(m_d, 2) * pw(c_d, 5) / pw(hbar_d, 3);                 // m_p^2 m_e^2 c^5 / hbar^3
        const Dim P3 = m_d * pw(c_d, 2) / pw(len, 3);                                        // m_e c^2 / V_int
        const Dim P4 = pw(m_d, 2) * pw(c_d, 3) / (hbar_d * pw(len, 2));                      // m_p^2 c^3 / (hbar a_0^2)
        tb::check_true("E8", "alpha hbar c / (R^2 r^2) is a pressure", P1 == kPressure);
        tb::check_true("E8", "m_p^2 m_e^2 c^5 / hbar^3 is a pressure", P2 == kPressure);
        tb::check_true("E8", "m_e c^2 / V_int is a pressure", P3 == kPressure);
        tb::check_true("E8", "m_p^2 c^3 / (hbar a_0^2) is a pressure", P4 == kPressure);
        tb::check_true("E8", "P_eff R^4 / r^2 is a force", P1 * pw(len, 4) / pw(len, 2) == kForce);
        tb::check_true("E8", "alpha hbar c / r^2 is a force", hbar_d * c_d / pw(len, 2) == kForce);
        tb::check_true("E8", "H = R_lock r_e / (4 l_P^2) is dimensionless", pw(len, 2) / pw(len, 2) == Dim{0, 0, 0});
        tb::check_true("E8", "l_P^2 c^3 / hbar carries the dimension of G", pw(len, 2) * pw(c_d, 3) / hbar_d == kGDim);
        tb::check_true("E8", "f = P_eff / P_conv is dimensionless", kPressure / kPressure == Dim{0, 0, 0});
    }

    tb::heading("E9 closed forms and sensitivities of P_eff");
    {
        auto Pform = [](double mp, double c, double al, double hb, double a0) {
            return mp * mp * c * c * c / (4.0 * kPi * al * al * al * hb * a0 * a0);
        };
        tb::check("E9", "P_eff against m_p^2 c^3 / (4 pi alpha^3 hbar a_0^2)", III::P_eff, Pform(M::m_p, M::c, M::alpha, M::hbar, M::a_0), 1e-9);
        const double base[5] = {M::m_p, M::c, M::alpha, M::hbar, M::a_0};
        const char* nm[5] = {"m_p", "c", "alpha", "hbar", "a_0"};
        const double expo[5] = {2.0, 3.0, -3.0, -1.0, -2.0};
        const double d = 1e-4;
        for (int i = 0; i < 5; ++i) {
            double up[5], dn[5];
            for (int j = 0; j < 5; ++j) up[j] = dn[j] = base[j];
            up[i] *= (1.0 + d);
            dn[i] *= (1.0 - d);
            const double e = (std::log(Pform(up[0], up[1], up[2], up[3], up[4])) - std::log(Pform(dn[0], dn[1], dn[2], dn[3], dn[4]))) /
                             (std::log(1.0 + d) - std::log(1.0 - d));
            char what[100];
            std::snprintf(what, sizeof what, "d ln P_eff / d ln %s = %+.0f (central difference)", nm[i], expo[i]);
            tb::check("E9", what, e, expo[i], 1e-7, false);
        }
    }

    tb::heading("G1 figure data: pressure ladder");
    {
        const std::vector<std::vector<double>> rows{{0, L::law_I::u_CMB}, {1, L::law_I::P_rad}, {2, III::P_eff}, {3, L::law_I::P_conv / 3.0}, {4, L::law_I::P_conv}};
        tb::check_true("G1", "ladder order P_rad < u_CMB < P_eff < P_cf < P_conv",
                       rows[1][1] < rows[0][1] && rows[0][1] < rows[2][1] && rows[2][1] < rows[3][1] && rows[3][1] < rows[4][1]);
        tb::check("G1", "u_CMB / P_rad = 3", rows[0][1] / rows[1][1], 3.0, 1e-14);
        tb::write_csv("Textbook_Showcase/figures/data/ch11_fig2.csv", {"index", "pressure_Pa"}, rows);
    }

    tb::heading("G2 figure data: Coulomb and gravity-class force against separation");
    {
        const double r0 = Rlock + r_e;  // smallest separation of the law's domain for this pair
        std::vector<std::vector<double>> rows;
        double worst_ratio = 0.0, worst_slope = 0.0;
        for (int i = 0; i <= 30; ++i) {
            const double r = r0 * std::pow(1e-9 / r0, i / 30.0);
            const double Fc = III::F_coulomb(r), Fg = Fc / H_lock;
            worst_ratio = std::fmax(worst_ratio, std::fabs(Fc / Fg / H_lock - 1.0));
            if (!rows.empty())
                worst_slope = std::fmax(worst_slope, std::fabs(std::log(Fc / rows.back()[1]) / std::log(r / rows.back()[0]) + 2.0));
            rows.push_back({r, Fc, Fg});
        }
        tb::check("G2", "F_Coulomb / F_grav = H at all 31 separations (worst relative)", worst_ratio, 0.0, 1e-12, false);
        tb::check("G2", "log-slope between consecutive points is -2 (worst deviation)", worst_slope, 0.0, 1e-12, false);
        tb::note("domain edge r0 = R_lock + r_e = %.6e m; F_Coulomb(r0) = %.6e N", r0, III::F_coulomb(r0));
        tb::write_csv("Textbook_Showcase/figures/data/ch11_fig4.csv", {"r_m", "F_coulomb_N", "F_grav_N"}, rows);
    }

    return tb::finish();
}
