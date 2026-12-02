# Chapter 11 (edition) - criteria registered before the instrument was extended

Registered 2026-11-17. Carried unchanged from `Textbook/examples/ch11_universal_interaction.cpp`: V0-V2, T1 (three forms of P_eff, 4 checks),
T2 (Coulomb form, 3 checks), T3 (inverse square over six decades), T4 first two checks (count scaling, F_nuc-e(1,a_0) = F_Coulomb(a_0)),
T5 (hydrogen balance), T6 (measured radius against lock radius), T7 (transfer function). Not carried: the T4 assertion that the geometry
R_nuc = Z R_p gives the ratio 4 (a statement about a rejected geometry). The pressure-ladder lines stay as reported values.

Object of the additions. Law III with P_eff = 4 alpha hbar c / (pi R_lock^2 r_e^2), R_lock = 4 hbar/(m_p c), r_e = alpha^2 a_0 (engine
`law_III`, laws.hpp:457-561) and the hierarchy of Section 11.3.1, which the original evaluated by hand (no registered instrument).
R_int = sqrt(R_lock r_e) is formed locally. External comparison datum, declared and used only in E3: Newton's constant of CODATA 2022,
G = 6.67430e-11 m^3 kg^-1 s^-2 (OBSERVED; six digits); the engine stores no G symbol, and the stored l_P (seven digits, CODATA Planck length)
carries G (laws.hpp:111-119).

Derivations fixed here.
(a) Dimension algebra: with exponent vectors (M, L, T), hbar = (1,2,-1), c = (0,1,-1), m = (1,0,0), r = (0,1,0): P_eff = alpha hbar c/(R^2 r^2)
    = (1,-1,-2) = pressure = force/area; m_p^2 m_e^2 c^5/hbar^3 = (1,-1,-2); m_e c^2/V_int = (1,-1,-2); F = P R^4/r^2 = (1,1,-2); G-form
    l_P^2 c^3/hbar = (-1,3,-2); H dimensionless.
(b) Third closed form: with R_lock = 4 hbar/(m_p c) and r_e = alpha^2 a_0, P_eff = m_p^2 c^3/(4 pi alpha^3 hbar a_0^2). Log-sensitivities of P_eff to
    (m_p, c, alpha, hbar, a_0) are (2, 3, -3, -1, -2).
(c) Two counts: F(Z1,Z2,r) = (pi/4) P_eff (Z1 R_lock^2)(Z2 r_e^2)/r^2 = Z1 Z2 alpha hbar c/r^2; F_nuc-e(Z,r) = F(Z,1,r).
(d) Count law as Om scaling: F_nuc-e(Z,r) = m_e c^2 (Z r_e)/r^2, Om_Z = Z r_e; the circular law v^2 = c^2 Om_Z/r at r = a_0/Z gives v = Z alpha c.
(e) Hierarchy: H = pi R_int^2/(4 pi l_P^2) = R_lock r_e/(4 l_P^2) = alpha hbar^2/(m_p m_e c^2 l_P^2) (with R_lock = 4 hbar/(m_p c) and
    r_e = alpha hbar/(m_e c)); F_grav(r) = (pi/4) P_eff R_int^2 (2 l_P)^2/r^2 = F_C(r)/H = l_P^2 c^3 m_p m_e/(hbar r^2); G_equiv = l_P^2 c^3/hbar.
(f) Surfaces: R_excl,e = (9 m_e c^2/(4 pi P_conv))^(1/3) (sphere of the exclusion volume V_disp,e = 3 m_e c^2/P_conv); R_excl,p/R_excl,e = (m_p/m_e)^(1/3).
(g) Ladder: P_conv = N u_CMB, N = R_CMB/l_P; P_rad = u/3; P_cf,e = rho_eff,e c^2 = P_conv/3.

