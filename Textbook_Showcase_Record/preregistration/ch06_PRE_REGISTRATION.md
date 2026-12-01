# Chapter 6 (edition) - criteria registered before the instrument was extended

Registered 2026-11-17. Carried unchanged from `Textbook/examples/ch06_state_dimensions_and_metrology.cpp`: V0, V0r, V1-V3
(helpers, rational helpers, Wien roots, dimension algebra, Planck integral and Wien constant), T1 (32 relations homogeneous;
the three dimensionally inconsistent relations are kept as the negative controls of the checker and renamed so), T2 (four
dimension matrices), T3 (redundancies of the stored constants), T4 (thermal chain), T5 (coverage of the classification table, now
reading Textbook_Showcase/sources/MEASURED_CLASSIFICATION.md, whose notes were recast; identifiers unchanged).

Derivations fixed here. (a) The spectral radiance maximum in the variable with measure x^(n-2) dx, i.e. the maximum of
x^n/(e^x - 1), satisfies (n - x) e^x = n. n = 3 (per unit frequency), n = 4 (per unit logarithmic interval, equal for frequency and
wavelength), n = 5 (per unit wavelength). Literature values x_3 = 2.821439372, x_4 = 3.920690395, x_5 = 4.965114232.
(b) int_0^inf x^2/(e^x - 1) dx = 2 zeta(3) = 2.404113806319188; photon number density n_gamma = (2 zeta(3)/pi^2) (k_B T / (hbar c))^3;
mean photon energy <E> = u/n_gamma = pi^4/(30 zeta(3)) k_B T = 2.701178 k_B T.

| id | object | procedure | acceptance criterion |
| --- | --- | --- | --- |
| E1 | peak per logarithmic interval | root of (4-x)e^x = 4 against 3.920690395; golden-section maximum of x^4/(e^x-1) against the root; lambda_4 = hc/(x_4 k_B T_CMB) | root: 1e-9 relative; maximiser 1e-7 relative; lambda_4 / lambda_5 = x_5/x_4 to 1e-12 |
| E2 | photon-number integral | integral of x^2/(e^x-1) over [0, 80] by quadrature against 2 zeta(3) with zeta(3) = 1.2020569031595942 | 1e-12 relative |
| E3 | photon number and mean energy at T_CMB | n_gamma from (2 zeta(3)/pi^2)(k_B T/(hbar c))^3 against (8 pi/(hc)^3)(k_B T)^3 x the quadrature of E2; <E>/(k_B T) = u_planck/(n_gamma k_B T) against pi^4/(30 zeta(3)) | 1e-12 relative |
