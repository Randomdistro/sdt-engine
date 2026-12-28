// Numerical checks for the gravitation paper (paper-06-gravitation.html).
// Standalone: every input is a published value named beside it; no engine header.
// Build: g++ -std=gnu++20 -O2 Release/paper_06_checks.cpp -lquadmath -o paper_06_checks
#include <cmath>
#include <cstdio>
#include <functional>
#include <quadmath.h>

using Q = __float128;
using Profile = std::function<Q(Q)>;      // function of u = Om/r

constexpr double pi = 3.14159265358979323846;
constexpr double c = 299792458.0;                     // SI
constexpr double Om_sun = 1.32712440041279419e20 / (c * c); // DE440 a^3 n^2 product
constexpr double R_sun = 6.957e8;                     // IAU 2015 nominal
constexpr double au = 1.495978707e11;                 // IAU 2012
constexpr double arcsec = pi / 648000.0;

// Apsidal advance per orbit over 6 pi Om/(a(1-e^2)), for clock^2 = A, ruler^2 = B.
// Units Om = c = 1; the apsides fix both constants of the motion.
Q advance_ratio(const Profile& A, const Profile& B, Q a, Q e) {
    const Q u1 = 1 / (a * (1 + e)), u2 = 1 / (a * (1 - e)), p = M_PIq;
    const Q a1 = B(u1) / A(u1), b1 = B(u1), a2 = B(u2) / A(u2), b2 = B(u2);
    const Q E2 = (b1 * u2 * u2 - b2 * u1 * u1) / (a1 * u2 * u2 - a2 * u1 * u1);
    const Q L2 = (E2 * a1 - b1) / (u1 * u1), m = (u1 + u2) / 2, d = (u2 - u1) / 2;
    Q sum = 0;
    const int N = 400;
    for (int i = 0; i < N; ++i) {
        const Q t = p * (i + 0.5Q) / N, u = m - d * cosq(t);
        sum += d * sinq(t) / sqrtq((E2 * B(u) / A(u) - B(u)) / L2 - u * u);
    }
    return (2 * sum * p / N - 2 * p) / (6 * p / (a * (1 - e * e)));
}

// Total bending of a ray of impact parameter b in index n(u); it turns where b*u = n(u).
Q bending(const Profile& n, Q b) {
    Q lo = 0, hi = 2 / b;
    for (int i = 0; i < 220; ++i) { const Q m = (lo + hi) / 2; (m * b < n(m) ? lo : hi) = m; }
    const Q u0 = lo, p = M_PIq;
    Q sum = 0;
    const int N = 40000;
    for (int i = 0; i < N; ++i) {          // u = u0 sin t
        const Q t = p / 2 * (i + 0.5Q) / N, u = u0 * sinq(t), nb = n(u) / b;
        sum += u0 * cosq(t) / sqrtq(nb * nb - u * u);
    }
    return 2 * sum * (p / 2) / N - p;
}

