# Chapter 10 (edition) - criteria registered before the instrument was extended

Registered 2026-11-17. Carried unchanged from `Textbook/examples/ch10_occlusion_geometry.cpp`: V1-V2, T1 (spherical lens against two independent
routes), T2 (union of two shadows), T3 first criterion (F / Law III form = 1 for 20 cases with r >= R1 + R2), T4 (engine quadrature and
seven-circle geometry). Not carried: the T3 assertion about r = 0.75 (R1 + R2), where the bodies would overlap (outside the model).

Derivations fixed here. (a) Far field for arbitrary bodies: rays within a small angle of the axis, cos(gamma) -> 1, and (10.3) give
F = q A_1 A_2 / r^2 with A_i the projected areas along the axis; for spheres the formula is exact for all r >= R1 + R2. (b) Cauchy: the
orientation-mean projected area of a convex body of surface area S is S/4; hence for independent random orientations <F> = q (S_1/4)(S_2/4)/r^2
= U S_1 S_2 / (64 pi r^2), which equals (pi/4) U R1^2 R2^2 / r^2 for spheres. (c) Cubic cell of edge l: projected area l^2 (|n_x| + |n_y| + |n_z|),
extremes l^2 (face-on) and sqrt3 l^2 (corner-on) by |n|_2 <= |n|_1 <= sqrt3 |n|_2, mean 3 l^2/2.

| id | object | procedure | acceptance criterion |
| --- | --- | --- | --- |
| E1 | Cauchy mean projected area | unit cube (A = |n_x|+|n_y|+|n_z|), cylinder a = 1, h = 2 (A = pi |cos t| + 4 sin t), sphere radius 1 (A = pi): sphere average by composite Gauss-Legendre with panels split at the kinks | S/4 = 3/2, 3 pi/2, pi to 1e-12 relative |
| E2 | symmetry of the finite-body force | F(R1,R2,r) against F(R2,R1,r) for (1,3), (1,0.2), (3,1) at r = 1, 2, 10 times (R1+R2) | relative 1e-11 |

## Illustration set (registered 2026-11-18 before any figure existed)

Toolkit validated first on known answers (`sb_figs.py --selftest`, `sb_diagram.py --selftest`). Data figures plot the instrument's own CSV
rows; each CSV row count and the closure conditions below are criteria of the instrument.

| id | type | content | data source and criterion |
| --- | --- | --- | --- |
| G1 | Figure 10.1 (data) | planar lens area A_ov(d), (R1,R2) = (1,1) and (2,1), d in [0,3] | 121 rows from lens_area; A_ov(0) = pi for (1,1); A_ov(1) = 2 pi/3 - sqrt3/2 to 1e-13 |
| G2 | Figure 10.2 (data) | cumulative fraction C(u) of the axial force accumulated within plane radius u, pairs (1,1), (1,0.2), (3,1); u/(R1+R2) in [0,1.5] | 91 rows; C(R1+R2) = 1 to 1e-9 for each pair (radial form of (10.3): 2 pi int_0^(R1+R2) u A_ov du = pi^2 R1^2 R2^2); C non-decreasing |
| G3 | Figure 10.3 (diagram) | plane perpendicular to a ray: discs R1, R2 with centres u apart, lens shaded | geometry computed from (10.2); lens area printed equals lens_area(R1,R2,u) |
| G4 | Figure 10.4 (flowchart) | derivation chain P9 -> (10.2) -> (10.3) -> (10.4) -> Prop 10.1 with checks T3, E2; Cauchy branch -> E1; cap branch -> T1, T2; discretisation -> T4 | layout validated by sb_diagram (no overlap, no crossing edge) |
| G5 | Table 10.4 (comparison) | exact axial disc solid angle against the engine quadrature at d/R = 0.5, 1, 2, 5, 10, 100 | values and relative errors from the T4 lines of the output |
| G6 | Impression 10.1 | two solid spheres in an isotropic arrival; fewer arrivals through the facing sides; push arrows only | schematic; caption states schematic, not to scale, not data |
