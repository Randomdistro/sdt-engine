// GOM45 — four transport rules for the convergence, against the registered gates (PROMPT.md).
// g++ -std=c++20 -O3 -march=native -fopenmp -I../../../Engine/include gom45_relay_transparency.cpp -o gom45
#include <sdt/laws.hpp>
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <numbers>
#include <random>
#include <vector>
namespace {
constexpr double pi = std::numbers::pi;
struct V3 { double x{}, y{}, z{}; };
V3 operator+(V3 a, V3 b) { return {a.x + b.x, a.y + b.y, a.z + b.z}; }
V3 operator-(V3 a, V3 b) { return {a.x - b.x, a.y - b.y, a.z - b.z}; }
V3 operator*(V3 a, double s) { return {a.x * s, a.y * s, a.z * s}; }
double dot(V3 a, V3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
double norm(V3 a) { return std::sqrt(dot(a, a)); }

enum class Rule { faithful, scrambling };
// Six-neighbour lattice. a[d] arrives from side d, b[d] leaves towards side d. d: 0 +x, 1 -x, 2 +y, 3 -y, 4 +z, 5 -z.
struct Lattice {
    int L; Rule rule; double a0; bool closed;
    std::array<std::vector<double>, 6> a, b;
    std::vector<double> G, inject;
    Lattice(int l, Rule r, double level, bool cl = false) : L(l), rule(r), a0(level), closed(cl) {
        const std::size_t n = std::size_t(L) * L * L;
        for (auto& v : a) v.assign(n, level);
        for (auto& v : b) v.assign(n, level);
        G.assign(n, 0.0); inject.assign(n, 0.0);
    }
    std::size_t id(int x, int y, int z) const { return (std::size_t(z) * L + y) * L + x; }
    double sum(std::size_t i) const { double s = 0; for (int d = 0; d < 6; ++d) s += a[d][i]; return s; }
    double level(std::size_t i) const { return (2.0 * sum(i) - inject[i]) / (6.0 + G[i]); }
    // Draw of a site: the same share of the undisturbed level under both rules.
    double draw(std::size_t i) const {
        return rule == Rule::faithful ? G[i] * level(i) : 2.0 * G[i] / (6.0 + G[i]) * sum(i);
    }
    void step() {
        #pragma omp parallel for
        for (int z = 0; z < L; ++z) for (std::size_t i = id(0, 0, z), e = i + std::size_t(L) * L; i < e; ++i) {
            if (rule == Rule::faithful) { const double v = level(i); for (int d = 0; d < 6; ++d) b[d][i] = v - a[d][i]; }
            else { const double s = sum(i), o = (s - draw(i)) / 6.0; for (int d = 0; d < 6; ++d) b[d][i] = o; }
        }
        const int o[6][3] = {{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1}};
        #pragma omp parallel for
        for (int z = 0; z < L; ++z) for (int y = 0; y < L; ++y) for (int x = 0; x < L; ++x) {
            const std::size_t i = id(x, y, z);
            for (int d = 0; d < 6; ++d) {
                int X = x + o[d][0], Y = y + o[d][1], Z = z + o[d][2];
                if (closed) { X = (X + L) % L; Y = (Y + L) % L; Z = (Z + L) % L; }
                a[d][i] = (X < 0 || Y < 0 || Z < 0 || X >= L || Y >= L || Z >= L) ? a0 : b[d ^ 1][id(X, Y, Z)];
            }
        }
    }
    // Net flow through a site (half the difference of the two faces), using the outgoing rule on current arrivals.
    V3 flow(int x, int y, int z) const {
        const std::size_t i = id(x, y, z); double n[6];
        for (int d = 0; d < 6; ++d) n[d] = (rule == Rule::faithful ? level(i) - a[d][i] : (sum(i) - draw(i)) / 6.0) - a[d][i];
        return {0.5 * (n[0] - n[1]), 0.5 * (n[2] - n[3]), 0.5 * (n[4] - n[5])};
    }
    double total_draw() const { double t = 0; for (std::size_t i = 0; i < G.size(); ++i) if (G[i] > 0) t += draw(i); return t; }
    void settle() { // to a steady total draw
        double last = -1; const int block = 2 * L; // two box crossings per check
        for (int k = 0; k < 200; ++k) { for (int s = 0; s < block; ++s) step(); const double t = total_draw();
            if (std::fabs(t - last) < 1e-7 * std::fabs(t)) return; last = t; }
        std::puts("  WARNING: not settled");
    }
    // Replace the arrivals by their mean over some ticks (the rule is linear): removes residual ringing from the reading.
    void average(int ticks) { auto m = a; for (int s = 1; s < ticks; ++s) { step(); for (int d = 0; d < 6; ++d) for (std::size_t i = 0; i < G.size(); ++i) m[d][i] += a[d][i]; }
        for (int d = 0; d < 6; ++d) for (std::size_t i = 0; i < G.size(); ++i) a[d][i] = m[d][i] / ticks; }
    void blob(int cx, int cy, int cz, int h, double g) {
        for (int z = -h; z <= h; ++z) for (int y = -h; y <= h; ++y) for (int x = -h; x <= h; ++x) G[id(cx + x, cy + y, cz + z)] = g;
    }
};
const char* pass(bool ok) { return ok ? "PASS" : "FAIL"; }

void V0() {
    std::puts("\nV0  instrument validation (rule D)");
    Lattice u(21, Rule::faithful, 1.0); for (int s = 0; s < 500; ++s) u.step();
    double dev = 0; for (auto& v : u.a) for (double q : v) dev = std::max(dev, std::fabs(q - 1));
    std::mt19937 g(1); std::normal_distribution<double> n;
    Lattice c(15, Rule::faithful, 0.0, true); double e0 = 0, e1 = 0;
    for (auto& v : c.a) for (double& q : v) { q = n(g); e0 += q * q; }
    for (int s = 0; s < 500; ++s) c.step();
    for (auto& v : c.a) for (double q : v) e1 += q * q;
    std::printf("  loaded lattice drift %.1e   lossless box |dE/E| %.1e   %s\n", dev, std::fabs(e1 / e0 - 1), pass(dev < 1e-12 && std::fabs(e1 / e0 - 1) < 1e-12));
    // Speed: smooth ball released; radius of its front maximum along axis and body diagonal at two times.
    Lattice p(121, Rule::faithful, 0.0); const int m = 60;
    for (int z = 0; z < 121; ++z) for (int y = 0; y < 121; ++y) for (int x = 0; x < 121; ++x) {
        const double r2 = (x-m)*(x-m)+(y-m)*(y-m)+(z-m)*(z-m); for (auto& v : p.a) v[p.id(x,y,z)] = std::exp(-r2 / 18.0); }
    auto front = [&](int k) { double best = -1, at = 0; std::vector<double> f; const int nmax = k == 1 ? 58 : 34;
        for (int i = 0; i < nmax; ++i) f.push_back(p.level(p.id(m + i, m + (k == 3) * i, m + (k == 3) * i)) * i * std::sqrt(double(k)));
        for (int i = 4; i + 1 < nmax; ++i) if (f[i] > best) { best = f[i]; const double den = f[i-1] - 2*f[i] + f[i+1]; at = i + 0.5 * (f[i-1] - f[i+1]) / den; }
        return at * std::sqrt(double(k)); };
    for (int s = 0; s < 40; ++s) p.step(); const double a1 = front(1), d1 = front(3);
    for (int s = 0; s < 40; ++s) p.step(); const double a2 = front(1), d2 = front(3);
    const double sa = (a2 - a1) / 40, sd = (d2 - d1) / 40, w = 1 / std::sqrt(3.0);
    std::printf("  relay speed (hops per tick): axis %.4f  diagonal %.4f  expected %.4f   %s\n", sa, sd, w, pass(std::fabs(sa/w-1) < .02 && std::fabs(sd/w-1) < .02));
}
void T1() {
    std::puts("\nT1  inverse square, one drawing site");
    for (Rule r : {Rule::faithful, Rule::scrambling}) {
        Lattice l(61, r, 1.0); const int m = 30; l.G[l.id(m, m, m)] = 0.5; l.settle(); l.average(6 * 61);
        double sx = 0, sy = 0, sxx = 0, sxy = 0; int n = 0; double c10 = 0;
        for (int i = 5; i <= 15; ++i) { const double J = norm(l.flow(m + i, m, m)), X = std::log(i), Y = std::log(J); sx += X; sy += Y; sxx += X*X; sxy += X*Y; ++n;
            if (i == 10) c10 = J * 4 * pi * 100 / l.total_draw(); }
        const double k = (n * sxy - sx * sy) / (n * sxx - sx * sx);
        std::printf("  rule %s: exponent %.4f   J*4*pi*r^2/draw at r=10: %.4f   level change at r=10: %+.2e   %s\n", r == Rule::faithful ? "D" : "C", k, c10,
            l.sum(l.id(m + 10, m, m)) / 6 - 1, pass(std::fabs(k + 2) < 0.05));
        // Amendment after the registered axis fit failed: is the excess the grid's? Prediction: a face difference across two hops
        // measures 1/(r^2-1), not 1/r^2, on the axis. (a) whole flux through closed cubes; (b) flow averaged over all directions.
        double lo = 1e9, hi = 0;
        for (int h : {3, 6, 10, 15, 20}) { double f = 0; for (int u = -h; u <= h; ++u) for (int v = -h; v <= h; ++v) for (int d = 0; d < 6; ++d) {
                int q[3]; q[d/2] = d % 2 ? -h : h; q[(d/2+1)%3] = u; q[(d/2+2)%3] = v; const std::size_t i = l.id(m+q[0], m+q[1], m+q[2]);
                f += (r == Rule::faithful ? l.level(i) - l.a[d][i] : (l.sum(i) - l.draw(i)) / 6.0) - l.a[d][i]; }
            f = -f / l.total_draw(); lo = std::min(lo, f); hi = std::max(hi, f); }
        std::array<double, 17> w{}, c{};
        for (int z = -16; z <= 16; ++z) for (int y = -16; y <= 16; ++y) for (int x = -16; x <= 16; ++x) { const double R = std::sqrt(double(x*x+y*y+z*z)); const int b = int(std::lround(R));
            if (b < 5 || b > 15) continue; const V3 J = l.flow(m+x, m+y, m+z); w[b] += -(J.x*x+J.y*y+J.z*z)/R*R*R; c[b] += 1; }
        double tx = 0, ty = 0, txx = 0, txy = 0; for (int b = 5; b <= 15; ++b) { const double X = std::log(b), Y = std::log(w[b]/c[b]/(b*b)); tx += X; ty += Y; txx += X*X; txy += X*Y; }
        std::printf("          amended: flux through cubes 3..20 hops / draw = %.6f to %.6f; direction-averaged exponent %.4f  %s\n", lo, hi, (11*txy-tx*ty)/(11*txx-tx*tx), pass(std::fabs((11*txy-tx*ty)/(11*txx-tx*tx)+2) < 0.05));
    }
}
void T2() {
    std::puts("\nT2  foam test: draw per site in a solid 5x5x5 clump / draw of a lone site");
    for (Rule r : {Rule::faithful, Rule::scrambling}) {
        std::vector<double> x, y; std::printf("  rule %s:", r == Rule::faithful ? "D" : "C");
        for (int L : {21, 31, 41}) { double d[2];
            for (int big : {0, 1}) { Lattice l(L, r, 1.0); l.blob(L/2, L/2, L/2, big ? 2 : 0, 0.5); l.settle(); d[big] = l.total_draw() / (big ? 125 : 1); }
            x.push_back(1.0 / (L * L)); y.push_back(d[1] / d[0]); std::printf("  L=%d %.5f", L, y.back()); }
        const double e = (y[2] * x[1] - y[1] * x[2]) / (x[1] - x[2]); // two largest boxes
        std::printf("  -> open space %.5f  %s\n", e, r == Rule::faithful ? pass(std::fabs(e - 1) < 0.01) : (e < 0.9 ? "shades, as registered" : "NOT AS REGISTERED"));
    }
}
void T3() {
    std::puts("\nT3  eclipse: source S at -12, 5x5x5 clump M at 0, probe P at +12; and M moved 12 aside");
    for (Rule r : {Rule::faithful, Rule::scrambling}) {
        const int L = 41, m = 20; auto run = [&](bool s, int side) { Lattice l(L, r, 1.0); if (s) l.G[l.id(m - 12, m, m)] = 0.5;
            if (side >= 0) l.blob(m, m + side, m, 2, 2.0); l.settle(); return l.flow(m + 12, m, m); };
        const V3 lone = run(true, -1), in = run(true, 0) - run(false, 0), off = run(true, 12) - run(false, 12);
        std::printf("  rule %s: S's flow at P, M in line %.5f of clear, M aside %.5f   %s\n", r == Rule::faithful ? "D" : "C", in.x / lone.x, off.x / lone.x,
            r == Rule::faithful ? pass(std::fabs(in.x / lone.x - 1) < 0.01) : "");
    }
    // Amendment after the registered single-box run failed. Hypothesis: the walls. S lowers the level in a finite box by ~1/L^2, M then
    // draws less, and that is what P sees. If so the loss goes to zero as 1/L^2; a real shadow would not.
    std::vector<double> x, y; std::printf("  amended, rule D, M in line, larger boxes:");
    for (int L : {33, 45, 61}) { const int m = L / 2; auto run = [&](bool s, bool c) { Lattice l(L, Rule::faithful, 1.0); if (s) l.G[l.id(m - 12, m, m)] = 0.5;
            if (c) l.blob(m, m, m, 2, 2.0); l.settle(); l.average(6 * L); return l.flow(m + 12, m, m).x; };
        const double f = (run(true, true) - run(false, true)) / run(true, false); x.push_back(1.0/(L*L)); y.push_back(1 - f); std::printf("  L=%d loss %.4f", L, 1 - f); }
    const double open = (y[2]*x[1] - y[1]*x[2]) / (x[1] - x[2]);
    std::printf("\n    loss x L^2: %.0f %.0f %.0f   open space loss %+.4f  %s\n", y[0]/x[0], y[1]/x[1], y[2]/x[2], open, pass(std::fabs(open) < 0.01));
    // Second amendment. The loss above is not a clean 1/L^2, so that extrapolation is not relied on. Direct test: a steady faithful relay has a
    // uniform level, lowered by the walls by draw/(6 L^2). Feeding the walls a0 = 1 + G_total/(6 L^2) puts the box in open-space conditions.
    // A wall effect must then vanish at every size; a real shadow must stay.
    std::printf("  open-space walls, rule D:");
    bool good = true;
    for (int L : {33, 45}) { const int m = L / 2; double dev = 0; auto run = [&](bool s, bool c) { const double g = (s ? 0.5 : 0) + (c ? 250.0 : 0);
            Lattice l(L, Rule::faithful, 1 + g / (6.0 * L * L)); if (s) l.G[l.id(m - 12, m, m)] = 0.5; if (c) l.blob(m, m, m, 2, 2.0); l.settle(); l.average(6 * L);
            for (std::size_t i = 0; i < l.G.size(); ++i) dev = std::max(dev, std::fabs(l.level(i) / 2 - 1)); return l.flow(m + 12, m, m).x; };
        const double f = (run(true, true) - run(false, true)) / run(true, false); good = good && std::fabs(f - 1) < 0.01;
        std::printf("  L=%d flow behind M / clear %.6f (level uniform to %.0e)", L, f, dev); }
    std::printf("  %s\n", pass(good));
    std::puts("  rule A (rays), opaque M covering S: 0.00000 by geometry");
}
void T4() {
    std::puts("\nT4  rays: push on sphere B (radius 1) from sphere A (radius 1) 4 away, isotropic influx, unit energy density");
    std::mt19937_64 g(7); std::uniform_real_distribution<double> U;
    auto hit = [](V3 p, V3 k, V3 c) { const V3 o = p - c; const double b = dot(o, k), q = b*b - dot(o, o) + 1; if (q <= 0) return -1.0; const double t = -b - std::sqrt(q); return t > 1e-9 ? t : -1.0; };
    const V3 A{4, 0, 0}, B{};
    for (auto [wA, wB] : {std::pair{0., 0.}, {0.5, 0.}, {0.9, 0.}, {1., 0.}, {1., 1.}}) {
        const int N = 4000000; double s = 0, s2 = 0;
        for (int i = 0; i < N; ++i) {
            const double cz = 2*U(g)-1, ph = 2*pi*U(g), sz = std::sqrt(1-cz*cz); const V3 n{sz*std::cos(ph), sz*std::sin(ph), cz};
            const double ct = std::sqrt(U(g)), st = std::sqrt(1-ct*ct), f = 2*pi*U(g); V3 t = std::fabs(n.x) < .9 ? V3{1,0,0} : V3{0,1,0};
            t = t - n * dot(t, n); t = t * (1 / norm(t)); const V3 u{n.y*t.z-n.z*t.y, n.z*t.x-n.x*t.z, n.x*t.y-n.y*t.x};
            V3 back = n*ct + t*(st*std::cos(f)) + u*(st*std::sin(f)); const V3 in = back * -1.0, out = in - n*(2*dot(in, n));
            double w = 1; V3 p = n; // trace the arriving ray backwards to open space
            for (int k = 0; k < 200 && w > 0; ++k) { const double ta = hit(p, back, A), tb = hit(p, back, B); if (ta < 0 && tb < 0) break;
                const bool isA = ta > 0 && (tb < 0 || ta < tb); p = p + back * (isA ? ta : tb); const V3 q = p - (isA ? A : B); back = back - q*(2*dot(back, q)); w *= isA ? wA : wB; }
            const double F = w * (in.x - wB * out.x); s += F; s2 += F*F; }
        const double norm_ = 4*pi/4.0, mean = s/N*norm_, err = std::sqrt((s2/N - s/N*s/N)/N)*norm_; // arriving flux u c/4 per unit area
        std::printf("  A returns %.1f, B returns %.1f: push towards A %+.5f +- %.5f  %s\n", wA, wB, mean, err, wA == 1 ? pass(std::fabs(mean) < 3*err) : "");
    }
    std::printf("  Law III for opaque A and B, (pi/4) R1^2 R2^2/r^2 = %.5f: its P is the energy density of the influx, three times the pressure\n", pi/4/16);
}
void T5() {
    std::puts("\nT5  aberration: a source moving at 0.4 of the relay speed, seen from a point abreast (18 hops)");
    Lattice l(141, Rule::faithful, 0.0); const int m = 70; const double v = 0.4/std::sqrt(3.0); double xs = m - 32; const int T = 260;
    std::vector<std::size_t> used;
    for (int t = 0; t < T; ++t) {
        for (auto i : used) l.inject[i] = 0; used.clear();
        const double ramp = t < 50 ? 0.5*(1-std::cos(pi*t/50)) : 1; const int c = int(std::lround(xs)); double q = 0;
        for (int z = -6; z <= 6; ++z) for (int y = -6; y <= 6; ++y) for (int x = -7; x <= 7; ++x) { const std::size_t i = l.id(c+x, m+y, m+z);
            const double w = std::exp(-((c+x-xs)*(c+x-xs) + y*y + z*z)/8.0); l.inject[i] = w; q += w; used.push_back(i); }
        for (auto i : used) l.inject[i] *= ramp/q;
        l.step(); xs += v;
    }
    xs -= v; // the source position that produced the last outgoing state is one tick old
    const int px = int(std::lround(xs)); const V3 J = l.flow(px, m + 18, m) - V3{}; // half-cell offset removed below
    const double off = xs - px, ang = std::atan2(-J.x, -J.y)*180/pi, now = std::atan2(off, -18.0*-1)*180/pi;
    double tau = 0; for (int k = 0; k < 50; ++k) tau = std::sqrt(3.0*(18*18 + (off - v*tau)*(off - v*tau)));
    const double late = std::atan2(off - v*tau, 18.0)*180/pi; const double seen = -ang;
    std::printf("  direction of the flow, degrees from abreast: %.2f   present position %.2f   light-delayed position %.2f   %s\n", seen, now, late, pass(std::fabs(seen-now) < 3 && std::fabs(late-now) > 15));
}
void T6() {
    using namespace sdt::laws; namespace M = measured;
    std::puts("\nT6  heat and drag");
    const double k = 4*pi*M::c*M::c*bridge::Om_per_proton/M::m_p; // 4 pi c^2 Om per kg; P below is Law III's P = energy density
    const double h = 1.3e-23, P = k/(h*h), heat = 47e12/5.9722e24, yr = 3.15576e7;
    std::printf("  protons' discs (radius R_p) on a line through the Earth: %.1e  -> the gaps between nuclei do not make the Earth transparent\n", 5513.0*2*6.371e6/M::m_p*pi*M::R_p*M::R_p);
    std::printf("  measured heat of the Earth %.1e W/kg\n", heat);
    std::printf("  rule A at the lunar-ranging floor %.2e Pa: heat %.1e W/kg, drag %.1e per s\n", P, P*M::c*h, 4*P*h/(3*M::c));
    const double Ph = std::pow(heat/M::c, 2)/k; std::printf("  rule A needs P < %.1e Pa for the heat and P > %.1e Pa for transparency: no pressure does both (%.0f orders apart)\n", Ph, P, std::log10(P/Ph));
    std::printf("  rule D: any power p taken per kg brings drag p/c^2; the Earth's whole heat allows at most %.1e per year (bound 1e-12)  %s\n", heat/(M::c*M::c)*yr, pass(heat/(M::c*M::c)*yr < 1e-12));
}
void T7() {
    std::puts("\nT7  second order: three bodies at rest, one energy function, clock factor e^(-z)");
    const V3 x[3] = {{0,0,0},{1,0,0},{0.3,1.4,0.2}}; double worst = 0;
    for (double s : {1e-3, 1e-4}) { const double m[3] = {1*s, 2*s, 0.5*s}; double q[3] = {m[0], m[1], m[2]}, z[3];
        for (int it = 0; it < 60; ++it) { for (int i = 0; i < 3; ++i) { z[i] = 0; for (int j = 0; j < 3; ++j) if (j != i) z[i] += q[j]/norm(x[i]-x[j]); } for (int i = 0; i < 3; ++i) q[i] = m[i]*std::exp(-z[i]); }
        long double E = 0, first = 0, second = 0; for (int i = 0; i < 3; ++i) { E += m[i]*std::expm1((long double)-z[i]) + 0.5L*q[i]*z[i]; long double u = 0; for (int j = 0; j < 3; ++j) if (j != i) u += m[j]/(long double)norm(x[i]-x[j]); first -= 0.5L*m[i]*u; second += m[i]*u*u; }
        const double c = double((E-first)/second); worst = std::fabs(c-0.5); std::printf("  scale %.0e: second-order coefficient %.6f (Einstein-Infeld-Hoffmann 0.5)\n", s, c); }
    std::printf("  %s: equal and opposite pushes require the draw to fall as e^(-z)\n", pass(worst < 1e-3));
    const double m1 = 2e-5, m2 = 1e-5, net = m1*m2*(std::expm1(-m2)-std::expm1(-m1)); // r = 1
    std::printf("  control, draw independent of depth: unbalanced push = %.4f x m1 m2 (m1-m2)/r^3, i.e. zeta_2 = %.2f against a bound of 4e-5: ruled out\n", net/(m1*m2*(m1-m2)), net/(m1*m2*(m1-m2)));
}
}
int main(int argc, char** argv) { setvbuf(stdout, nullptr, _IOLBF, 0); const char w = argc > 1 ? argv[1][0] : 'a';
    if (w == 'a') std::puts("GOM45 relay occlusion. Rules: A ray absorbing, B ray redirecting, C relay scrambling, D relay faithful."); 
    void (*const t[])() = {V0, T1, T2, T3, T4, T5, T6, T7}; // one test by number, or all
    for (int i = 0; i < 8; ++i) if (w == 'a' || w == '0' + i) t[i](); }
