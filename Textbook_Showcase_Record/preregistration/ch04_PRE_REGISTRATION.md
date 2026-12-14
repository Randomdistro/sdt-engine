# Chapter 4 (edition) — criteria registered before the instrument was rebuilt and extended

Registered 2026-11-17. The registered tests of the full textbook (V1-V2, T3-T6) are carried with their criteria and their
numerical kernels unchanged. The instrument is rewritten onto the shared helper (`tb_common.hpp`) so that its output uses the
edition format; the mojibake in the original's strings is removed. New criteria follow, each with its expected value fixed here.

Derivations fixed here.

(a) Displaced observer, all orders. With L(theta) = -s cos(theta) + sqrt(R^2 - s^2 sin^2(theta)), mu = cos(theta):
<L> = (1/2) int_{-1}^{1} L dmu = R/2 + ((R^2 - s^2)/(2 s)) asinh( s / sqrt(R^2 - s^2) ) = R [ 1/2 + ((1 - e^2)/(2 e)) atanh(e) ],
e = s/R (because asinh(e / sqrt(1 - e^2)) = atanh e). Series: <L>/R = 1 - sum_{j>=1} e^{2j} / (4 j^2 - 1). Edge: <L>/R -> 1/2 as e -> 1.
<L cos(theta)> = -s/3 exactly.

(b) Offsets of the lattice sums. With the Epstein sum Z(s) = sum' |p|^(-2s) over Z^3 minus the origin, continued analytically,
S_pt(R) - R -> Z(1)/(4 pi) = M/4 as R -> infinity, M = Z(1)/pi = Z(1/2) the simple-cubic Madelung (Wigner) constant, M = -2.837297479.
For the sphere-target kernel, D = S_sph - S_pt tends to sum_{k>=1} c_k pi^-(k+1) Z(k+1) / 4 with c_k = 2 |binom(1/2, k+1)|
(c_1 = 1/4, c_2 = 1/8, c_3 = 5/64).
Theta representation (cubic lattice, theta(t) = (sum_n exp(-pi t n^2))^3):
Z(s) = pi^s / Gamma(s) [ 1/(s - 3/2) - 1/s + int_1^inf ( t^(s-1) + t^(1/2 - s) ) (theta(t) - 1) dt ].

| id | object | procedure | acceptance criterion |
|---|---|---|---|
| V3 | theta representation of Z(s) (instrument validation) | Z(6) and Z(3) from the theta formula against the direct lattice sums sum' |p|^-12 and sum' |p|^-6 (ball R = 64) | Z(6): relative 1e-12; Z(3): relative 5e-6 (the tail of the direct sum beyond R = 64 is 1.9e-6 of its value) |
| E1 | Madelung constant | M = Z(1)/pi from the theta formula | -2.837297479, absolute 1e-9 |
| E2 | offset of the point-kernel sum | S_pt(R) - R at R = 16, 32, 64, 128, 256 (the sums of T3) against M/4 | each within 0.03 |
| E3 | offset of the sphere-target sum | D(256) = S_sph(256) - S_pt(256) against the series for D with k up to 12 (Z(k+1) from the theta formula) | within 1e-3 (the tail beyond R = 256 is about 1/(4 pi R) = 3e-4) |
| E4 | displaced observer, all orders | closed form <L>/R against Gauss-Legendre quadrature in mu (48 points) at e = 0.1, 0.5, 0.9; series with j <= 12 at e = 0.5; <L cos theta> against -s/3 at e = 0.9 | closed form: relative 1e-12; series: relative 1e-9; first moment: relative 1e-12 |
| E5 | edge value | closed form at e = 1 - 1e-12 | 1/2, absolute 1e-10 |

Amendment before coding (same day): E5 was registered at e = 1 - 1e-9 with tolerance 1e-8. The closed form exceeds 1/2 by
(1 - e^2)/(2e) atanh(e), which is 1.07e-8 at e = 1 - 1e-9, so that criterion was arithmetically unattainable; it is registered at
e = 1 - 1e-12 (excess 1.4e-11) with tolerance 1e-10.

Instrument validation order: V1 and V2 (original) and V3 are run before any E-test.
