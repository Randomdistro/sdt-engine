# Chapter 9 (edition) - criteria registered before the instrument was extended

Registered 2026-11-17. Carried from `Textbook/examples/ch09_directional_convergence.cpp`: V1-V3 (sphere quadrature on known integrals), T1-T2
(plane tractions), T3 (displaced observer, series), T4 (sphere in a beam), T5 (cap quadratures), T6 (engine agreement). The instrument is
moved onto the shared helper (output format of the edition); the "registered limit" wording of T3 is removed, its criterion
(relative deviation from 1/15 at most 3 (s/R)^2) is carried.

Derivations fixed here (kappa = eps = ell = R = 1; s = displacement; A = 1 - s^2; common-ball premise).
(a) Exact stress at a displaced target: Pi_par = <L mu^2>, Pi_perp = <L (1 - mu^2)/2> over the sphere, L = -s mu + sqrt(A + s^2 mu^2). The odd
term drops, so Pi_par = int_0^1 mu^2 sqrt(A + s^2 mu^2) dmu and Phi = I0 = int_0^1 sqrt(A + s^2 mu^2) dmu = 1/2 + (A/(2 s)) atanh(s). Then
Pi_par = (1 + s^2)/(8 s^2) - ((1 - s^2)^2/(8 s^3)) atanh(s),  Pi_perp = (I0 - Pi_par)/2,  Pi_par + 2 Pi_perp = I0.
Edge s -> 1: Pi_par -> 1/4, Pi_perp -> 1/8, (Pi_par - Pi_perp)/Phi -> 1/4. Small s: Pi_par = 1/3 - s^2/15 - s^4/105 - ...
(b) Displacement cascade for an excluded volume V = (4 pi/3) R^3: shell k between radii R (k+1)^(1/3) and R (k+2)^(1/3) has volume V; the
outward displacement is t(r) = V/(4 pi r^2), t(R) = R/3; the shells thin to one cell edge ell_P at r_* = sqrt(V/(4 pi ell_P)); the number of
shells to r_* is (r_*/R)^3; r_*(proton)/r_*(electron) = sqrt(m_p/m_e). Engine volumes: law_IV::V_disp_e, V_disp_p, R_excl_e, R_excl_p.
(c) G(x) = 2 (1 - sqrt(1 - x))/x = 1 + x/4 + x^2/8 + 5 x^3/64 + ..., x = (R1/r)^2.

| id | object | procedure | acceptance criterion |
| --- | --- | --- | --- |
| E1 | exact stress | s = 0.1, 0.5, 0.9: closed forms of Pi_par, Pi_perp, Phi against the Gauss-Legendre quadrature of T3; edge values at s = 1 - 1e-6 | 1e-12 relative; edge: within 1e-6 of 1/4, 1/8, 1/2, 1/4 |
| E2 | displacement cascade | engine volumes of the electron and proton: shell volume V for k = 0..5; t(R_excl) = R_excl/3; r_* and the shell count (r_*/R)^3; ratio of the two r_* against sqrt(m_p/m_e) | shell volumes 1e-12; t = R/3 to 1e-14; ratio 1e-12; values printed and compared with 2.2168e-14, 9.4991e-13 m (relative 1e-4) and 4.57e20, 1.96e22 (relative 5e-3) |
| E3 | cap/projection series | G at r/R1 = 10 against 1 + x/4 + x^2/8 + 5 x^3/64 | 1e-10 relative |

Post-run clauses (2026-11-17, after run 1; marked as added after a run). Run 1 met every carried criterion and E2, and the E1 interior
checks; four registered tolerances were arithmetic slips of the registration. (i) E1 edge values at s = 1 - 1e-6: the excess over the limit
is O((1-s) ln(1-s)), 7.3e-6 for Phi, so the registered 1e-6 was unattainable by size; the edge test is moved to s = 1 - 1e-12 (excess 1.4e-11)
with tolerance 1e-10. (ii) E3: the series omitted the next term 7 x^4/128 = 5.5e-10 at x = 0.01; the tolerance is 1e-9 (as for the
analogous series of Chapter 2). The physics is unchanged. Run 1 is kept in Textbook_Showcase_Record/runs/ch09_run1_output.txt.