int main() {
    const Profile A = [](Q u) { return expq(-2 * u); }, B = [](Q u) { return expq(2 * u); };
    const Profile Al = [](Q u) { return (1 - u) * (1 - u); }, Bl = [](Q u) { return 1 / ((1 - u) * (1 - u)); };
    const Profile As = [](Q u) { const Q q = (1 - u / 2) / (1 + u / 2); return q * q; };
    const Profile Bs = [](Q u) { const Q q = 1 + u / 2; return q * q * q * q; };
    std::printf("Om_sun = %.3f m\n", Om_sun);

    // JPL approximate elements 1800-2050: a [au], mean-longitude rate [deg/cy], own/solar Om share (DE440 inverse ratios)
    struct P { const char* n; double a, L, inv; } ps[] = {
        {"Mercury", 0.38709927, 149472.67411175, 6023682}, {"Venus", 0.72333566, 58517.81538729, 408523.72},
        {"Earth-Moon", 1.00000261, 35999.37244981, 328900.56}, {"Mars", 1.52371034, 19140.30268499, 3098703.6},
        {"Jupiter", 5.20288700, 3034.74612775, 1047.3486}, {"Saturn", 9.53667594, 1222.49362201, 3497.9018}};
    std::puts("\nplanet: Om_pair = a^3 n^2/c^2, minus own share, vs solar");
    for (auto& p : ps) {
        const double n = p.L * pi / 180 / (36525 * 86400.0), k = std::pow(p.a * au, 3) * n * n / (c * c);
        const double s = k / (1 + 1 / p.inv);
        std::printf("%-11s v=%.3f km/s  pair %.3f  solar %.3f m  %+.4f%%\n", p.n, n * p.a * au / 1e3, k, s, 100 * (s / Om_sun - 1));
    }

    const double am = 0.38709927 * au, em = 0.20563593, orbits = 149472.67411175 / 360;
    const double per = 6 * pi * Om_sun / (am * (1 - em * em)), cy = per * orbits / arcsec;
    const Q x = am / Om_sun;
    std::printf("\nMercury closed form %.4f\"/cy\n", cy);
    std::printf("  instrument check, Schwarzschild ratio %.7f\n", (double)advance_ratio(As, Bs, x, em));
    std::printf("  exponential ratio %.7f -> %.4f\"\n", (double)advance_ratio(A, B, x, em), cy * (double)advance_ratio(A, B, x, em));
    std::printf("  linear ratio      %.7f -> %.4f\"\n", (double)advance_ratio(Al, Bl, x, em), cy * (double)advance_ratio(Al, Bl, x, em));

    const double z = Om_sun / R_sun;
    std::printf("\nlimb depth %.6e  c z = %.2f m/s; to 1 au %.2f m/s\n", z, c * z, c * (z - Om_sun / au));
    std::printf("limb bending 4z = %.5f\"\n", 4 * z / arcsec);
    const Q b = 1e4;
    const Profile ne = [](Q u) { return expq(2 * u); };
    const Profile ns = [](Q u) { const Q q = 1 + u / 2; return q * q * q / (1 - u / 2); };
    const double ce = (double)((bending(ne, b) - 4 / b) * b * b), cs = (double)((bending(ns, b) - 4 / b) * b * b);
    std::printf("second-order coefficients: exponential %.4f (4pi=%.4f), Schwarzschild %.4f (15pi/4=%.4f); limb gap %.3f uas\n",
                ce, 4 * pi, cs, 15 * pi / 4, (ce - cs) * z * z / arcsec * 1e6);
    std::printf("Earth-Mars grazing round trip %.2f us\n", 2e6 * 2 * Om_sun / c * std::log(4 * au * 1.52371034 * au / (R_sun * R_sun)));

    // Gravity Probe B: 642 km polar orbit
    const double kE = 3.986004418e14 / (c * c), r = 7.0274e6;
    std::printf("GP-B geodetic %.1f mas/yr (Om_earth %.4f mm)\n",
                1.5 * std::pow(kE / r, 1.5) * c / r * 365.25 * 86400 / arcsec * 1e3, kE * 1e3);

    // Dragged shell: u = 4 sum z_i v_i; q from NASA Earth fact sheet
    const double q0 = 0.3308, RE = 6.3781366e6, W = 7.292115e-5, mas = arcsec * 1e-3, yr = 365.25 * 86400;
    const double zs = 1e-6, vs = 1e-4;                       // c = 1: compose light speed with source velocity
    const auto along = [&](double s) { const double w0 = s * std::exp(-2 * zs); return (w0 + vs) / (1 + w0 * vs); };
    std::printf("relay drift / (z v) = %.4f\n", (along(1) + along(-1)) / 2 / (zs * vs));
    const double shell = 2 * q0 * kE / RE;
    std::printf("shell at ground: %.3e of Earth rate, %.2e m/s\n", shell, shell * W * RE);
    std::printf("GP-B dragged-shell rate %.2f mas/yr; node LARES %.1f, LAGEOS %.1f, LAGEOS 2 %.1f mas/yr\n",
                q0 * kE * RE * RE * W / (2 * r * r * r) * std::cos(16.84 * pi / 180) * yr / mas,
                2 * q0 * kE * RE * RE * W / std::pow(7.8205e6, 3) * yr / mas,
                2 * q0 * kE * RE * RE * W / std::pow(12.270e6, 3) * yr / mas,
                2 * q0 * kE * RE * RE * W / std::pow(12.163e6, 3) * yr / mas);

    // Strong field, units Om=c=1
    const double ri = 3 + std::sqrt(5.0), w = std::exp(-2 / ri) / (ri * std::sqrt(ri - 1)), sch = std::pow(6, -1.5);
    std::printf("\ninnermost orbit r=%.4f  Om*Omega/c=%.6f  vs GR %.6f (%.2f%%)\n", ri, w, sch, 100 * (w / sch - 1));
    std::printf("critical impact 2e=%.4f vs 3sqrt3=%.4f (%+.2f%%)\n", 2 * M_E, 3 * std::sqrt(3.0), 100 * (2 * M_E / (3 * std::sqrt(3.0)) - 1));
    for (double d : {0.10, 0.17, 0.25})
        std::printf("surface depth %.2f: 1+shift exp %.4f, GR (areal radius of same surface) %.4f\n", d, std::exp(d), 1 / std::sqrt(1 - 2 * d * std::exp(-d)));
    std::printf("innermost-orbit wave frequency, 70.6 suns: Om %.1f km, %.1f Hz (GR form %.1f Hz)\n",
                70.6 * Om_sun / 1e3, c * w / (pi * 70.6 * Om_sun), c * sch / (pi * 70.6 * Om_sun));

    // B1913+16 (Weisberg & Huang 2016): timing-only chain
    const double Pb = 0.322997448918 * 86400, e = 0.6171340, wd = 4.226585, g = 4.307e-3;
    const double zo = wd * pi / 180 * Pb / (365.25 * 86400) * (1 - e * e) / (6 * pi);
    const double q = g * 2 * pi / Pb / (e * zo), f = (std::sqrt(1 + 4 * q) - 1) / 2, eta = f * (1 - f);
    const double F = (1 + 73. / 24 * e * e + 37. / 96 * e * e * e * e) / std::pow(1 - e * e, 3.5);
    std::printf("\nB1913+16: orbital depth %.4e companion share %.4f  Pdot(quadrupole) %.4e s/s\n", zo, f, -192 * pi / 5 * eta * std::pow(zo, 2.5) * F);
    // Section 5.7: points where two bodies' shells are equally thick, and equally deep.
    // Both are found by bisection on the line of centres, not from the closed forms.
    struct Pair { const char* n; double q, d, R; }; // Om ratio, separation [m], smaller body's radius [m]
    const double kg = 6.6743e-11 * 1e24, S = 1.32712440041e20, E = 3.986004418e14, J = 1.26686534e17, T = 3.7931206e16, N = kg * 102.4092;
    const Pair pairs[] = {
        {"Sun-Mercury", S / (kg * 0.330103), 0.38709927 * au, 2.4394e6}, {"Sun-Venus", S / (kg * 4.86731), 0.72333566 * au, 6.0518e6},
        {"Sun-Earth", S / E, 1.00000261 * au, 6.3710084e6}, {"Sun-Mars", S / (kg * 0.641691), 1.52371034 * au, 3.3895e6},
        {"Sun-Jupiter", S / J, 5.20288700 * au, 7.1492e7}, {"Sun-Saturn", S / T, 9.53667594 * au, 6.0268e7},
        {"Sun-Uranus", S / (kg * 86.8099), 19.18916464 * au, 2.5559e7}, {"Sun-Neptune", S / N, 30.06992276 * au, 2.4764e7},
        {"Earth-Moon", E / 4.902800e12, 3.844e8, 1.7374e6}, {"Mars-Phobos", kg * 0.641691 / 7.087e5, 9.375e6, 1.108e4},
        {"Jupiter-Io", J / 5.95991547e12, 4.218e8, 1.82149e6}, {"Jupiter-Callisto", J / 7.1792834e12, 1.8827e9, 2.4103e6},
        {"Saturn-Titan", T / 8.9781371e12, 1.2219e9, 2.57476e6}, {"Neptune-Triton", N / 1.42849546e12, 3.548e8, 1.3526e6}};
    std::puts("\npair: Om ratio | equal thickness: r1/r2, squared, r2 km (radii) | equal depth: r1/r2, r2 km (radii) | balance point from larger, km");
    for (const auto& p : pairs) {
        auto meet = [&](int power) {
            double lo = p.d * 1e-12, hi = p.d * (1 - 1e-12);
            for (int i = 0; i < 200; ++i) { const double r = std::sqrt(lo * hi); (std::pow((p.d - r) / r, power) > p.q ? lo : hi) = r; }
            return lo;
        };
        const double t = meet(2), z = meet(1), kt = (p.d - t) / t, kz = (p.d - z) / z;
        std::printf("%-16s %.6g | %.6g %.6g %.6g (%.3g) | %.6g %.6g (%.3g) | %.6g\n", p.n, p.q, kt, kt * kt, t / 1e3, t / p.R, kz, z / 1e3, z / p.R, p.d / (1 + p.q) / 1e3);
    }
    return 0;
}
