// CH10 — electrons on closure orbits about the bond axis, Law III handed force. Gates in PROMPT.md.
// Units: a0 = hbar/(m_e c alpha), energy alpha^2 m_e c^2. g++ -std=c++20 -O2 -I../../../Engine/include ch10_closure_orbit_bond.cpp -o ch10
#include <sdt/laws.hpp>
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <random>
#include <vector>
namespace {
using Vec = std::vector<double>;
struct Mol { std::vector<double> Z, x; int ne; }; // nuclei on the axis
double energy(const Mol& m, const Vec& q) {
    double E = 0; const int n = m.ne;
    for (int i = 0; i < n; ++i) { const double x = q[3*i], y = q[3*i+1], z = q[3*i+2], r2 = y*y + z*z; E += 0.5 / r2;
        for (std::size_t a = 0; a < m.Z.size(); ++a) E -= m.Z[a] / std::sqrt((x-m.x[a])*(x-m.x[a]) + r2);
        for (int j = 0; j < i; ++j) E += 1 / std::sqrt(std::pow(x-q[3*j],2) + std::pow(y-q[3*j+1],2) + std::pow(z-q[3*j+2],2) + 1e-300); }
    for (std::size_t a = 0; a < m.Z.size(); ++a) for (std::size_t b = 0; b < a; ++b) E += m.Z[a]*m.Z[b] / std::fabs(m.x[a]-m.x[b]);
    return E;
}
// Lowest equilibrium by gradient descent with momentum from many starts.
double relax(const Mol& m, Vec* best_q = nullptr, int starts = 40) {
    static std::mt19937 g(5); std::uniform_real_distribution<double> U(-1, 1); double best = 1e9; const double span = m.x.back()/2 + 1;
    for (int s = 0; s < starts; ++s) { Vec q(3*m.ne); for (int i = 0; i < m.ne; ++i) { q[3*i] = m.x.back()/2 + span*U(g); q[3*i+1] = 1.5*U(g); q[3*i+2] = 1.5*U(g); }
        double E = energy(m, q), step = 0.05; Vec d(q.size());
        for (int it = 0; it < 6000 && step > 1e-11; ++it) { double n2 = 0; for (std::size_t k = 0; k < q.size(); ++k) { const double h = 1e-5, o = q[k]; q[k] = o+h; const double p = energy(m,q); q[k] = o-h; const double u = energy(m,q); q[k] = o; d[k] = (p-u)/(2*h); n2 += d[k]*d[k]; }
            if (n2 < 1e-16) break; const double c = std::min(1.0, 0.3/(step*std::sqrt(n2))); Vec t = q; for (std::size_t k = 0; k < q.size(); ++k) t[k] -= c*step*d[k];
            const double e = energy(m, t); if (e < E) { q = t; E = e; step *= 1.3; } else step *= 0.4; }
        if (E < best) { best = E; if (best_q) *best_q = q; } }
    return best;
}
struct Min { double R, E; };
Min scan(double za, double zb, int ne, int centres, double lo, double hi) { // equal spacings R
    auto f = [&](double R) { Mol m{{}, {}, ne}; for (int i = 0; i < centres; ++i) { m.Z.push_back(i == 1 ? zb : za); m.x.push_back(i*R); } return relax(m); };
    Min b{0, 1e9}; for (double R = lo; R <= hi; R += 0.1) { const double e = f(R); if (e < b.E) b = {R, e}; }
    for (double w : {0.02, 0.005}) { const Min c = b; for (int k = -5; k <= 5; ++k) { const double e = f(c.R + k*w); if (e < b.E) b = {c.R + k*w, e}; } }
    return b;
}
const char* gate(double err, double tight, double wide) { return std::fabs(err) <= tight ? "PASS" : std::fabs(err) <= wide ? "PARTIAL" : "FAIL"; }
}
int main() {
    namespace M = sdt::laws::measured; const double Eh = M::alpha*M::alpha*M::m_e*M::c*M::c, eV = Eh/M::eV_to_J, kJ = Eh*6.02214076e23/1000;
    Vec q; const double H = relax({{1}, {0}, 1}, &q), He = relax({{2}, {0}, 2});
    std::printf("V0  H: E = %.10f, rho = %.9f a0 (%s)   He: E = %.5f (measured -2.90339)\n", H, std::hypot(q[1], q[2]), std::fabs(H+0.5) < 1e-9 ? "PASS" : "FAIL", He);
    const Min h2 = scan(1, 1, 2, 2, 0.6, 2.4); const double D = 2*H - h2.E;
    std::printf("V0  H2: R = %.3f a0, D = %.4f (published for this model 1.10, 0.100)  %s\n", h2.R, D, std::fabs(h2.R-1.10) <= .011 && std::fabs(D-.1) <= .002 ? "PASS" : "FAIL");
    std::printf("P1  H2: R error %+.1f%% %s; D = %.3f eV, D0 gate 4.478 eV, error %+.1f%% %s\n", 100*(h2.R/1.401-1), gate(h2.R/1.401-1,.05,.20), D*eV, 100*(D*eV/4.478-1), gate(D*eV/4.478-1,.20,.20));
    const Min hp = scan(1, 1, 1, 2, 0.8, 3.2); const double Dp = H - hp.E;
    std::printf("P2  H2+: R = %.3f a0, error %+.1f%% %s; D = %.3f eV, error %+.1f%% %s\n", hp.R, 100*(hp.R/1.997-1), gate(hp.R/1.997-1,.05,.20), Dp*eV, 100*(Dp*eV/2.79-1), gate(Dp*eV/2.79-1,.20,.20));
    const Min h3 = scan(1, 1, 3, 3, 0.8, 2.6); const double B = (h3.E - h2.E - H)*kJ;
    std::printf("P3  H3 collinear: R = %.3f a0, energy above H + H2 = %+.1f kJ/mol (measured barrier about +40)  %s\n", h3.R, B, B >= 0 && B <= 100 ? "PASS" : "FAIL");
    // Post-registration check: is the symmetric point the top of the path? Lowest pass from (R1 short, R2 long) to its mirror.
    { const int n = 17; std::vector<Vec> e(n, Vec(n)), t(n, Vec(n, 1e9)); auto R = [](int i) { return 0.9 + 0.2*i; };
      for (int i = 0; i < n; ++i) for (int j = 0; j <= i; ++j) e[i][j] = e[j][i] = relax({{1,1,1}, {0, R(i), R(i)+R(j)}, 3}, nullptr, 60);
      t[1][n-1] = e[1][n-1]; for (int k = 0; k < 4*n; ++k) for (int i = 0; i < n; ++i) for (int j = 0; j < n; ++j) for (auto [a, b] : {std::pair{1,0},{-1,0},{0,1},{0,-1},{1,-1},{-1,1}}) {
          const int u = i+a, v = j+b; if (u >= 0 && v >= 0 && u < n && v < n) t[i][j] = std::min(t[i][j], std::max(e[i][j], t[u][v])); }
      std::printf("    path check, 0.2 a0 grid: start %+.1f, lowest pass %+.1f, best symmetric grid point %+.1f kJ/mol\n", (e[1][n-1]-h2.E-H)*kJ, (t[n-1][1]-h2.E-H)*kJ, (std::min(e[4][4], e[3][3])-h2.E-H)*kJ); }
    const Min e2 = scan(2, 2, 4, 2, 0.6, 5.0); const double B2 = (2*He - e2.E)*kJ;
    std::printf("P4  He2: R = %.3f a0, binding %+.1f kJ/mol  %s\n", e2.R, B2, B2 <= 1 ? "PASS" : "FAIL");
}
