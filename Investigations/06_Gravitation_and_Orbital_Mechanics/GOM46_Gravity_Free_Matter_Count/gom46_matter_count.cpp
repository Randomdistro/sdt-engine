// GOM46 — matter in the Earth and Moon counted without gravity, against the registered gates (PROMPT.md).
// From the repository root:
// g++ -std=c++20 -O2 -IEngine/include Investigations/06_Gravitation_and_Orbital_Mechanics/GOM46_Gravity_Free_Matter_Count/gom46_matter_count.cpp -o gom46
// ./gom46 Datasets/geophysics/ak135_obspy.tvel
#include <sdt/laws.hpp>
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <fstream>
#include <numbers>
#include <random>
#include <sstream>
#include <string>
#include <vector>
namespace {
constexpr double pi = std::numbers::pi;
constexpr double R_E = sdt::laws::bridge::R_Earth, R_M = sdt::laws::bridge::R_Moon;
constexpr double orbital_ratio = 81.300568;   // DE440 (Park et al. 2021): comparison value only
constexpr double separation_km = 384400.0;    // mean Earth-Moon distance, as in paper 06 Table 3
double ball(double r) { return 4.0 / 3.0 * pi * r * r * r; }

struct Knot { double r, vp, vs, rho; };       // m, m/s, m/s, kg/m3
std::vector<Knot> read_model(const char* path) {
    std::ifstream f(path); std::string line; std::vector<Knot> k;
    std::getline(f, line); std::getline(f, line);
    while (std::getline(f, line)) {
        std::istringstream s(line); double d, p, q, g;
        if (s >> d >> p >> q >> g) k.push_back({(6371.0 - d) * 1e3, p * 1e3, q * 1e3, g * 1e3});
    }
    return k;
}
// Integral of fn(vp, vs, rho) over the shells lying between radii lo and hi.
template <class F> double integrate(const std::vector<Knot>& k, double lo, double hi, F fn) {
    double sum = 0;
    for (std::size_t i = 0; i + 1 < k.size(); ++i) {
        const Knot &a = k[i], &b = k[i + 1];
        if (a.r - b.r < 1.0 || a.r > hi + 1 || b.r < lo - 1) continue;
        constexpr int n = 8;
        for (int j = 0; j < n; ++j) {
            const double t0 = double(j) / n, t1 = double(j + 1) / n, t = 0.5 * (t0 + t1);
            const double r0 = a.r + (b.r - a.r) * t0, r1 = a.r + (b.r - a.r) * t1;
            sum += (ball(r0) - ball(r1)) * fn(a.vp + (b.vp - a.vp) * t, a.vs + (b.vs - a.vs) * t, a.rho + (b.rho - a.rho) * t);
        }
    }
    return sum;
}
// Laboratory compression curves: K(rho) in Pa.
struct Vinet { double rho0, K0, Kp;
    double K(double rho) const { const double x = std::cbrt(rho0 / rho), v = 1.5 * (Kp - 1);
        return K0 / (x * x) * (1 + (v * x + 1) * (1 - x)) * std::exp(v * (1 - x)); } };
struct BM4 { double rho0, K0, Kp, Kpp;
    double P(double rho) const { const double f = 0.5 * (std::pow(rho / rho0, 2.0 / 3) - 1), a1 = 1.5 * (Kp - 4),
        a2 = 1.5 * (K0 * Kpp + (Kp - 4) * (Kp - 3) + 35.0 / 9);
        return 3 * K0 * f * std::pow(1 + 2 * f, 2.5) * (1 + a1 * f + a2 * f * f); }
    double K(double rho) const { const double h = 1e-5; return (P(rho * (1 + h)) - P(rho * (1 - h))) / (2 * h); } };
template <class E> double density_from(const E& e, double phi) {   // solve K(rho)/rho = phi
    double lo = 0.9 * e.rho0, hi = 2.6 * e.rho0;
    for (int i = 0; i < 80; ++i) { const double m = 0.5 * (lo + hi); (e.K(m) / m < phi ? lo : hi) = m; }
    return 0.5 * (lo + hi);
}
Vinet bridgmanite(double iron) {   // iron = 0 (Fe-free) ... 1 (13% Fe); Wolf et al. 2015
    const double V0 = 162.12 + iron * (163.16 - 162.12), K0 = 262.3 + iron * (243.8 - 262.3), Kp = 4.044 + iron * (4.160 - 4.044);
    const double molar = 100.387 + 0.13 * iron * (55.845 - 24.305);                     // g/mol
    return {4 * molar * 1e-3 / (6.02214076e23 * V0 * 1e-30), K0 * 1e9, Kp};
}
struct Band { double lo95, lo68, mid, hi68, hi95; };
Band band(std::vector<double> v) { std::sort(v.begin(), v.end());
    auto q = [&](double p) { return v[std::size_t(p * (v.size() - 1))]; };
    return {q(0.025), q(0.16), q(0.5), q(0.84), q(0.975)}; }
void print(const char* name, const Band& b, double s) {
    std::printf("  %-34s %8.3f   68%% [%8.3f, %8.3f]   95%% [%8.3f, %8.3f]\n", name, b.mid * s, b.lo68 * s, b.hi68 * s, b.lo95 * s, b.hi95 * s); }
}
int main(int argc, char** argv) {
    const auto ak = read_model(argc > 1 ? argv[1] : "Datasets/geophysics/ak135_obspy.tvel");
    if (ak.size() < 100) { std::puts("model file not read"); return 1; }
    const double rCMB = 6371e3 - 2891.5e3, r660 = 6371e3 - 660e3;

    std::puts("VALIDATION");
    const double Mref = integrate(ak, 0, R_E, [](double, double, double g) { return g; });
    std::printf("  V1 ak135 density column: %.4e kg (%.2f%% from 5.97e24)  %s\n", Mref, 100 * (Mref / 5.97e24 - 1), std::abs(Mref / 5.97e24 - 1) < 0.01 ? "PASS" : "FAIL");
    const BM4 iron{7019, 109.7e9, 4.66, -0.043e-9}; double worst = 0;
    for (double x = 1.0; x < 1.9; x += 0.01) worst = std::max(worst, std::abs(density_from(iron, iron.K(x * 7019) / (x * 7019)) / (x * 7019) - 1));
    for (double fe : {0.0, 1.0}) { const Vinet b = bridgmanite(fe);
        for (double x = 1.0; x < 1.45; x += 0.01) worst = std::max(worst, std::abs(density_from(b, b.K(x * b.rho0) / (x * b.rho0)) / (x * b.rho0) - 1)); }
    std::printf("  V2 inversion round trip: worst %.1e  %s\n", worst, worst < 1e-9 ? "PASS" : "FAIL");
    const double U = integrate(ak, 0, R_E, [](double, double, double) { return 1.0; }) / ball(R_E) - 1;
    std::printf("  V3 uniform sphere: %.1e  %s\n\n", U, std::abs(U) < 1e-6 ? "PASS" : "FAIL");

    // Birch (1960), 10 kbar: density g/cm3, Vp km/s. Registered selection.
    constexpr std::array<std::array<double, 2>, 15> rocks{{{2.931, 7.21}, {2.976, 6.93}, {2.977, 6.63}, {2.978, 7.28}, {3.003, 6.91},
        {3.012, 6.92}, {3.054, 7.23}, {3.244, 7.78}, {3.247, 8.01}, {3.258, 8.00}, {3.267, 8.28}, {3.279, 7.83}, {3.304, 8.28}, {3.312, 8.42}, {3.369, 7.95}}};
    double sx = 0, sy = 0, sxx = 0, sxy = 0; const double n = rocks.size();
    for (auto [g, v] : rocks) { sx += v; sy += g; sxx += v * v; sxy += v * g; }
    const double b = (n * sxy - sx * sy) / (n * sxx - sx * sx), a = (sy - b * sx) / n; double ss = 0;
    for (auto [g, v] : rocks) ss += std::pow(g - a - b * v, 2);
    const double scat = std::sqrt(ss / (n - 2));
    std::printf("LABORATORY LINE  rho = %.3f + %.4f Vp  (g/cm3, km/s), scatter %.3f, %zu rocks  CALIBRATED(2) on rock samples\n\n", a, b, scat, rocks.size());

    // E3 pieces
    const double Vup = ball(R_E) - ball(r660);
    const double Mup = integrate(ak, r660, R_E, [&](double p, double, double) { return 1e3 * (a + b * p * 1e-3); });
    constexpr int G = 11; std::array<std::array<double, G>, G> grid{};      // iron fraction x K factor
    for (int i = 0; i < G; ++i) { const Vinet e = bridgmanite(double(i) / (G - 1));
        for (int j = 0; j < G; ++j) { const double kf = 1 + 0.05 * j / (G - 1);
            grid[i][j] = integrate(ak, rCMB, r660, [&](double p, double s, double) { return density_from(e, (p * p - 4.0 / 3 * s * s) / kf); }); } }
    auto lower = [&](double fe, double kf) { const double x = fe * (G - 1), y = (kf - 1) / 0.05 * (G - 1);
        const int i = std::min(int(x), G - 2), j = std::min(int(y), G - 2); const double u = x - i, w = y - j;
        return (1 - u) * ((1 - w) * grid[i][j] + w * grid[i][j + 1]) + u * ((1 - w) * grid[i + 1][j] + w * grid[i + 1][j + 1]); };
    const double Mcore = integrate(ak, 0, rCMB, [&](double p, double s, double) { return density_from(iron, p * p - 4.0 / 3 * s * s); });
    auto ref = [&](double lo, double hi) { return integrate(ak, lo, hi, [](double, double, double g) { return g; }); };
    std::puts("E3 EARTH FROM TRAVEL TIMES AND LABORATORY CURVES  COMPUTED   (last column: gravity-based density model, comparison only)");
    std::printf("  surface-660 km     %.4e kg   %.4e\n  660 km-core        %.4e kg   %.4e\n  core, pure iron    %.4e kg   %.4e\n",
        Mup, ref(r660, R_E), lower(1, 1.025), ref(rCMB, r660), Mcore, ref(0, rCMB));
    std::printf("  total, main value  %.4e kg   %.4e   difference %+.1f%%\n\n", Mup + lower(1, 1.025) + Mcore, Mref, 100 * ((Mup + lower(1, 1.025) + Mcore) / Mref - 1));

    std::mt19937_64 rng(46); std::uniform_real_distribution<double> uni(0, 1); std::normal_distribution<double> gauss(0, 1);
    auto U2 = [&](double lo, double hi) { return lo + (hi - lo) * uni(rng); };
    auto split = [&](double m, double lo, double hi) { double x; do { const double z = std::abs(gauss(rng));
        x = uni(rng) < lo / (lo + hi) ? m - lo * z : m + hi * z; } while (x <= 0); return x; };
    constexpr int N = 1'000'000; std::array<std::vector<double>, 3> E, Q; std::vector<double> M;
    for (int i = 0; i < N; ++i) {
        const double rc = R_M - U2(28e3, 60e3), rk = U2(310e3, 380e3);
        const double mantle = 1e3 * (a + b * U2(7.5, 8.2) + scat * U2(-1, 1));
        const double m = (ball(R_M) - ball(rc)) * U2(2200, 2910) + (ball(rc) - ball(rk)) * mantle + ball(rk) * U2(4000, 7000);
        const std::array<double, 3> e{split(7.25e24, 0.94e24, 1.06e24), split(6.0e24, 1.3e24, 1.6e24),
            Mup + 1e3 * scat * U2(-1, 1) * Vup + lower(uni(rng), U2(1, 1.05)) + Mcore * U2(0.90, 1.0)};
        M.push_back(m); for (int j = 0; j < 3; ++j) { E[j].push_back(e[j]); Q[j].push_back(e[j] / m); }
    }
    const char* name[3] = {"T1  E1 IceCube 10.7 yr", "T2  E2 Donini et al. 1 yr", "T3  E3 travel times + laboratory"};
    std::puts("MATTER COUNTED WITHOUT GRAVITY  COMPUTED");
    print("Moon (1e22 kg)", band(M), 1e-22);
    for (int j = 0; j < 3; ++j) print(name[j], band(E[j]), 1e-24);
    std::printf("\nRATIO N1/N2 against the orbital %.2f\n", orbital_ratio);
    for (int j = 0; j < 3; ++j) { const Band q = band(Q[j]); print(name[j], q, 1);
        std::printf("      %s within 95%%; %s 68%%\n", q.lo95 < orbital_ratio && orbital_ratio < q.hi95 ? "consistent" : "INCONSISTENT", q.lo68 < orbital_ratio && orbital_ratio < q.hi68 ? "inside" : "outside"); }
    std::puts("\nCROSSING POINTS, km from the Moon's centre (central, 68% range)");
    auto thick = [](double q) { return separation_km / (1 + std::sqrt(q)); }; auto depth = [](double q) { return separation_km / (1 + q); };
    std::printf("  %-34s equal thickness %6.0f                    equal depth %5.0f\n", "orbits", thick(orbital_ratio), depth(orbital_ratio));
    for (int j = 0; j < 3; ++j) { const Band q = band(Q[j]); std::printf("  %-34s equal thickness %6.0f (%6.0f to %6.0f)   equal depth %5.0f (%5.0f to %5.0f)\n",
        name[j], thick(q.mid), thick(q.hi68), thick(q.lo68), depth(q.mid), depth(q.hi68), depth(q.lo68)); }

    // T4: binding. Isotope masses AME2020, abundances IUPAC.
    const double BAl = 27 / 26.98153841, BFe = (54 * .05845 + 56 * .91754 + 57 * .02119 + 58 * .00282) / (53.9396083 * .05845 + 55.9349356 * .91754 + 56.9353923 * .02119 + 57.9332739 * .00282);
    const double dTiPt = 0.00079, sig = std::hypot(2.3e-15, 1.5e-15), lim = 1.5e-15 + 2 * sig, dAlFe = std::abs(BFe - BAl);
    std::puts("\nT4 BINDING: does the push count baryons (beta = 1) or inertial mass (beta = 0)?");
    std::printf("  received push, Ti-Pt: expected at beta=1 %.2e, limit %.1e  -> beta = (%.1f +- %.1f)e-12; %.1e times over the limit\n", dTiPt, lim, -1.5e-15 / dTiPt * 1e12, sig / dTiPt * 1e12, dTiPt / lim);
    std::printf("  exerted push, Al-Fe:  expected at beta=1 %.2e, limit 3.9e-14 -> |beta| < %.1e; %.1e times over the limit\n", dAlFe, 3.9e-14 / dAlFe, dAlFe / 3.9e-14);
    std::printf("  beta = 1 %s\n", dTiPt / lim > 5 && dAlFe / 3.9e-14 > 5 ? "EXCLUDED on both sides" : "not excluded");
}
