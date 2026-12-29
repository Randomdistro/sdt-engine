# Chapter 3 (edition) — criteria registered before the instrument was extended

Registered 2026-11-17. Tests V1-V2 and T1-T5 of `Textbook/examples/ch03_relay_kinematics.cpp` are carried unchanged. The edition
chapter adds the closed forms for the higher-order terms of the relay-speed deficit and for the two second-order forks.

Derivation fixed here. 1/c_far - 1/c = (1/c) [ (1-z)^-2 - 1 ] = (1/c) sum_{k>=1} (k+1) z^k. Along a straight ray with impact
parameter b, z = Om/r, r^2 = l^2 + b^2, l from -l1 to +l2 (l_i = sqrt(r_i^2 - b^2)), the k-th term is
Delta_k = ((k+1) Om^k / c) I_k with
I_1 = asinh(l1/b) + asinh(l2/b),  I_2 = (atan(l1/b) + atan(l2/b)) / b,  I_3 = (l1/r1 + l2/r2) / b^2.

| id | object | procedure | acceptance criterion |
|---|---|---|---|
| E1 | second-order term | Earth-Mars grazing geometry of T3 (Om = bridge::koppa_Sun, b = R_Sun, r1 = 1 AU, r2 = 1.523679 AU): D_exact = quadrature of the exact integrand (as T3); D1 + D2 from the closed forms | \|D_exact - D1 - D2\| <= 1e-5 D2 (the third-order term is about 2e-6 D2) |
| E2 | third-order term | same geometry | \|D_exact - D1 - D2 - D3\| <= 1e-8 D2 |
| E3 | the two forks | at z = 1e-3: [(1-z)^-2 - 1]/(2z) = 1 + 3z/2 + 2z^2 + 5z^3/2 (carried: V2); [1/(1-2z) - 1]/(2z) = 1 + 2z + 4z^2 + 8z^3 | relative 1e-11 |
| E4 | inverse relation | z = 1 - sqrt(c_far/c) against `depth_from_c_far` at z = 0.1, 0.5, 0.9 | relative 1e-14 |
Amendment before coding (same day, second): E3 as registered carried the series of 1/(1-2z) only to 8 z^3; the omitted term 16 z^4
is 1.6e-11 at z = 1e-3, larger than the registered 1e-11. E3 carries the term 16 z^4 and the tolerance is 1e-12 (omitted term
32 z^5 = 3.2e-14).

Amendment before coding (same day): a fifth row (D2/D1 equals 3 pi Om/(2 b I_1) within 1e-4) was removed. The large-r form
of the arctangent sum differs from pi by about 2.4e-3 at this geometry, so the stated tolerance was wrong, and the exact
ratio D2/D1 is an identity of the definitions. D2/D1 is reported as a value.

Instrument validation: I_2 and I_3 are validated on known integrals before use. For b = 1 and l1 = l2 = 1:
I_2 = pi/2 exactly (atan 1 + atan 1) and I_3 = sqrt2 (each l/r = 1/sqrt2), checked against the Gauss-Legendre quadrature of
the integrands 1/(l^2+1) and 1/(l^2+1)^(3/2) over [-1, 1] to 1e-12.

## Amendment, 2026-12-29: the closure $e^{-z}$

The author replaced the closure $1-z$ by $e^{-z}$ on 2026-12-28 (`laws.hpp:2866–2871`), so the criteria that tested $1-z$ no longer describe the engine. V2, T2, T3 and the inverse use $e^{-z}$: series of $e^{2z}$; T2 becomes $\ln(1+z_{\rm spec})=z_e-z_o$ and $1+z_{\rm spec}=C_o/C_e$ at the same five depths, to $10^{-14}$. Every other criterion is unchanged. The expected values are algebra of the new closure, fixed before the run was read as a result. Run 7 (`ch03_run7_output.txt`), compiled with GCC, met every criterion and is the run of record; the earlier runs are kept.
