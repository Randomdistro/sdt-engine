# Chapter 8 (edition) - criteria registered before the instrument was rebuilt

Registered 2026-11-17. The one-dimensional "relay update" of the full textbook (labelled TOY there) is built out into a reference model:
the conservative relay update u' = P u, P = I - f L, on a periodic contact graph with Laplacian L = D - A, f the declared fraction passed
per contact per relay interval (a SYNTHETIC control parameter, printed with that tag). Carried unchanged: V1 (f = 1/3 one step), V2
(log-variable quadrature), V3 (step_locus on a known path), T1 (1D relay update in double precision and exact rational arithmetic;
the chapter reads it as the one-dimensional case of the reference model), T2 (arrest, accumulated displacement), T3 (path across
the polar axis), and from T4 the single statement that the engine applies a floor of 0.5e-12 at d = 1 exactly. Not carried: the
assertions about the accuracy of the engine's step near the centre (budget 8u/rho^2, loss at rho = 1e-8, direction labels); they are
replaced by E7, which tests the cancellation-free half-angle form against the law-of-cosines form implemented in the instrument.

Derivations fixed here. (1) sum_i (P u)_i = sum_i u_i (column sums 1). (2) P >= 0 entrywise iff f d_max <= 1; for a d-regular graph
||P||_1 = |1 - f d| + f d = max(1, 2 f d - 1). (3) Eigenvalues of P are 1 - f lambda_k, lambda_k in spec(L) subset [0, lambda_max];
l2-stability iff f lambda_max <= 2; a bipartite regular graph has lambda_max = 2 d, so stability and positivity thresholds coincide; fcc has
lambda_max = 16 < 2 d = 24, so stability holds to f = 1/8 while positivity holds to f = 1/12. (4) Periodic chain of L cells:
slowest decaying mode cos(2 pi i / L), eigenvalue mu_2 = 1 - 2 f (1 - cos(2 pi / L)). (5) With tau = f ell^2 / D the update is the
explicit discretisation of u_t = D u_xx with truncation error D ell^2 u_xxxx (f/2 - 1/12) + O(ell^4): second order for f != 1/6,
fourth order at f = 1/6. (6) Centre step: |r0 n0 + d u| for u = -n0 is |r0 - d|; half-angle form r^2 = (r0-d)^2 + 4 r0 d cos^2(psi/2)
with cos^2(psi/2) = |n0 + u|^2 / 4; law-of-cosines form r^2 = r0^2 + d^2 + 2 r0 d cos(psi).

| id | object | procedure | acceptance criterion |
| --- | --- | --- | --- |
| V4 | graph builder and power iteration (instrument validation) | periodic chain (64 cells), square (16x16), simple cubic (8^3): degree and lambda_max against 4, 8, 12 | degree exact; lambda_max within 1e-8 relative |
| E1 | thresholds | six graphs: chain, square, simple cubic, diamond (coordination 4), bcc, fcc: degree d = 2, 4, 6, 4, 8, 12; lambda_max by power iteration against 4, 8, 12, 8, 16, 16 | degree exact; lambda_max within 1e-8; positivity threshold 1/d; stability threshold 2/lambda_max equals 1/d for the five bipartite graphs and is 1/8 for fcc |
| E2 | positivity and conservation | each graph, delta start, 200 steps at f = 0.999/d: minimum >= 0 and total 1 (compensated sum); at f = 1.2/d: the minimum after one step equals 1 - 1.2 | total within 1e-12; minimum exactly 1 - 1.2 to 1e-15 |
| E3 | l1 norm | simple cubic graph: ||P delta||_1 against max(1, 2 f d - 1) at f d = 0.5, 1, 1.5, 2, 3; 1000 random signed vectors, 20 steps at f = 1/d and 0.5/d: worst ratio ||P^m w||_1 / ||w||_1 | equality to 1e-14; ratio <= 1 + 1e-14 |
| E4 | l2 stability | each graph: random start, 400 steps at f = 0.95 (2/lambda_max): norm ratio <= 1 + 1e-9; at f = 1.05 (2/lambda_max): norm ratio >= 1e6; fcc at f = 1.25/12: minimum after one step is 1 - 12 f < 0 and the norm ratio <= 1 + 1e-9 | as stated |
| E5 | relaxation | periodic chain of 32 cells, f = 0.25, slowest mode after 200 steps against mu_2^200 cos(2 pi i/32) | worst absolute difference 1e-13 |
| E6 | convergence to u_t = D u_xx | D = 1, T = 0.25, initial Gaussian of standard deviation 0.25 sampled at cell centres, periodic domain [-6, 6), n = 8, 16, 32, 64, 128 cells per unit length; f = 1/4 (m = n^2 steps) and f = 1/6 (m = 1.5 n^2 steps); max-norm error against the exact Gaussian of variance 0.0625 + 0.5; mass conserved | observed order log2(e_n / e_2n): f = 1/4: within [1.9, 2.1] for 32->64 and 64->128; f = 1/6: at least 3.5 for 16->32 and 32->64; mass within 1e-12 |
| E7 | centre step | rho = 1e-2 ... 1e-12 on both sides of the centre (r0 = 1, d = 1 -+ rho): half-angle form radius against |1 - d| computed from the stored d; law-of-cosines form radius error against 8 u / rho^2 | half-angle relative error <= 4e-16; law-of-cosines error <= 8u/rho^2 + 1e-15 |
