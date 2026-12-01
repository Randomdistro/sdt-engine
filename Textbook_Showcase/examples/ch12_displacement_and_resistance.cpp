// Chapter 12 edition instrument: dipole resistance, engaged volume, floor and volume ledger.
// Criteria registered in Textbook_Showcase_Record/preregistration/ch12_PRE_REGISTRATION.md.
// Build and run: powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch12_displacement_and_resistance -Promote
#include <sdt/laws.hpp>

#include "tb_common.hpp"

#include <cmath>
#include <functional>

namespace {
constexpr double kPi = std::numbers::pi;
double sphere(const std::function<double(double)>& f) {
    return 2.0 * kPi * tb::integrate(f, -1.0, 1.0, 48, 16);
}
}  // namespace

int main() {
    namespace L = sdt::laws;
    namespace M = sdt::laws::measured;
    namespace IV = sdt::laws::law_IV;
    tb::validate_helpers();

    tb::heading("V1 isotropic angular moments");
    tb::check("V1", "integral dOmega = 4 pi", sphere([](double) { return 1.0; }), 4.0 * kPi, 1e-13);
    tb::check("V1", "integral n_z dOmega = 0", sphere([](double mu) { return mu; }), 0.0, 1e-13, false);
    tb::check("V1", "integral n_z squared dOmega = 4 pi / 3", sphere([](double mu) { return mu * mu; }), 4.0 * kPi / 3.0, 1e-13);

    tb::heading("E1 momentum of the displaced content");
    {
        const double v = 0.01 * M::c;
        for (int k = 0; k < 2; ++k) {
            const double V = k == 0 ? IV::V_disp_p : IV::V_disp_e;
            const double mass = IV::mass_from_V_disp(V);
            const double momentum = (V / (M::l_P3 * M::c)) * (L::law_I::Phi / (4.0 * kPi)) *
                                    sphere([&](double mu) { return (1.0 + v * mu / M::c) * mu; });
            tb::check("E1", k == 0 ? "proton p / (m v)" : "electron p / (m v)", momentum / (mass * v), 1.0, 1e-12);
        }
    }

    tb::heading("E2 engaged and wake volumes");
    {
        const double b = 2.5;
        const double quadrature = 4.0 * kPi * tb::integrate(
            [&](double s) { const double r = b * s * s; return r * r * s * 2.0 * b * s; }, 0.0, 1.0, 48, 4);
        const double engaged = IV::locked_engaged_volume_sphere(b);
        const double wake = IV::wake_volume_sphere(b);
        tb::check("E2", "radial lock integral equals engine engaged volume", quadrature, engaged, 1e-12);
        tb::check("E2", "engaged volume = 8 pi b^3 / 7", engaged, 8.0 * kPi * b * b * b / 7.0, 1e-14);
        tb::check("E2", "wake volume = 4 pi b^3 / 21", wake, 4.0 * kPi * b * b * b / 21.0, 1e-14);
        tb::check("E2", "engaged plus wake equals sphere volume", engaged + wake, 4.0 * kPi * b * b * b / 3.0, 1e-14);
        tb::check("E2", "engaged fraction equals 6 / 7", engaged / (4.0 * kPi * b * b * b / 3.0), 6.0 / 7.0, 1e-14);
        tb::note("b = %.1f; engaged = %.12e; wake = %.12e; fractions = 6/7 and 1/7", b, engaged, wake);
    }

    tb::heading("E3 convergence floor");
    {
        const double b = M::R_CMB;
        tb::check("E3", "average resistance density = 2 P_conv / (7 c^2)",
                  IV::convergence_floor::average_resistance_density(b),
                  2.0 * L::law_I::P_conv / (7.0 * M::c * M::c), 1e-12);
        tb::check("E3", "acceleration = 7 c^2 / (6 R_CMB)", IV::convergence_floor::acceleration(b),
                  7.0 * M::c * M::c / (6.0 * b), 1e-12);
        tb::check("E3", "cosmological acceleration agrees with boundary evaluation",
                  IV::convergence_floor::cosmological_acceleration, IV::convergence_floor::acceleration(b), 1e-14);
        tb::note("R_CMB = %.6e m; floor = %.6e m/s^2 (COMPUTED)", b, IV::convergence_floor::acceleration(b));
    }

    tb::heading("E4 exclusion-volume bookkeeping (CONSTRUCTION)");
    {
        struct Case { const char* name; double joint, a, b, binding; };
        const Case cases[] = {{"deuteron", M::m_d, M::m_p, M::m_n, M::B_deuteron},
                              {"triton", M::m_t, M::m_p, 2.0 * M::m_n, M::B_triton},
                              {"helion", M::m_He3, 2.0 * M::m_p, M::m_n, M::B_helion}};
        for (const Case& item : cases) {
            const double Vj = IV::V_disp_from_mass(item.joint);
            const double Vp = IV::V_disp_from_mass(item.a) + IV::V_disp_from_mass(item.b);
            tb::check("E4", (std::string(item.name) + ": resistance change = negative binding energy").c_str(),
                      IV::synchrony_resistance_delta(Vj, Vp), -item.binding * M::MeV_to_J, 1e-9);
            tb::check("E4", (std::string(item.name) + ": volume fraction equals B / (M c^2)").c_str(),
                      (Vp - Vj) / Vj, item.binding * M::MeV_to_J / (item.joint * M::c * M::c), 1e-9);
            tb::note("%s: V_joint %.6e m^3; V_parts %.6e m^3; reduction %.6e m^3",
                     item.name, Vj, Vp, Vp - Vj);
        }
    }

    tb::heading("E5 numerical-factor sensitivity");
    {
        const double volume3 = IV::V_disp_p;
        const double volume6 = 2.0 * volume3;
        const double radius_ratio = IV::exclusion_radius(volume6) / IV::R_excl_p;
        tb::check("E5", "factor 6 doubles the factor-3 exclusion volume", volume6 / volume3, 2.0, 1e-14);
        tb::check("E5", "exclusion-radius ratio equals cube root of 2", radius_ratio, std::cbrt(2.0), 1e-14);
        tb::note("factor 3: V = %.6e m^3, R = %.6e m; factor 6: V = %.6e m^3, R = %.6e m",
                 volume3, IV::R_excl_p, volume6, IV::exclusion_radius(volume6));
    }

    return tb::finish();
}
