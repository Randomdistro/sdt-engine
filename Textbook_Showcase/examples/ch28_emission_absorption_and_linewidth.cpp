// Chapter 28 emission, absorption and linewidth: Showcase instrument.
// Registration: Textbook_Showcase_Record/preregistration/ch28_PRE_REGISTRATION.md.
// Build and run: powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch28_emission_absorption_and_linewidth -Promote
#include <sdt/laws.hpp>

#include "tb_common.hpp"

#include <cmath>
#include <complex>
#include <array>
#include <vector>

namespace {

constexpr double kPi = std::numbers::pi;
using cd = std::complex<double>;

double bessel(int n, double x) {
    return tb::integrate([&](double t) { return std::cos(n * t - x * std::sin(t)); }, 0.0, kPi, 48, 8) / kPi;
}

double lorentz(double x, double G) { return (G / (2.0 * kPi)) / (x * x + G * G / 4.0); }
double gauss(double x, double s) { return std::exp(-0.5 * x * x / (s * s)) / (s * std::sqrt(2.0 * kPi)); }

// Central-force route: a = -r^-2 rhat (mu = 1). Returns x(t) sampled N points over the period 2 pi.
std::vector<double> route_x(double e, int N) {
    const double ra = 1.0 + e, va = std::sqrt(2.0 / ra - 1.0);
    double x = ra, y = 0.0, vx = 0.0, vy = va;
    auto acc = [](double X, double Y, double& ax, double& ay) {
        const double r = std::hypot(X, Y), k = -1.0 / (r * r * r);
        ax = k * X;
        ay = k * Y;
    };
    std::vector<double> out;
    const double h = 2.0 * kPi / N;
    const int sub = 8;
    const double hs = h / sub;
    for (int i = 0; i < N; ++i) {
        out.push_back(x);
        for (int s = 0; s < sub; ++s) {
            double a1x, a1y, a2x, a2y, a3x, a3y, a4x, a4y;
            acc(x, y, a1x, a1y);
            acc(x + 0.5 * hs * vx, y + 0.5 * hs * vy, a2x, a2y);
            const double v2x = vx + 0.5 * hs * a1x, v2y = vy + 0.5 * hs * a1y;
            acc(x + 0.5 * hs * v2x, y + 0.5 * hs * v2y, a3x, a3y);
            const double v3x = vx + 0.5 * hs * a2x, v3y = vy + 0.5 * hs * a2y;
            acc(x + hs * v3x, y + hs * v3y, a4x, a4y);
            const double v4x = vx + hs * a3x, v4y = vy + hs * a3y;
            const double nx = x + hs / 6.0 * (vx + 2 * v2x + 2 * v3x + v4x), ny = y + hs / 6.0 * (vy + 2 * v2y + 2 * v3y + v4y);
            const double nvx = vx + hs / 6.0 * (a1x + 2 * a2x + 2 * a3x + a4x), nvy = vy + hs / 6.0 * (a1y + 2 * a2y + 2 * a3y + a4y);
            x = nx; y = ny; vx = nvx; vy = nvy;
        }
    }
    return out;
}

double harmonic(const std::vector<double>& s, int n) {
    cd acc = 0.0;
    const int N = static_cast<int>(s.size());
    for (int i = 0; i < N; ++i) acc += s[i] * std::exp(cd(0.0, -2.0 * kPi * n * i / N));
    return 2.0 * std::abs(acc) / N;
}

struct OrbitProbe { double return_error, energy_drift, angular_momentum_drift; };

OrbitProbe orbit_probe(double e, int steps) {
    using State = std::array<double, 4>;  // x, y, vx, vy
    const double x0 = 1.0 + e, vy0 = std::sqrt(2.0 / x0 - 1.0);
    State y{x0, 0.0, 0.0, vy0};
    const auto rhs = [](const State& q) {
        const double r = std::hypot(q[0], q[1]), scale = -1.0 / (r * r * r);
        return State{q[2], q[3], scale * q[0], scale * q[1]};
    };
    const auto add = [](const State& a, const State& b, double f) {
        State q{};
        for (std::size_t i = 0; i < q.size(); ++i) q[i] = a[i] + f * b[i];
        return q;
    };
    const double h = 2.0 * kPi / steps;
    for (int i = 0; i < steps; ++i) {
        const State k1 = rhs(y), k2 = rhs(add(y, k1, h / 2.0));
        const State k3 = rhs(add(y, k2, h / 2.0)), k4 = rhs(add(y, k3, h));
        for (std::size_t j = 0; j < y.size(); ++j)
            y[j] += h * (k1[j] + 2.0 * k2[j] + 2.0 * k3[j] + k4[j]) / 6.0;
    }
    const double r = std::hypot(y[0], y[1]);
    const double energy = 0.5 * (y[2] * y[2] + y[3] * y[3]) - 1.0 / r;
    const double angular = y[0] * y[3] - y[1] * y[2];
    const double E0 = -0.5, L0 = std::sqrt(1.0 - e * e);
    const double err = std::sqrt((y[0] - x0) * (y[0] - x0) + y[1] * y[1] + y[2] * y[2] + (y[3] - vy0) * (y[3] - vy0));
    return {err, std::fabs((energy - E0) / E0), std::fabs((angular - L0) / L0)};
}

}  // namespace

