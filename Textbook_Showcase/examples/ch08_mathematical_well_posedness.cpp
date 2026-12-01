// Chapter 8 — mathematical well-posedness: worked-example instrument (edition).
// Tests V1-V3 and T1-T3 are the registered tests of the full textbook. V4 and E1-E7 build the one-dimensional relay update into a
// reference model on contact graphs: the conservative update u' = P u, P = I - f L (L the graph Laplacian), on periodic chain,
// square, simple cubic, diamond (coordination 4), body-centred and face-centred contact graphs. The relay fraction f is a declared
// control parameter (printed with the SYNTHETIC tag); no measured input enters. Criteria were registered before this file was built:
//   Textbook_Showcase_Record/preregistration/ch08_PRE_REGISTRATION.md
// Build and run: powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch08_mathematical_well_posedness -Promote
#include <sdt/laws.hpp>
#include <sdt/sphere_frame.hpp>

#include "tb_common.hpp"

#include <algorithm>
#include <array>
#include <cmath>
#include <numeric>
#include <string>
#include <vector>

namespace {

namespace S = sdt::sphere;
constexpr double kPi = std::numbers::pi;
constexpr double kU = 1.11e-16;

// Relay update on a chain with absorbing ends: each cell passes the fraction f of its content to each neighbour.
std::vector<double> relay_steps(int n, int steps, double f) {
    std::vector<double> u(n, 0.0);
    u[n / 2] = 1.0;
    for (int s = 0; s < steps; ++s) {
        std::vector<double> v(n, 0.0);
        for (int i = 1; i + 1 < n; ++i) v[i] = (1.0 - 2.0 * f) * u[i] + f * (u[i - 1] + u[i + 1]);
        u = v;
    }
    return u;
}

// Accumulated displacement I(T) = int_1^T t^-s dt in the log variable t = e^x.
double accumulated(double s, double T) {
    return tb::integrate([&](double x) { return std::exp((1.0 - s) * x); }, 0.0, std::log(T), 48, 8);
}
double accumulated_exact(double s, double T) {
    return s == 1.0 ? std::log(T) : (std::pow(T, 1.0 - s) - 1.0) / (1.0 - s);
}

struct Rng {
    unsigned long long s;
    double next() {
        s = s * 6364136223846793005ULL + 1442695040888963407ULL;
        return double(s >> 11) * (1.0 / 9007199254740992.0);
    }
};

// ---- periodic contact graphs ---------------------------------------------------------------------------------------
struct Graph {
    std::string name;
    int n = 0;
    std::vector<std::vector<int>> nbr;
    [[nodiscard]] int degree() const { return static_cast<int>(nbr.front().size()); }
};
using Step = std::array<int, 3>;

// Vertices are the points of [0,bx) x [0,by) x [0,bz) accepted by `site`; neighbours are the absolute positions returned by `neigh`
// (wrapped periodically into the box).
template <class Site, class Neigh>
Graph make_graph(const std::string& name, int bx, int by, int bz, Site site, Neigh neigh) {
    Graph g;
    g.name = name;
    std::vector<int> index(static_cast<std::size_t>(bx) * by * bz, -1);
    auto at = [&](int x, int y, int z) { return static_cast<std::size_t>((x * by + y) * bz + z); };
    auto wrap = [](int v, int b) { return ((v % b) + b) % b; };
    for (int x = 0; x < bx; ++x)
        for (int y = 0; y < by; ++y)
            for (int z = 0; z < bz; ++z)
                if (site(x, y, z)) index[at(x, y, z)] = g.n++;
    g.nbr.assign(g.n, {});
    for (int x = 0; x < bx; ++x)
        for (int y = 0; y < by; ++y)
            for (int z = 0; z < bz; ++z)
                if (site(x, y, z)) {
                    const int i = index[at(x, y, z)];
                    for (const Step& p : neigh(x, y, z))
                        g.nbr[i].push_back(index[at(wrap(p[0], bx), wrap(p[1], by), wrap(p[2], bz))]);
                }
    return g;
}

Graph make_chain(int L) {
    return make_graph("chain", L, 1, 1, [](int, int, int) { return true; },
                      [](int x, int y, int z) { return std::vector<Step>{Step{x - 1, y, z}, Step{x + 1, y, z}}; });
}
Graph make_square(int L) {
    return make_graph("square", L, L, 1, [](int, int, int) { return true; }, [](int x, int y, int z) {
        return std::vector<Step>{Step{x - 1, y, z}, Step{x + 1, y, z}, Step{x, y - 1, z}, Step{x, y + 1, z}};
    });
}
Graph make_simple_cubic(int L) {
    return make_graph("simple cubic", L, L, L, [](int, int, int) { return true; }, [](int x, int y, int z) {
        return std::vector<Step>{Step{x - 1, y, z}, Step{x + 1, y, z}, Step{x, y - 1, z},
                                 Step{x, y + 1, z}, Step{x, y, z - 1}, Step{x, y, z + 1}};
    });
}
Graph make_bcc(int B) {
    return make_graph("body-centred", B, B, B, [](int x, int y, int z) { return (x % 2) == (y % 2) && (y % 2) == (z % 2); },
                      [](int x, int y, int z) {
                          std::vector<Step> s;
                          for (int a : {-1, 1})
                              for (int b : {-1, 1})
                                  for (int c : {-1, 1}) s.push_back(Step{x + a, y + b, z + c});
                          return s;
                      });
}
Graph make_fcc(int B) {
    return make_graph("face-centred", B, B, B, [](int x, int y, int z) { return (x + y + z) % 2 == 0; }, [](int x, int y, int z) {
        std::vector<Step> s;
        for (int a : {-1, 1})
            for (int b : {-1, 1}) {
                s.push_back(Step{x + a, y + b, z});
                s.push_back(Step{x + a, y, z + b});
                s.push_back(Step{x, y + a, z + b});
            }
        return s;
    });
}
// Diamond lattice (conventional cell of side 4 in these units): A sites at the face-centred translations, B sites shifted by (1,1,1).
bool diamond_A(int x, int y, int z) {
    auto m4 = [](int v) { return ((v % 4) + 4) % 4; };
    const int a = m4(x), b = m4(y), c = m4(z);
    return (a == 0 && b == 0 && c == 0) || (a == 0 && b == 2 && c == 2) || (a == 2 && b == 0 && c == 2) || (a == 2 && b == 2 && c == 0);
}
Graph make_diamond(int B) {
    return make_graph("diamond", B, B, B, [](int x, int y, int z) { return diamond_A(x, y, z) || diamond_A(x - 1, y - 1, z - 1); },
                      [](int x, int y, int z) {
                          const int d[4][3] = {{1, 1, 1}, {1, -1, -1}, {-1, 1, -1}, {-1, -1, 1}};
                          const int sgn = diamond_A(x, y, z) ? 1 : -1;
                          std::vector<Step> s;
                          for (const auto& v : d) s.push_back(Step{x + sgn * v[0], y + sgn * v[1], z + sgn * v[2]});
                          return s;
                      });
}

void relay_step(const Graph& g, double f, const std::vector<double>& u, std::vector<double>& v) {
    const double d = g.degree();
    for (int i = 0; i < g.n; ++i) {
        double s = 0.0;
        for (int j : g.nbr[i]) s += u[j];
        v[i] = (1.0 - f * d) * u[i] + f * s;
    }
}

double dot(const std::vector<double>& a, const std::vector<double>& b) {
    double s = 0.0;
    for (std::size_t i = 0; i < a.size(); ++i) s += a[i] * b[i];
    return s;
}
double norm2(const std::vector<double>& a) { return std::sqrt(dot(a, a)); }
double norm1(const std::vector<double>& a) {
    double s = 0.0;
    for (double x : a) s += std::fabs(x);
    return s;
}

// Largest eigenvalue of the Laplacian L = D - A by power iteration with the Rayleigh quotient.
double lambda_max(const Graph& g, int iters = 20000) {
    Rng r{12345};
    const double d = g.degree();
    std::vector<double> v(g.n), w(g.n);
    for (double& x : v) x = r.next() - 0.5;
    double lam = 0.0;
    for (int it = 0; it < iters; ++it) {
        for (int i = 0; i < g.n; ++i) {
            double s = 0.0;
            for (int j : g.nbr[i]) s += v[j];
            w[i] = d * v[i] - s;
        }
        lam = dot(v, w) / dot(v, v);
        const double nrm = norm2(w);
        for (int i = 0; i < g.n; ++i) v[i] = w[i] / nrm;
    }
    return lam;
}

}  // namespace

