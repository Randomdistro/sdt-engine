# Age of this iteration — pre-registration (2026-11-27, before spation_age.py exists)

Hop = spation to spation. Hop length is the spation s, so no separate relay-range law enters. Age = sum over hops of the far-frame hop period. Conventions are those of M-COS-1 (cos1_clearing_factor.py, cos1_clearing_factor_results.txt): chi in present-ruler units, dtau = (1+z) dchi / c0, dchi/dz = c0 / ((1+z)^2 H_s), H_s = H0 s^beta, s = 1/(1+z).

## Question
What age follows from the hop count N = R_CMB / s (R_CMB = 9.527e26 m, class X) when the jam (T_jam = 6.7473e11 K from P_eff) is hop 1 and the present is hop N, given the stored SN-fitted law (H0 = 72.44, beta = 1.28) at low z? s cancels in N x t_hop; the question does not use a value of s.

## Families (fixed before the run)
- F0: s constant. tau = R_CMB/c0 (strict lower bound, 100.70 Gyr).
- F1: s = (m/N)^q anchored at the jam (hop 1) and now (hop N); q = ln(T_jam/T0)/ln N. Diagnostic: local slope dz/d(chi/R) at z = 0 compared with the SN-fitted H0 R_CMB / c0 (7.46). F1 is rejected if the two differ by more than a factor 2.
- F2: two regimes. beta = 1.28 for z <= z_x; above z_x, H_s continuous at z_x and exponent beta_h, solved so chi(z_jam) = R_CMB. z_x set: 1.6, 5, 20, 55 (and any larger value reported as having no solution when chi(z_x) >= R_CMB). Outputs: beta_h, tau(z_jam) (the age), tau(z = 1099), N-fraction of the z <= 1.5 span.

## Validation before use (known answers)
- V6: constant-s limit returns R_CMB/c0 = 100.70 Gyr to 1e-4.
- V7: numerical integration of tau reproduces stored tau(0.5, 1.0, 1.5) = 7.17, 15.06, 23.53 Gyr within 0.5 %.
- V8: chi(z = 1099.7) for beta = 1.28 reproduces the stored 90.00 Gpc within 0.5 %.

## Rejection and reporting rules
- R1 above (F1).
- R2: any F2 result below 100.70 Gyr is inconsistent with the strict bound and is reported as an error of the instrument.
- Ages are COMPUTED conditional on: SN-fitted low-z law (CALIBRATED(2), Pantheon+ processed, diagonal errors), R_CMB (class X), T_jam from the stored P_eff. The transition redshift z_x is a free choice; every value in the set is reported, none dropped.
- No age is quoted as a single number unless it is insensitive to z_x across the set; otherwise the range is reported.
- The BAO bracket (step 4) is not used here as a constraint; it is a separate test.

## Labels
COMPUTED throughout; contaminating inputs listed above.
