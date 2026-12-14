// Chapter 4 worked-example instruments: shell cancellation, finite-shell corrections, displaced
// observer, relay fidelity, the engine's Law-I / Law-IV closed forms, and (this edition) the exact displaced-observer content
// and the Madelung form of the lattice offsets.
//
// Tests V1-V2 and T3-T6 are the registered tests of the full textbook (kernels unchanged). V3 and E1-E5 verify the derivations
// added in this edition; criteria were registered before this file was written:
//   Textbook_Showcase_Record/preregistration/ch04_PRE_REGISTRATION.md
//
//   powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch04_shell_cancellation -Promote
//   g++ -std=c++20 -O2 -IEngine/include -ITextbook_Showcase/examples Textbook_Showcase/examples/ch04_shell_cancellation.cpp -o ch04
//
// Lattice units throughout the lattice sections: cell edge l = 1, content eps = 1, cross-section sigma = 1.
// Author: James Christopher Tyndall, Melbourne.

#include <sdt/laws.hpp>

#include "tb_common.hpp"

#include <cmath>
#include <cstdio>
#include <numbers>

namespace {

using ld = long double;
constexpr ld kPi = std::numbers::pi_v<ld>;
constexpr double kPiD = std::numbers::pi;

long count_ball(int R) {
    long n = 0;
    const long R2 = static_cast<long>(R) * R;
    for (int x = -R; x <= R; ++x)
        for (int y = -R; y <= R; ++y)
            for (int z = -R; z <= R; ++z)
                if (static_cast<long>(x) * x + static_cast<long>(y) * y + static_cast<long>(z) * z <= R2) ++n;
    return n;
}

// sum over 0 < |p| <= R of |p|^-power
ld power_sum(int R, int power) {
    ld s = 0;
    const long R2 = static_cast<long>(R) * R;
    for (int x = -R; x <= R; ++x)
        for (int y = -R; y <= R; ++y)
            for (int z = -R; z <= R; ++z) {
                const long r2 = static_cast<long>(x) * x + static_cast<long>(y) * y + static_cast<long>(z) * z;
                if (r2 == 0 || r2 > R2) continue;
                s += 1.0L / std::pow(static_cast<ld>(r2), static_cast<ld>(power) / 2);
            }
    return s;
}

// Point-kernel and exact-solid-angle sums, one pass.
struct KernelSums { ld point; ld sphere; };

KernelSums kernel_sums(int R) {
    ld sp = 0, ss = 0;
    const ld a2 = 1.0L / kPi;   // sphere target of cross-section sigma = 1
    const long R2 = static_cast<long>(R) * R;
    for (int x = -R; x <= R; ++x)
        for (int y = -R; y <= R; ++y)
            for (int z = -R; z <= R; ++z) {
                const long r2 = static_cast<long>(x) * x + static_cast<long>(y) * y + static_cast<long>(z) * z;
                if (r2 == 0 || r2 > R2) continue;
                const ld d2 = static_cast<ld>(r2);
                sp += 1.0L / (4.0L * kPi * d2);
                ss += 0.5L * (1.0L - std::sqrt(1.0L - a2 / d2));
            }
    return {sp, ss};
}

// Vector arrival imbalance at lattice target t = (s,0,0) from sources in the ball |p| <= R.
struct Vec3 { ld x, y, z; };

Vec3 displaced_vector(int R, int s) {
    Vec3 f{0, 0, 0};
    const long R2 = static_cast<long>(R) * R;
    for (int x = -R; x <= R; ++x)
        for (int y = -R; y <= R; ++y)
            for (int z = -R; z <= R; ++z) {
                if (static_cast<long>(x) * x + static_cast<long>(y) * y + static_cast<long>(z) * z > R2) continue;
                const ld dx = static_cast<ld>(x - s), dy = y, dz = z;
                const ld d2 = dx * dx + dy * dy + dz * dz;
                if (d2 == 0) continue;
                const ld w = 1.0L / (4.0L * kPi * d2 * std::sqrt(d2));
                f.x += dx * w; f.y += dy * w; f.z += dz * w;
            }
    return f;
}

ld rel(ld a, ld b) { return std::fabs(a - b) / std::fabs(b); }

// ---- Epstein sum over the cubic lattice by the theta-function representation (this edition) ----------------------
// theta(t) = (sum_n exp(-pi t n^2))^3 ; Z(s) = sum' |p|^(-2 s) over Z^3 minus the origin (continued analytically for s <= 3/2):
//   Z(s) = pi^s / Gamma(s) [ 1/(s - 3/2) - 1/s + int_1^inf ( t^(s-1) + t^(1/2-s) ) (theta(t) - 1) dt ].
// theta(t) - 1 without cancellation: with w = 2 sum_{n>=1} exp(-pi t n^2), theta = (1 + w)^3, so theta - 1 = 3 w + 3 w^2 + w^3.
double theta3_minus_one(double t) {
    double w = 0.0;
    for (int n = 1; n <= 12; ++n) w += 2.0 * std::exp(-kPiD * t * n * n);
    return w * (3.0 + w * (3.0 + w));
}

double epstein_Z(double s) {
    const double a = 1.0 / (s - 1.5) - 1.0 / s;
    const double J = tb::integrate(
        [&](double t) { return (std::pow(t, s - 1.0) + std::pow(t, 0.5 - s)) * theta3_minus_one(t); }, 1.0, 14.0, 48, 14);
    return std::pow(kPiD, s) / std::tgamma(s) * (a + J);
}

// D = sum over the lattice of [f_sphere - f_point] with f_sphere = (1/2)(1 - sqrt(1 - x)), x = a^2/d^2, a^2 = 1/pi, and
// f_sphere = (1/(4 pi d^2)) (1 + sum_k c_k x^k), c_k = 2 |binom(1/2, k+1)|.
double D_series(int K) {
    double a = 0.5;  // |binom(1/2, 1)|
    double sum = 0.0;
    for (int k = 1; k <= K; ++k) {
        a = a * (2.0 * k - 1.0) / (2.0 * k + 2.0);  // |binom(1/2, k+1)|
        const double ck = 2.0 * a;
        sum += ck * std::pow(kPiD, -(k + 1.0)) / 4.0 * epstein_Z(k + 1.0);
    }
    return sum;
}

}  // namespace

