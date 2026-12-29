// Chapter 40 — compact objects and singularity tests: worked-example instrument.
// Pre-registration: Textbook_Showcase_Record/preregistration/ch40_SHOWCASE_PRE_REGISTRATION.md.
#include <string>
#include <sdt/laws.hpp>
#include <sdt/galactic.hpp>

#include "tb_common.hpp"

#include <cmath>

namespace {
constexpr double kPi = std::numbers::pi;
// c = Om = 1. Coordinate time inward from r0 to r: F(r0) - F(r); local duration: G(r0) - G(r). Ei is the exponential integral.
double F(double r) { return r * std::exp(2.0 / r) - 2.0 * std::expint(2.0 / r); }
double G(double r) { return r * std::exp(1.0 / r) - std::expint(1.0 / r); }
}  // namespace

int main() {
    namespace M = sdt::laws::measured;
    namespace DC = sdt::laws::depth_closure;
    tb::validate_helpers();
    tb::note("[SYNTHETIC] uniform-density interior and radial propagation initial conditions");
    const double c = M::c;

    tb::heading("V1 antiderivatives");
    {
        double w = 0.0, w2 = 0.0;
        for (double r : {0.2, 0.5, 1.0, 3.0, 10.0}) {
            const double h = 1e-4 * r * r / (1.0 + r);  // step scaled with the steepness of e^(2/r)
            w = std::fmax(w, std::fabs((F(r + h) - F(r - h)) / (2.0 * h) / std::exp(2.0 / r) - 1.0));
            w2 = std::fmax(w2, std::fabs((G(r + h) - G(r - h)) / (2.0 * h) / std::exp(1.0 / r) - 1.0));
        }
        tb::check("V1", "d/dr [r e^(2/r) - 2 Ei(2/r)] = e^(2/r), worst relative", w, 0.0, 1e-7, false);
        tb::check("V1", "d/dr [r e^(1/r) - Ei(1/r)] = e^(1/r), worst relative", w2, 0.0, 1e-7, false);
    }

    tb::heading("T1 the circular branch reaches c at r = Om");
    {
        const double Om = 1476.625;
        double w = std::fabs(DC::v_bound(Om, Om) / c - 1.0);
        w = std::fmax(w, std::fabs(DC::v_bound(Om, Om / 4.0) / c - 2.0));
        bool exceeds = true;
        for (double f : {0.9, 0.5, 0.1, 0.01}) exceeds = exceeds && DC::v_bound(Om, f * Om) > c;
        double w2 = 0.0;
        for (double f : {0.9, 0.5, 2.0, 10.0}) w2 = std::fmax(w2, std::fabs(DC::v_bound(Om, f * Om) / c - std::sqrt(1.0 / f)));
        tb::check("T1", "v/c = 1 at r = Om and 2 at r = Om/4, worst deviation", w, 0.0, 1e-14, false);
        tb::check_true("T1", "v/c exceeds 1 for r/Om = 0.9, 0.5, 0.1, 0.01", exceeds);
        tb::check("T1", "v_bound equals c sqrt(Om/r), worst relative", w2, 0.0, 1e-14, false);
    }

    tb::heading("T2 uniform-density interior is regular");
    {
        const double R = 1.0, om2 = 1.0;  // omega^2 = c^2 varpi / R^3 = 1
        double x = R, v = 0.0;
        const double T = 2.0 * kPi, dt = T / 20000.0;
        int crossings = 0;
        double t = 0.0, last_cross = -1.0, period_est = 0.0, vcentre = 0.0;
        auto acc = [&](double X) { return -om2 * X; };
        for (long i = 0; i < 3 * 20000; ++i) {
            const double k1x = v, k1v = acc(x);
            const double k2x = v + 0.5 * dt * k1v, k2v = acc(x + 0.5 * dt * k1x);
            const double k3x = v + 0.5 * dt * k2v, k3v = acc(x + 0.5 * dt * k2x);
            const double k4x = v + dt * k3v, k4v = acc(x + dt * k3x);
            const double xn = x + dt / 6.0 * (k1x + 2 * k2x + 2 * k3x + k4x), vn = v + dt / 6.0 * (k1v + 2 * k2v + 2 * k3v + k4v);
            if (x > 0.0 && xn <= 0.0) {
                const double tc = t + dt * x / (x - xn);
                ++crossings;
                if (last_cross >= 0.0) period_est = tc - last_cross;
                last_cross = tc;
                vcentre = std::fabs(v + (vn - v) * x / (x - xn));
            }
            x = xn; v = vn; t += dt;
        }
        tb::check("T2", "oscillation period through the centre equals 2 pi/omega", period_est, T, 1e-9);
        tb::check("T2", "speed at the centre equals omega R", vcentre, 1.0, 1e-9);
        const double r = 1e-2;
        tb::check("T2", "uniform sphere acceleration at r = 0.01 R over the point-source value = 1e-6", (om2 * r) / (1.0 / (r * r)), 1e-6, 1e-12);
        tb::note("crossings of the centre in 3 periods: %d ; the acceleration is finite (zero) at the centre, while the point-source value diverges as 1/r^2", crossings);
    }

    tb::heading("T3 radial approach: coordinate time and local duration");
    {
        namespace D = sdt::laws::depth_closure;
        tb::check("T3", "relay speed at r = Om is e^(-2) c", D::c_far(1.0, D::depth(1.0, 1.0)), std::exp(-2.0), 1e-15);
        tb::check("T3", "tick-rate ratio at r = Om is e^(-1)", D::clock_rate(D::depth(1.0, 1.0)), std::exp(-1.0), 1e-15);
        // dr/dt = -e^(-2/r), d tau/dt = e^(-1/r) (c = Om = 1), Simpson in ln r from r = 1.5
        const double marks[4] = {1.0, 0.5, 0.2, 0.1};
        double r = 1.5, t = 0.0, tau = 0.0;
        for (double mark : marks) {
            const int steps = 20000;
            const double u0 = std::log(r), du = (std::log(mark) - u0) / steps;  // equal steps in ln r
            for (int i = 0; i < steps; ++i) {
                const double a = std::exp(u0 + i * du), m = std::exp(u0 + (i + 0.5) * du), b = std::exp(u0 + (i + 1) * du);
                t -= du / 6.0 * (a * std::exp(2.0 / a) + 4.0 * m * std::exp(2.0 / m) + b * std::exp(2.0 / b));
                tau -= du / 6.0 * (a * std::exp(1.0 / a) + 4.0 * m * std::exp(1.0 / m) + b * std::exp(1.0 / b));
            }
            r = mark;
            const std::string at = " at r/Om = " + std::to_string(mark);
            tb::check("T3", ("coordinate time equals F(1.5) - F(r)" + at).c_str(), t, F(1.5) - F(r), 1e-9);
            tb::check("T3", ("local duration equals G(1.5) - G(r)" + at).c_str(), tau, G(1.5) - G(r), 1e-9);
            tb::note("r/Om = %.1f: coordinate time %.6g Om/c ; local duration %.6g Om/c", mark, t, tau);
        }
        double prev = 1e9;
        bool falls = true;
        for (double q : {0.1, 0.05, 0.02}) {
            const double ratio = -F(q) / (0.5 * q * q * std::exp(2.0 / q)), ratio2 = -G(q) / (q * q * std::exp(1.0 / q));
            tb::note("r/Om = %.2f: -F(r) / [(r^2/2) e^(2/r)] = %.5f ; -G(r) / [r^2 e^(1/r)] = %.5f", q, ratio, ratio2);
            falls = falls && std::fabs(ratio - 1.0) < prev;
            prev = std::fabs(ratio - 1.0);
        }
        tb::check_true("T3", "the coordinate time approaches (r^2/2 Om c) e^(2 Om/r) as r falls", falls && prev < 0.03);
    }

    tb::heading("T4 angular-impulse ledger scale (printed)");
    {
        const double Om_sun = sdt::laws::bridge::koppa_Sun, Om_mw = sdt::galactic::milky_way::koppa_mw_m;
        tb::note("h = c Om at r = Om: Sun %.4e m^2/s ; Milky Way baryonic total %.4e m^2/s (specific angular momentum the continuation would have to transfer)", c * Om_sun, c * Om_mw);
    }

    return tb::finish();
}
