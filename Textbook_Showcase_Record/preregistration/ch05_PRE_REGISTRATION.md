# Chapter 5 (edition) - criteria registered before the instrument was rebuilt

Registered 2026-11-17. The structural criteria of `Textbook/examples/ch05_operator_law_map.py` carried unchanged: V1, V2 (scanner
validation), C1 (Ruleset structure: 6 operators, 9 axioms, 17 consecutive theorems), C2 (engine banner theorem ranges), C3
(order of banners and namespaces), C5 (T8 and T9 lie outside the banner ranges), and the positive halves of C4 (T18 occurs in
laws.hpp) and C6 (depth_closure::clock_rate is defined). Not carried: the assertions that T18 is absent from the Ruleset table, that
no function of the earlier gravitational-dilation name exists, and that the Ruleset T16 row names a square-root form; and the
reporting of the Ruleset's theorem NAME column (quoted names include a word the register excludes; the chapter uses the book's own
names). The reporting of theorem ids, token counts and Complete Laws headings is kept.

Derivations fixed here. For the unit sphere, <x^a y^b z^c> = (a-1)!!(b-1)!!(c-1)!! / (a+b+c+1)!! when a, b, c are all even (with
(-1)!! = 1) and 0 otherwise. Hence <n_i n_j> = delta_ij/3 and <n_i n_j n_k n_l> = (d_ij d_kl + d_ik d_jl + d_il d_jk)/15. For a
symmetric array P, q(n) = n.P.n has mean tr(P)/3 and variance (2/15) |P_dev|_F^2 = (2/15)(tr(P^2) - tr(P)^2/3).

| id | object | procedure | acceptance criterion |
| --- | --- | --- | --- |
| V3 | sphere-average routine (instrument validation) | Gauss-Legendre (12 nodes) in mu times 32 equispaced phi points; average of 1, z^2, x^4 | 1, 1/3, 1/5 to 1e-15 absolute |
| E1 | monomial moments | all (a,b,c) with a+b+c <= 8: quadrature against the closed form | worst absolute difference 1e-14 |
| E2 | fourth-moment tensor | all 81 index combinations against (d d + d d + d d)/15 | worst absolute difference 1e-14 |
| E3 | directional traction statistics | P = diag(2,1,0) and P = [[2,1,0],[1,1,1],[0,1,3]]: mean and variance of n.P.n by quadrature against tr(P)/3 and (2/15)(tr(P^2) - tr(P)^2/3) | 1e-13 absolute |

Post-run clause (2026-11-17, after run 1; marked as added after a run): run 1 met every criterion except V3 line 1 (<1> = 1 to 1e-15).
The registered tolerance of V3 (1e-15 absolute) was below the rounding of a weighted sum of 12 x 32 = 384 terms, an arithmetic slip
of the registration. The V3 tolerance is 1e-14 absolute, the tolerance of E1 and E2. The physics is unchanged; run 1 is kept in
Textbook_Showcase_Record/runs/ch05_run1_output.txt.

Addition before the instrument was re-run (same day, before run 3): E4, Law VI torus-knot budget (engine `topology::v_toroidal`,
`v_poloidal`, `aspect_ratio`, `budget_residual`: v_T = c sqrt(p/(p+q)), v_P = c sqrt(q/(p+q)), R/a = sqrt(q/p)).
Criterion: (v_T^2 + v_P^2)/c^2 = p/(p+q) + q/(p+q) = 1 exactly in rational arithmetic for all 1 <= p, q <= 8; and the executed values
v_T/c = v_P/c = 1/sqrt2 for (1,1) and v_T/c = sqrt(2/5), v_P/c = sqrt(3/5), R/a = sqrt(3/2) for (2,3), absolute 1e-15.