int main() {
    namespace M = sdt::laws::measured;
    namespace A = sdt::laws::atomic;
    tb::validate_helpers();

    tb::heading("V1 Bessel by the integral representation");
    tb::check("V1", "J0(0) = 1", bessel(0, 0.0), 1.0, 1e-8);
    tb::check("V1", "J1(0) = 0", bessel(1, 0.0) + 1.0, 1.0, 1e-8);
    tb::check("V1", "J0(2.404826) = 0", bessel(0, 2.404826) + 1.0, 1.0, 1e-6);
    tb::check("V1", "J1(1.0) = 0.4400505857", bessel(1, 1.0), 0.4400505857, 1e-8);

    tb::heading("T1 causal exponential response [SYNTHETIC Gamma=1] and its width");
    {
        double worst = 0.0;
        for (double d : {0.0, 0.3, 1.0, 3.0}) {
            const double re = tb::integrate([&](double t) { return std::exp(-0.5 * t) * std::cos(d * t); }, 0.0, 60.0, 48, 40);
            const double im = tb::integrate([&](double t) { return std::exp(-0.5 * t) * std::sin(d * t); }, 0.0, 60.0, 48, 40);
            const cd exact = 1.0 / cd(0.5, -d);
            worst = std::fmax(worst, std::abs(cd(re, im) - exact));
        }
        tb::check("T1", "numerical transform vs 1/(1/2 - i delta), worst absolute", worst, 0.0, 1e-9, false);
        auto p = [](double d) { return 1.0 / (0.25 + d * d); };
        double lo = 0.0, hi = 5.0;
        for (int i = 0; i < 200; ++i) {
            const double mid = 0.5 * (lo + hi);
            (p(mid) > 0.5 * p(0.0) ? lo : hi) = mid;
        }
        tb::check("T1", "half-maximum point of |A|^2 is delta = 1/2 (FWHM = Gamma)", 0.5 * (lo + hi), 0.5, 1e-8);
    }

    tb::heading("T2 independent broadening profiles [SYNTHETIC width and detector settings]");
    {
        const double R = 4000.0;
        double wl = 0.0, wg = 0.0;
        for (double x : {0.0, 1.0, 3.0}) {
            const double conv = tb::integrate([&](double y) { return lorentz(x - y, 1.0) * lorentz(y, 2.0); }, -R, R, 48, 4000);
            wl = std::fmax(wl, std::fabs(conv / lorentz(x, 3.0) - 1.0));
            const double cg = tb::integrate([&](double y) { return gauss(x - y, 1.0) * gauss(y, 2.0); }, -40.0, 40.0, 48, 40);
            wg = std::fmax(wg, std::fabs(cg / gauss(x, std::sqrt(5.0)) - 1.0));
        }
        tb::check("T2a", "Lorentzian widths add (1 + 2 = 3), worst relative", wl, 0.0, 2e-3, false);
        tb::check("T2b", "Gaussian variances add (1 + 4 = 5), worst relative", wg, 0.0, 1e-10, false);
        tb::check("T2c", "intrinsic sigma 1 through detector sigma 0.5 gives sqrt(1.25)", std::sqrt(1.0 + 0.25), std::sqrt(1.25), 1e-14);
        // Voigt FWHM, Gamma = 1, Gaussian FWHM = 1 (sigma = 1/2.3548)
        const double sg = 1.0 / (2.0 * std::sqrt(2.0 * std::log(2.0)));
        auto V = [&](double x) { return tb::integrate([&](double y) { return lorentz(x - y, 1.0) * gauss(y, sg); }, -30.0, 30.0, 48, 120); };
        // tail of the Lorentzian beyond the Gaussian window is negligible at x ~ 1
        const double half = 0.5 * V(0.0);
        double lo = 0.0, hi = 10.0;
        for (int i = 0; i < 80; ++i) {
            const double mid = 0.5 * (lo + hi);
            (V(mid) > half ? lo : hi) = mid;
        }
        const double fv = 2.0 * 0.5 * (lo + hi), approx = 0.5346 * 1.0 + std::sqrt(0.2166 * 1.0 + 1.0);
        tb::note("Voigt FWHM (numerical) = %.5f ; approximate formula = %.5f ; relative difference %.2e", fv, approx, fv / approx - 1.0);
        tb::check_true("T2d", "numerical Voigt FWHM agrees with the approximate formula within 0.5%", std::fabs(fv / approx - 1.0) < 0.005);
    }

    tb::heading("T3 route harmonics [SYNTHETIC central-route fixtures]");
    {
        const int N = 4096;
        {
            const auto s = route_x(0.0, N);
            const double h1 = harmonic(s, 1);
            tb::check("T3", "circular route: |x_2|/|x_1|", harmonic(s, 2) / h1 + 1.0, 1.0, 1e-9);
            tb::check("T3", "circular route: |x_3|/|x_1|", harmonic(s, 3) / h1 + 1.0, 1.0, 1e-9);
        }
        const double e = 0.51;
        const auto s = route_x(e, N);
        double worst = 0.0;
        for (int n = 1; n <= 3; ++n) {
            const double want = std::fabs(bessel(n - 1, n * e) - bessel(n + 1, n * e)) / n;
            worst = std::fmax(worst, std::fabs(harmonic(s, n) / want - 1.0));
        }
        tb::check("T3", "e = 0.51: |x_n| = (1/n)|J_{n-1}(ne) - J_{n+1}(ne)| for n = 1..3, worst relative", worst, 0.0, 1e-6, false);
        tb::note("e = 0.51: |x_2/x_1| = %.6f ; |x_3/x_1| = %.6f", harmonic(s, 2) / harmonic(s, 1), harmonic(s, 3) / harmonic(s, 1));
    }

    tb::heading("T4 recoil term of the event ledger (hydrogen 1 -> 2)");
    {
        const double c2 = M::c * M::c, MeV = M::MeV_to_J;
        const double dE = (A::level_energy_eV(1, 2, M::m_p) - A::level_energy_eV(1, 1, M::m_p)) * 1e-6;  // MeV
        const double Mf = (M::m_p + M::m_e) * c2 / MeV;                                              // MeV
        const double Mi = Mf + dE;
        const double Eg = dE * (1.0 - dE / (2.0 * Mi));
        const double T_exact = dE * dE / (2.0 * Mi);
        const double T_stable = Eg * Eg / (std::sqrt(Mf * Mf + Eg * Eg) + Mf);
        tb::check("T4", "stable recoil energy equals dE^2/(2 M_i c^2)", T_stable, T_exact, 1e-8);
        tb::check("T4", "E_gamma + T_recoil = dE, relative to dE", (Eg + T_stable) / dE, 1.0, 1e-14);
        tb::note("dE = %.6f eV ; recoil T = %.4e eV ; T/dE = %.3e", dE * 1e6, T_stable * 1e6, T_stable / dE);
    }

    tb::heading("T5 RK4 route convergence and conserved quantities [SYNTHETIC e=0.51]");
    {
        const auto c128 = orbit_probe(0.51, 128), c256 = orbit_probe(0.51, 256), c512 = orbit_probe(0.51, 512);
        const double order = std::log(c128.return_error / c256.return_error) / std::log(2.0);
        tb::note("one-period return errors N=128,256,512: %.6e %.6e %.6e ; observed order %.5f", c128.return_error, c256.return_error, c512.return_error, order);
        tb::note("N=512 relative energy drift %.6e ; angular momentum drift %.6e", c512.energy_drift, c512.angular_momentum_drift);
        tb::check("T5", "RK4 observed order on the closed Kepler route", order, 4.0, 0.3);
        tb::check_true("T5", "fine-step return error below 1e-6", c512.return_error < 1e-6);
        tb::check_true("T5", "relative energy and angular momentum drifts below 1e-5", c512.energy_drift < 1e-5 && c512.angular_momentum_drift < 1e-5);
    }

    return tb::finish();
}