int main() {
    using namespace sdt::laws;

    std::printf("Chapter 4 instruments - shell cancellation\n\n");
    tb::validate_helpers();

    // ---- Instrument validation ------------------------------------------------------------------------------------
    std::printf("\nINSTRUMENT VALIDATION (known answers)\n");
    {
        const int Rs[6] = {1, 2, 3, 4, 5, 10};
        const long ref[6] = {7, 33, 123, 257, 515, 4169};
        bool ok = true;
        for (int i = 0; i < 6; ++i) {
            const long n = count_ball(Rs[i]);
            std::printf("    ball R=%2d  points = %ld  (known %ld)\n", Rs[i], n, ref[i]);
            ok = ok && (n == ref[i]);
        }
        tb::check_true("V1", "lattice-point counts in balls", ok);
    }
    {
        const ld s6 = power_sum(64, 6), s12 = power_sum(64, 12);
        std::printf("    sum |p|^-6  = %.6Lf  (known 8.40192)\n", s6);
        std::printf("    sum |p|^-12 = %.6Lf  (known 6.20215)\n", s12);
        tb::check_true("V2", "simple-cubic lattice sums", rel(s6, 8.40192L) < 1e-5L && rel(s12, 6.20215L) < 1e-5L);
        // V3: the theta-function representation, against the same direct sums
        const double z6 = epstein_Z(6.0), z3 = epstein_Z(3.0);
        std::printf("    theta route: Z(6) = %.12f  Z(3) = %.9f\n", z6, z3);
        tb::check("V3", "theta representation Z(6) vs direct sum |p|^-12 (ball R = 64)", z6, double(s12), 1e-12);
        tb::check("V3", "theta representation Z(3) vs direct sum |p|^-6 (ball R = 64; tail 1.9e-6)", z3, double(s6), 5e-6);
    }
    if (tb::failures != 0) {
        std::printf("\nInstrument validation not met; no T-result is quoted.\n");
        return 2;
    }

    // ---- T3: lattice shell identity -------------------------------------------------------------------------------
    std::printf("\nT3  LATTICE SHELL IDENTITY  (continuum value of each sum is R)\n");
    std::printf("    %5s  %14s  %14s  %12s  %12s\n", "R", "S_pt(R)", "S_sph(R)", "S_pt-R", "S_sph-R");
    const int Rlist[5] = {16, 32, 64, 128, 256};
    ld spt[5], ssph[5];
    {
        bool ok = true;
        for (int i = 0; i < 5; ++i) {
            const int R = Rlist[i];
            const KernelSums k = kernel_sums(R);
            spt[i] = k.point;
            ssph[i] = k.sphere;
            std::printf("    %5d  %14.6Lf  %14.6Lf  %12.6Lf  %12.6Lf\n", R, k.point, k.sphere, k.point - R, k.sphere - R);
            ok = ok && std::fabs(k.point - R) <= 1.0L && std::fabs(k.sphere - R) <= 1.0L;
        }
        tb::check_true("T3", "|S - R| <= 1 for all R", ok);
    }

    // Single-shell kernel corrections (feeds Section 4.5)
    std::printf("\n    single-source kernel: exact sphere-target fraction / point kernel - 1\n");
    for (int d : {1, 2, 3, 5, 10, 100}) {
        const ld a2 = 1.0L / kPi, d2 = static_cast<ld>(d) * d;
        const ld exact = 0.5L * (1.0L - std::sqrt(1.0L - a2 / d2));
        const ld point = 1.0L / (4.0L * kPi * d2);
        const ld pred = a2 / (4.0L * d2);   // leading correction +a^2/(4 d^2)
        std::printf("    d=%3d  exact/point - 1 = %+.6Lf   leading-order a^2/(4d^2) = %+.6Lf\n", d, exact / point - 1.0L, pred);
    }

    // ---- T4: displaced observer -----------------------------------------------------------------------------------
    std::printf("\nT4  DISPLACED OBSERVER  (continuum: |F| = s/3, toward ball centre => x-component negative)\n");
    {
        bool ok = true;
        const int cases[3][2] = {{64, 4}, {96, 8}, {96, 24}};
        for (const auto& c : cases) {
            const int R = c[0], s = c[1];
            const Vec3 f = displaced_vector(R, s);
            const ld mag = std::sqrt(f.x * f.x + f.y * f.y + f.z * f.z);
            const ld expect = static_cast<ld>(s) / 3.0L;
            std::printf("    R=%3d s=%2d  Fx=%+.5Lf Fy=%+.2Le Fz=%+.2Le  |F|=%.5Lf  s/3=%.5Lf  rel.diff=%.3Le\n",
                        R, s, f.x, f.y, f.z, mag, expect, rel(mag, expect));
            ok = ok && f.x < 0 && rel(mag, expect) <= 0.02L;
        }
        tb::check_true("T4", "|F| within 2% of s/3, directed toward centre", ok);
    }

    // ---- T5: relay fidelity ---------------------------------------------------------------------------------------
    std::printf("\nT5  RELAY FIDELITY  (per-hop loss delta; sum_{d=1}^{N} (1-delta)^d)\n");
    {
        bool ok = true;
        const struct { long N; ld delta; } cases[2] = {{1000, 1e-4L}, {100000, 1e-7L}};
        for (const auto& c : cases) {
            // Both routes use the one stored tau (long double is 64-bit under MSVC, so 1-delta is
            // rounded once and shared); the direct sum is compensated (Kahan) over independent powers.
            const ld tau = 1.0L - c.delta;
            ld direct = 0, comp = 0;
            for (long d = 1; d <= c.N; ++d) {
                const ld y = std::pow(tau, static_cast<ld>(d)) - comp;
                const ld s = direct + y;
                comp = (s - direct) - y;
                direct = s;
            }
            const ld closed = tau * (-std::expm1(static_cast<ld>(c.N) * std::log(tau))) / (1.0L - tau);
            const ld first_order = static_cast<ld>(c.N) * (1.0L - static_cast<ld>(c.N) * c.delta / 2.0L);
            std::printf("    N=%7ld delta=%.1Le  direct=%.9Lf  closed=%.9Lf  N(1-N*delta/2)=%.9Lf  rel(direct,closed)=%.2Le\n",
                        c.N, c.delta, direct, closed, first_order, rel(direct, closed));
            ok = ok && rel(direct, closed) <= 1e-12L;
        }
        tb::check_true("T5", "closed form equals direct summation", ok);
    }

    // ---- T6 and engine values -------------------------------------------------------------------------------------
    std::printf("\nT6  ENGINE IMPLEMENTATION (Engine/include/sdt/laws.hpp)\n");
    const double N     = law_I::N;
    const double eps   = law_I::epsilon;
    const double Phi   = law_I::Phi;
    const double Pconv = law_I::P_conv;
    const double u     = law_I::u_CMB;
    const double R     = law_I::R_CMB;
    const double grad  = law_IV::convergence_floor::pressure_gradient(R);

    std::printf("    l_P     = %.6e m     (measured::l_P, stored numeric)\n", measured::l_P);
    std::printf("    R_CMB   = %.6e m     (measured::R_CMB)\n", R);
    std::printf("    T_CMB   = %.4f K      a_rad = %.4e J m^-3 K^-4\n", measured::T_CMB, measured::a_rad);
    std::printf("    u_CMB   = %.6e J/m^3\n", u);
    std::printf("    N       = %.6e\n", N);
    std::printf("    eps     = %.6e J\n", eps);
    std::printf("    Phi     = %.6e J\n", Phi);
    std::printf("    P_conv  = %.6e Pa\n", Pconv);
    std::printf("    grad P  = %.6e Pa/m   (convergence_floor::pressure_gradient)\n", grad);
    std::printf("    N*eps = %.6e   N*u_CMB = %.6e   P_conv/(3R) = %.6e\n", N * eps, N * u, Pconv / (3.0 * R));
    tb::check_true("T6", "Phi = N eps ; P_conv = N u_CMB ; grad P = P_conv/(3R)",
                   rel(Phi, N * eps) <= 1e-12L && rel(Pconv, N * u) <= 1e-12L && rel(grad, Pconv / (3.0 * R)) <= 1e-12L);

    std::printf("\nDERIVED FIGURES FOR THE CHAPTER\n");
    std::printf("    relay fidelity: per-hop loss for a 1%% departure from N*eps: delta <= 0.02/N = %.3e\n", 0.02 / N);
    std::printf("    kernel exponent q (3-D): Phi ~ N^(3-q): q=1 -> N^2 = %.3e ; q=0 -> N^3 = %.3e (in units of N)\n",
                N * N, N * N * N);

    // ===========================================================================================================
    // Extension of this edition (criteria registered before this code was written)
    // ===========================================================================================================
    std::printf("\nE1  MADELUNG CONSTANT FROM THE THETA REPRESENTATION\n");
    const double Z1 = epstein_Z(1.0);
    const double M = Z1 / kPiD;
    std::printf("    Z(1) = sum' |p|^-2 (regularised) = %.9f ; M = Z(1)/pi = %.10f ; M/4 = %.9f\n", Z1, M, M / 4.0);
    tb::check("E1", "M = Z(1)/pi vs the simple-cubic Madelung sum -2.837297479", M, -2.837297479, 1e-9, false);

    std::printf("\nE2  OFFSET OF THE POINT-KERNEL SUM: S_pt(R) - R -> M/4\n");
    {
        double worst = 0.0;
        for (int i = 0; i < 5; ++i) {
            const double off = double(spt[i] - Rlist[i]);
            worst = std::fmax(worst, std::fabs(off - M / 4.0));
            std::printf("    R=%3d  S_pt - R = %+.6f   M/4 = %+.6f   difference %+.4f\n", Rlist[i], off, M / 4.0, off - M / 4.0);
        }
        tb::check("E2", "S_pt(R) - R within 0.03 of M/4 at every R (worst difference)", worst, 0.0, 0.03, false);
    }

    std::printf("\nE3  OFFSET OF THE SPHERE-TARGET SUM\n");
    {
        const double Dinf = D_series(12);
        const double D256 = double(ssph[4] - spt[4]);
        std::printf("    Z(2) = %.9f ; D(infinity) from the series (k <= 12) = %.7f ; D(256) = %.7f ; tail estimate 1/(4 pi R) = %.2e\n",
                    epstein_Z(2.0), Dinf, D256, 1.0 / (4.0 * kPiD * 256.0));
        std::printf("    S_pt - R -> %+.6f ; S_sph - R -> %+.6f (M/4 + D)\n", M / 4.0, M / 4.0 + Dinf);
        tb::check("E3", "D(256) = S_sph - S_pt vs the series for D (within 1e-3)", D256, Dinf, 1e-3, false);
    }

    std::printf("\nE4  DISPLACED OBSERVER, ALL ORDERS (R = 1, s = e)\n");
    {
        auto avgL = [](double e) {
            return 0.5 * tb::integrate([&](double mu) { return -e * mu + std::sqrt(1.0 - e * e * (1.0 - mu * mu)); }, -1.0, 1.0, 48, 4);
        };
        auto closed = [](double e) { return 0.5 + (1.0 - e * e) / (2.0 * e) * std::atanh(e); };
        for (double e : {0.1, 0.5, 0.9}) {
            const std::string what = "<L>/R closed form vs angular quadrature, s/R = " + std::to_string(e).substr(0, 3);
            tb::check("E4", what.c_str(), closed(e), avgL(e), 1e-12);
            std::printf("    s/R = %.1f : Phi(s)/Phi(0) = %.12f ; 1 - e^2/3 - e^4/15 = %.12f\n", e, closed(e),
                        1.0 - e * e / 3.0 - std::pow(e, 4) / 15.0);
        }
        double ser = 1.0;
        for (int j = 1; j <= 12; ++j) ser -= std::pow(0.5, 2 * j) / (4.0 * j * j - 1.0);
        tb::check("E4", "series 1 - sum_{j<=12} e^2j/(4 j^2 - 1) vs closed form at e = 0.5", ser, closed(0.5), 1e-9);
        const double first = 0.5 * tb::integrate([](double mu) { return mu * (-0.9 * mu + std::sqrt(1.0 - 0.81 * (1.0 - mu * mu))); },
                                                -1.0, 1.0, 48, 4);
        tb::check("E4", "<L cos(theta)>/R = -s/(3R) at e = 0.9", first, -0.9 / 3.0, 1e-12);
        std::printf("    s/R = 0.25 (the lattice case R = 96, s = 24): Phi(s)/Phi(0) = %.9f\n", closed(0.25));
    }

    std::printf("\nE5  EDGE VALUE\n");
    tb::check("E5", "Phi(s)/Phi(0) at s/R = 1 - 1e-12 equals 1/2", 0.5 + (1.0 - (1.0 - 1e-12) * (1.0 - 1e-12)) / (2.0 * (1.0 - 1e-12)) *
                                                                            std::atanh(1.0 - 1e-12),
              0.5, 1e-10, false);

    return tb::finish();
}