int main() {
    tb::validate_helpers();

    tb::heading("V1 relay update, f = 1/3, one step");
    {
        const auto u = relay_steps(9, 1, 1.0 / 3.0);
        tb::check("V1", "central three cells each hold 1/3 (cell 3)", u[3], 1.0 / 3.0, 1e-15);
        tb::check("V1", "central three cells each hold 1/3 (cell 4)", u[4], 1.0 / 3.0, 1e-15);
        tb::check("V1", "central three cells each hold 1/3 (cell 5)", u[5], 1.0 / 3.0, 1e-15);
        tb::check("V1", "total content is 1", std::accumulate(u.begin(), u.end(), 0.0), 1.0, 1e-15);
    }
    tb::heading("V2 log-variable quadrature of the accumulated displacement");
    tb::check("V2", "s = 2, T = 1e4 vs (T^(1-s) - 1)/(1-s)", accumulated(2.0, 1e4), accumulated_exact(2.0, 1e4), 1e-12);
    tb::check("V2", "s = 1, T = 1e4 vs ln T", accumulated(1.0, 1e4), std::log(1e4), 1e-12);
    tb::heading("V3 step_locus on a known path");
    {
        const S::Locus from(1.0, kPi / 2, kPi), along(1.0, kPi / 2, 2.0 * kPi);
        const S::Locus got = S::step_locus(from, along, 0.5);
        const S::Locus want(0.5, kPi / 2, kPi);
        tb::check("V3", "(-1,0,0) advanced +x by 0.5 is (-0.5,0,0): distance to the reference", got.distance_to(want), 0.0, 1e-12, false);
        tb::check("V3", "radius 0.5", got.radius(), 0.5, 1e-12);
    }
    tb::heading("V4 graph builder and power iteration on known spectra");
    const Graph chain64 = make_chain(64), square16 = make_square(16), cubic8 = make_simple_cubic(8);
    {
        tb::check_true("V4", "degrees of the chain, square and simple cubic graphs are 2, 4, 6",
                       chain64.degree() == 2 && square16.degree() == 4 && cubic8.degree() == 6);
        tb::check("V4", "chain (64 cells): lambda_max = 4", lambda_max(chain64), 4.0, 1e-8);
        tb::check("V4", "square (16 x 16): lambda_max = 8", lambda_max(square16), 8.0, 1e-8);
        tb::check("V4", "simple cubic (8^3): lambda_max = 12", lambda_max(cubic8), 12.0, 1e-8);
    }

    tb::heading("T1 positivity and conservation of the relay update (one-dimensional case of the reference model)");
    tb::synthetic("relay fraction f declared per run; 201 cells, 50 steps (double precision); 25 cells, 8 steps (exact rational)");
    {
        // (a) double precision, 201 cells, 50 steps
        for (double f : {0.25, 0.5, 0.55, 0.75, 1.0}) {
            const auto u = relay_steps(201, 50, f);
            const double total = std::accumulate(u.begin(), u.end(), 0.0);
            const double mn = *std::min_element(u.begin(), u.end());
            if (f <= 0.5) {
                tb::check("T1", ("double precision, total content, f = " + std::to_string(f)).c_str(), total, 1.0, 1e-12);
                tb::check_true("T1", ("double precision, minimum content >= 0 for f = " + std::to_string(f)).c_str(), mn >= 0.0);
            } else {
                tb::check_true("T1", ("double precision, minimum content < 0 for f = " + std::to_string(f)).c_str(), mn < 0.0);
            }
            tb::note("f = %.2f: total %.12e, minimum cell content %.6e, maximum %.6e", f, total, mn, *std::max_element(u.begin(), u.end()));
        }
        // (b) exact rational arithmetic, 25 cells, 8 steps
        using tb::rat::Fr;
        const Fr fs[] = {tb::rat::make(1, 4), tb::rat::make(1, 2), tb::rat::make(3, 5), tb::rat::make(3, 4), tb::rat::make(1, 1)};
        for (const Fr& f : fs) {
            tb::rat::overflow = false;
            std::vector<Fr> u(25, tb::rat::make(0));
            u[12] = tb::rat::make(1);
            const Fr c0 = tb::rat::sub(tb::rat::make(1), tb::rat::mul(tb::rat::make(2), f));
            for (int s = 0; s < 8; ++s) {
                std::vector<Fr> v(25, tb::rat::make(0));
                for (int i = 1; i + 1 < 25; ++i)
                    v[i] = tb::rat::add(tb::rat::mul(c0, u[i]), tb::rat::mul(f, tb::rat::add(u[i - 1], u[i + 1])));
                u = v;
            }
            Fr total = tb::rat::make(0);
            bool any_negative = false;
            for (const Fr& x : u) {
                total = tb::rat::add(total, x);
                if (x.n < 0) any_negative = true;
            }
            const bool half_or_less = tb::rat::to_double(f) <= 0.5;
            tb::check_true("T1", ("exact: total content = 1 and sign of the minimum correct, f = " + std::to_string(f.n) + "/" + std::to_string(f.d)).c_str(),
                           !tb::rat::overflow && tb::rat::eq(total, tb::rat::make(1)) && (half_or_less ? !any_negative : any_negative));
        }
    }

    tb::heading("T2 arrest and accumulated displacement, I(T) = int_1^T t^(-ab) dt");
    {
        double worst = 0.0;
        for (double ab : {0.5, 1.0, 2.0})
            for (double T : {1e2, 1e4, 1e6, 1e8}) {
                const double q = accumulated(ab, T), e = accumulated_exact(ab, T);
                worst = std::fmax(worst, std::fabs(q / e - 1.0));
                tb::note("ab = %.1f, T = %.0e: I = %.9e", ab, T, q);
            }
        tb::check("T2", "quadrature vs closed form, worst relative over 12 cases", worst, 0.0, 1e-10, false);
        tb::check_true("T2", "ab = 0.5: I(1e8) > 1e4 (diverging accumulated displacement)", accumulated(0.5, 1e8) > 1e4);
        tb::check("T2", "ab = 1: I(1e8)/I(1e6) = 4/3 (logarithmic growth)", accumulated(1.0, 1e8) / accumulated(1.0, 1e6), 4.0 / 3.0, 1e-10);
        tb::check("T2", "ab = 2: |I(1e8) - 1| (finite remaining displacement)", std::fabs(accumulated(2.0, 1e8) - 1.0), 0.0, 1e-7, false);
    }

    tb::heading("T3 a straight path across the polar axis of the chart");
    {
        const double z0 = 0.5, h = 0.1;
        const S::Locus start(std::sqrt(1.0 + z0 * z0), std::acos(z0 / std::sqrt(1.0 + z0 * z0)), kPi);
        const S::Locus plus_x(1.0, kPi / 2, 2.0 * kPi);
        std::vector<S::Locus> path{start};
        S::Locus cur = start;
        for (int k = 1; k <= 20; ++k) {
            cur = S::step_locus(cur, plus_x, h);
            path.push_back(cur);
        }
        double worst_step = 0.0, worst_ref = 0.0;
        for (int k = 1; k <= 20; ++k) worst_step = std::fmax(worst_step, std::fabs(path[k].distance_to(path[k - 1]) - h));
        for (int k = 0; k <= 20; ++k) {
            const double x = -1.0 + h * k;
            const double r = std::sqrt(x * x + z0 * z0);
            const S::Locus ref(r, std::acos(z0 / r), x < 0 ? kPi : 2.0 * kPi);
            worst_ref = std::fmax(worst_ref, path[k].distance_to(ref));
        }
        const double jump = std::fabs(path[11].phi() - path[9].phi());
        const double jump_wrapped = std::fmin(jump, 2.0 * kPi - jump);
        tb::check("T3", "chord between consecutive loci minus 0.1 (worst of 20)", worst_step, 0.0, 1e-12, false);
        tb::check("T3", "distance from each locus to the Cartesian reference (worst of 21)", worst_ref, 0.0, 1e-12, false);
        tb::check("T3", "azimuth change between k = 9 and k = 11 is pi", jump_wrapped, kPi, 1e-9);
        tb::check("T3", "polar angle at the crossing (k = 10)", path[10].theta(), 0.0, 1e-9, false);
        tb::note("polar angle at k = 9, 10, 11: %.6f, %.3e, %.6f ; azimuth at k = 9, 11: %.6f, %.6f", path[9].theta(), path[10].theta(),
                 path[11].theta(), path[9].phi(), path[11].phi());
    }

    tb::heading("T4 the engine's floor at the centre");
    {
        const S::Locus from(1.0, 1.0, 1.0);
        const S::Locus anti = S::antipode(S::unit(from));
        const S::Locus at_centre = S::step_locus(from, anti, 1.0);
        tb::check("T4", "at d = 1 exactly the engine returns its floor radius 0.5e-12 (the exact radius is 0)", at_centre.radius(), 0.5e-12, 1e-15);
    }

    // ---------------------------------------------------------------------------------------------------------
    // Extension of this edition: the reference model (criteria registered before this code was written)
    // ---------------------------------------------------------------------------------------------------------
    tb::heading("E1 thresholds of the reference model on six contact graphs");
    tb::synthetic("graphs: chain 64, square 16x16, simple cubic 8^3, diamond 8^3 box, body-centred 8^3 box, face-centred 8^3 box (periodic)");
    const Graph gdiamond = make_diamond(8), gbcc = make_bcc(8), gfcc = make_fcc(8);
    const Graph* graphs[6] = {&chain64, &square16, &cubic8, &gdiamond, &gbcc, &gfcc};
    const int want_degree[6] = {2, 4, 6, 4, 8, 12};
    const double want_lmax[6] = {4.0, 8.0, 12.0, 8.0, 16.0, 16.0};
    double lmax[6];
    for (int k = 0; k < 6; ++k) {
        const Graph& g = *graphs[k];
        lmax[k] = lambda_max(g);
        const bool regular = [&] {
            for (const auto& a : g.nbr)
                if (static_cast<int>(a.size()) != g.degree()) return false;
            return true;
        }();
        tb::check_true("E1", (g.name + ": " + std::to_string(g.n) + " vertices, regular of degree " + std::to_string(want_degree[k])).c_str(),
                       regular && g.degree() == want_degree[k]);
        tb::check("E1", (g.name + ": lambda_max of the Laplacian").c_str(), lmax[k], want_lmax[k], 1e-8);
        const double pos = 1.0 / g.degree(), stab = 2.0 / lmax[k];
        tb::note("%-13s d = %2d  lambda_max = %.9f  positivity f <= 1/d = %.6f  l2 stability f <= 2/lambda_max = %.6f", g.name.c_str(),
                 g.degree(), lmax[k], pos, stab);
        if (k == 5)
            tb::check("E1", "face-centred: stability threshold 1/8 exceeds the positivity threshold 1/12", stab, 0.125, 1e-8);
        else
            tb::check("E1", (g.name + ": stability threshold equals the positivity threshold 1/d (bipartite)").c_str(), stab, pos, 1e-8);
    }

    tb::heading("E2 positivity and conservation on each graph");
    for (int k = 0; k < 6; ++k) {
        const Graph& g = *graphs[k];
        const double d = g.degree();
        std::vector<double> u(g.n, 0.0), v(g.n);
        u[0] = 1.0;
        double mn = 1.0;
        const double f = 0.999 / d;
        for (int s = 0; s < 200; ++s) {
            relay_step(g, f, u, v);
            u.swap(v);
            mn = std::fmin(mn, *std::min_element(u.begin(), u.end()));
        }
        tb::Sum tot;
        for (double x : u) tot.add(x);
        tb::check("E2", (g.name + ": total content after 200 steps at f = 0.999/d").c_str(), tot.value(), 1.0, 1e-12);
        tb::check_true("E2", (g.name + ": minimum content >= 0 at every step at f = 0.999/d").c_str(), mn >= 0.0);
        std::vector<double> w(g.n, 0.0), w2(g.n);
        w[0] = 1.0;
        relay_step(g, 1.2 / d, w, w2);
        tb::check("E2", (g.name + ": minimum after one step at f = 1.2/d equals 1 - 1.2").c_str(), *std::min_element(w2.begin(), w2.end()),
                  1.0 - 1.2, 1e-15, false);
    }

    tb::heading("E3 the l1 operator norm and non-expansion");
    {
        const double d = cubic8.degree();
        for (double fd : {0.5, 1.0, 1.5, 2.0, 3.0}) {
            std::vector<double> w(cubic8.n, 0.0), w2(cubic8.n);
            w[0] = 1.0;
            relay_step(cubic8, fd / d, w, w2);
            tb::check("E3", ("||P delta||_1 = max(1, 2fd - 1), simple cubic, fd = " + std::to_string(fd).substr(0, 3)).c_str(), norm1(w2),
                      std::fmax(1.0, 2.0 * fd - 1.0), 1e-14);
        }
        Rng r{4242};
        double worst = 0.0;
        for (int trial = 0; trial < 1000; ++trial) {
            std::vector<double> w(cubic8.n), w2(cubic8.n);
            for (double& x : w) x = 2.0 * r.next() - 1.0;
            const double n0 = norm1(w);
            for (double f : {1.0 / d, 0.5 / d}) {
                std::vector<double> a = w;
                for (int m = 1; m <= 20; ++m) {
                    relay_step(cubic8, f, a, w2);
                    a.swap(w2);
                    worst = std::fmax(worst, norm1(a) / n0);
                }
            }
        }
        tb::note("worst ||P^m w||_1 / ||w||_1 over 1000 random signed vectors, m <= 20, f = 1/d and 0.5/d: %.12f", worst);
        tb::check_true("E3", "l1 non-expansion for f <= 1/d (worst ratio <= 1 + 1e-14)", worst <= 1.0 + 1e-14);
    }

    tb::heading("E4 l2 stability against the spectral threshold");
    for (int k = 0; k < 6; ++k) {
        const Graph& g = *graphs[k];
        Rng r{777 + static_cast<unsigned long long>(k)};
        std::vector<double> u0(g.n);
        for (double& x : u0) x = 2.0 * r.next() - 1.0;
        auto growth = [&](double f) {
            std::vector<double> a = u0, b(g.n);
            for (int s = 0; s < 400; ++s) {
                relay_step(g, f, a, b);
                a.swap(b);
            }
            return norm2(a) / norm2(u0);
        };
        const double lo = growth(0.95 * 2.0 / lmax[k]), hi = growth(1.05 * 2.0 / lmax[k]);
        tb::note("%-13s norm ratio after 400 steps: f = 0.95 (2/lambda_max): %.6e ; f = 1.05 (2/lambda_max): %.6e", g.name.c_str(), lo, hi);
        tb::check_true("E4", (g.name + ": norm does not grow at f = 0.95 (2/lambda_max)").c_str(), lo <= 1.0 + 1e-9);
        tb::check_true("E4", (g.name + ": norm grows by at least 1e6 at f = 1.05 (2/lambda_max)").c_str(), hi >= 1e6);
        if (k == 5) {
            const double f = 1.25 / g.degree();
            std::vector<double> w(g.n, 0.0), w2(g.n);
            w[0] = 1.0;
            relay_step(g, f, w, w2);
            const double mn = *std::min_element(w2.begin(), w2.end());
            tb::note("face-centred at f = 1.25/12 = %.6f: minimum after one step %.6f; norm ratio after 400 steps %.6e", f, mn, growth(f));
            tb::check_true("E4", "face-centred at f = 1.25/12: positivity lost (minimum 1 - 12 f < 0) while the norm does not grow",
                           mn < 0.0 && std::fabs(mn - (1.0 - 12.0 * f)) < 1e-15 && growth(f) <= 1.0 + 1e-9);
        }
    }

    tb::heading("E5 relaxation of the slowest mode of a periodic chain");
    {
        const int L = 32;
        const Graph g = make_chain(L);
        const double f = 0.25;
        std::vector<double> u(L), v(L);
        for (int i = 0; i < L; ++i) u[i] = std::cos(2.0 * kPi * i / L);
        for (int s = 0; s < 200; ++s) {
            relay_step(g, f, u, v);
            u.swap(v);
        }
        const double mu2 = 1.0 - 2.0 * f * (1.0 - std::cos(2.0 * kPi / L));
        double worst = 0.0;
        for (int i = 0; i < L; ++i) worst = std::fmax(worst, std::fabs(u[i] - std::pow(mu2, 200) * std::cos(2.0 * kPi * i / L)));
        tb::note("mu_2 = %.12f ; mu_2^200 = %.9f", mu2, std::pow(mu2, 200));
        tb::check("E5", "slowest mode after 200 steps equals mu_2^200 cos(2 pi i/L) (worst absolute difference)", worst, 0.0, 1e-13, false);
    }

    tb::heading("E6 convergence of the relay update to u_t = D u_xx");
    tb::synthetic("D = 1, T = 0.25, initial Gaussian standard deviation 0.25, periodic domain [-6, 6), f = 1/4 and f = 1/6");
    {
        auto run = [&](int n, double f, double& mass) {
            const double ell = 1.0 / n, D = 1.0, T = 0.25;
            const int N = 12 * n;
            const long long steps = static_cast<long long>(std::llround(T * D / (f * ell * ell)));
            const double s0 = 0.25, sT2 = s0 * s0 + 2.0 * D * T;
            auto g = [](double x, double s2) { return std::exp(-x * x / (2.0 * s2)) / std::sqrt(2.0 * kPi * s2); };
            std::vector<double> u(N), v(N);
            for (int i = 0; i < N; ++i) u[i] = g(-6.0 + (i + 0.5) * ell, s0 * s0);
            for (long long m = 0; m < steps; ++m) {
                for (int i = 0; i < N; ++i) {
                    const int a = i == 0 ? N - 1 : i - 1, b = i == N - 1 ? 0 : i + 1;
                    v[i] = u[i] + f * (u[a] - 2.0 * u[i] + u[b]);  // flux form: conserves independent of the rounding of f
                }
                u.swap(v);
            }
            double e = 0.0;
            mass = 0.0;
            for (int i = 0; i < N; ++i) {
                e = std::fmax(e, std::fabs(u[i] - g(-6.0 + (i + 0.5) * ell, sT2)));
                mass += u[i] * ell;
            }
            return e;
        };
        for (double f : {0.25, 1.0 / 6.0}) {
            double err[5], mass[5];
            const int ns[5] = {8, 16, 32, 64, 128};
            for (int k = 0; k < 5; ++k) err[k] = run(ns[k], f, mass[k]);
            double order[4];
            for (int k = 0; k < 4; ++k) order[k] = std::log2(err[k] / err[k + 1]);
            tb::note("f = %.6f: max-norm errors n = 8..128: %.3e %.3e %.3e %.3e %.3e", f, err[0], err[1], err[2], err[3], err[4]);
            tb::note("f = %.6f: observed orders 8->16, 16->32, 32->64, 64->128: %.3f %.3f %.3f %.3f", f, order[0], order[1], order[2], order[3]);
            double mworst = 0.0;
            for (double m : mass) mworst = std::fmax(mworst, std::fabs(m - 1.0));
            tb::check("E6", ("mass conserved at all resolutions, f = " + std::to_string(f).substr(0, 5)).c_str(), mworst, 0.0, 1e-12, false);
            if (f == 0.25) {
                tb::check_true("E6", "f = 1/4: observed order within [1.9, 2.1] for 32->64 and 64->128",
                               order[2] >= 1.9 && order[2] <= 2.1 && order[3] >= 1.9 && order[3] <= 2.1);
            } else {
                tb::check_true("E6", "f = 1/6: observed order at least 3.5 for 16->32 and 32->64", order[1] >= 3.5 && order[2] >= 3.5);
            }
        }
    }

    tb::heading("E7 the step across the centre: half-angle form against the law-of-cosines form");
    {
        const double th = 1.0, ph = 1.0;
        const double n0[3] = {std::sin(th) * std::cos(ph), std::sin(th) * std::sin(ph), std::cos(th)};
        const double un[3] = {-n0[0], -n0[1], -n0[2]};  // exactly antipodal direction
        const double cospsi = n0[0] * un[0] + n0[1] * un[1] + n0[2] * un[2];
        const double sum2 = (n0[0] + un[0]) * (n0[0] + un[0]) + (n0[1] + un[1]) * (n0[1] + un[1]) + (n0[2] + un[2]) * (n0[2] + un[2]);
        bool half_ok = true, cos_ok = true;
        for (double rho : {1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12})
            for (int side : {-1, 1}) {
                const double d = 1.0 + side * rho;
                const double exact = std::fabs(1.0 - d);  // exact (Sterbenz) from the stored d
                const double r_half = std::sqrt((1.0 - d) * (1.0 - d) + 4.0 * 1.0 * d * (sum2 / 4.0));
                const double r_cos = std::sqrt(std::fmax(0.0, 1.0 + d * d + 2.0 * d * cospsi));
                const double e_half = std::fabs(r_half / exact - 1.0), e_cos = std::fabs(r_cos / exact - 1.0);
                half_ok = half_ok && e_half <= 4e-16;
                cos_ok = cos_ok && e_cos <= 8.0 * kU / (rho * rho) + 1e-15;
                tb::note("rho = %.0e, %s the centre: half-angle form relative error %.2e ; law-of-cosines form %.2e (budget 8u/rho^2 = %.2e)", rho,
                         side < 0 ? "short of" : "past", e_half, e_cos, 8.0 * kU / (rho * rho));
            }
        tb::check_true("E7", "half-angle form returns |1 - d| to 4e-16 relative in all 12 cases", half_ok);
        tb::check_true("E7", "law-of-cosines form error within the budget 8u/rho^2 in all 12 cases", cos_ok);
    }

    return tb::finish();
}