| id | object | procedure | acceptance criterion |
| --- | --- | --- | --- |
| E1 | ladder relations (g) | P_conv/u_CMB against R_CMB/l_P; P_cf,e (engine) against P_conv/3; V_disp,e P_conv against 3 m_e c^2 | 1e-12 relative each |
| E2 | surface ladder (f), Table 11.2 | (r/l_P)^2 for l_P, R_excl,e, R_excl,p, R_p, R_int, r_e, a_0 against the quoted 4-digit table entries 1, 3.170e28, 4.753e30, 2.710e39, 9.075e39, 3.040e40, 1.072e49; radii R_excl,e = 2.877582e-21, R_excl,p = 3.523686e-20, R_int = 1.539660e-15 against their 7-digit values; closed form of R_excl,e; ratio R_excl,p/R_excl,e against (m_p/m_e)^(1/3); strictly increasing order | 2e-3 (table entries), 5e-7 (7-digit radii), 1e-12 (closed form and ratio); order exact |
| E3 | hierarchy (e) | H_lock = R_lock r_e/(4 l_P^2) against pi R_int^2/(4 pi l_P^2) and against alpha hbar^2/(m_p m_e c^2 l_P^2); H_lock against 2.268662e39 and H_Rp (measured R_p) against 2.269105e39; H_lock against the measured ratio F_C(a_0)/(G m_p m_e/a_0^2) with G = 6.67430e-11; F_grav = F_C/H and F_grav = l_P^2 c^3 m_p m_e/(hbar r^2) at a_0, 1e-9 m, 1 m; G_equiv = l_P^2 c^3/hbar against 6.67430e-11 | 1e-12 (H_lock against the disc form), 1e-9 (H_lock against the seed form: it uses r_e = alpha hbar/(m_e c), which differs from the stored alpha^2 a_0 by the 5.2e-12 stored-constant spread of T1), 5e-7 (quoted digits), 2e-6 (measured ratio and G_equiv; bound from the 7-digit l_P and 6-digit G: 6.2e-7 + 7.5e-7), 1e-9 (F_grav) |
| E4 | G as an output | with varpi_b = r_e/H and G_out = c^2 varpi_b/m_p: G_out(R_lock) against l_P^2 c^3/hbar; G_out(R_p)/G_out(R_lock) against R_lock/R_p; G_out(R_p) against 6.67430e-11 printed with its relative difference | 1e-9; 1e-12; printed (no criterion) |
| E5 | domain | a_0 > R_lock + r_e (the finite-body law applies at the Bohr radius without overlap); ratio printed | exact |
| E6 | two counts (c) | F(Z1,Z2,r) against Z1 Z2 alpha hbar c/r^2 for Z1, Z2 = 1..12 at r = a_0; F_nuc-e(Z,a_0) against F(Z,1,a_0) | 1e-12 |
| E7 | Om scaling (d) | F_nuc-e(Z,r)/m_e against c^2 Z r_e/r^2, Z = 1..20, r = a_0/Z, 3 a_0, 1e-9 m; speed sqrt(c^2 Z r_e/(a_0/Z)) against Z alpha c; F_nuc-e(Z, a_0/Z) against m_e (Z alpha c)^2/(a_0/Z) | 1e-9 (force forms: stored-constant consistency 5e-12); 1e-12 (speed) |
| E8 | dimensions (a) | exponent-vector algebra validated on known answers (force = mass x acceleration = (1,1,-2); pressure = force/area; energy = (1,2,-2); G-form (-1,3,-2)) before use; then the dimension of P_eff in each of its forms, of F_occlusion, of F_Coulomb, of H, of G_equiv | exact integer equality |
| E9 | closed forms and sensitivities (b) | P_eff against m_p^2 c^3/(4 pi alpha^3 hbar a_0^2); central-difference log-derivatives (step 1e-4) of that form with respect to m_p, c, alpha, hbar, a_0 against (2, 3, -3, -1, -2) | 1e-9; 1e-7 absolute |

Amendment (2026-11-17, before the instrument was extended or run): the E3 tolerance for the seed form of H was first written as 1e-12 in the
same class as the disc form; the seed form carries the stored-constant spread of T1 (5.2e-12), so it is registered at 1e-9. No code or run existed.

Single-pass rule: every criterion above is computed in one run with the tolerances fixed here. A criterion that needs retuning after the run is
recorded as a post-run clause, with the failed run kept in `runs/`.

## Illustration set (registered 2026-11-18 before any figure existed)

| id | type | content | data source and criterion |
| --- | --- | --- | --- |
| G1 | Figure 11.1 (data, log axis) | pressure ladder u_CMB, P_rad, P_eff, P_cf, P_conv | 5 rows from the engine values printed in the ladder lines |
| G2 | Figure 11.2 (data, log-log) | F_Coulomb(r) and F_grav(r) = F_Coulomb(r)/H for r from R_lock + r_e to 1e-9 m, 31 points | rows satisfy F_C/F_grav = H to 1e-12 and log-slope -2 to 1e-12 between consecutive points; a_0 marked |
| G3 | Figure 11.3 (diagram) | conversion of surfaces: disc of radius R_int against the sphere of radius l_P, factor 4 | formula text from (11.8); H value from the output |
| G4 | Figure 11.4 (flowchart) | seeds -> R_lock, r_e -> P_eff -> F_C -> count law -> circular law; l_P -> H -> F_grav -> G_out | layout validated by sb_diagram |
| G5 | Table 11.3 (comparison) | executed values against measured anchors with relative differences and labels | values from the T2, T5, T6, E3, E4 lines of the output |
| G6 | Impression 11.1 | one push landing on the surface a structure presents (atom, proton, electron, spation) | schematic, not to scale (the span is 49 orders), not data |
