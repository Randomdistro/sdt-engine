# Spation scale determination — assessment (2026-11-27)

Pre-registration: PRE_REGISTRATION.md. Instrument: spation_scale.py. Output of record: spation_scale_run.txt. Validation V1, V2 met before routes were reported.

## Results (COMPUTED unless marked)
1. The BAO hop fraction, the H-alpha drag (636.3 m/s) and the D_M H/c shape have slope d ln O / d ln s = 0 over s in [1e-36, 1e-30] m. They carry no information on s in the present formulation: the BAO fraction N_BAO/N_total = r_d/((c_s/c) R_CMB) = 0.0076 for every s. This is a property of the formulation, not an agreement or disagreement with any s.
2. Observables that depend on s: G_out (slope +2), koppa_per_baryon (+2), P_conv (-1), V_disp_e (+1).
3. Route A (closure, Ѻ_b observed from G m_p/c², w = R_p/4): s = 1.6164e-35 m, ratio 1.00010 to the stored CODATA l_P. Not an input: the closure reproduces it because R_p/4 = 2.1035e-16 m equals hbar/(m_p c) = 2.1031e-16 m to 0.02%.
4. Route B (jam self-similarity): s = 9.12e-36 (Wien) and 1.49e-35 (one photon per n^3), i.e. 0.564 and 0.924 of route A. Within the factor-2 criterion R1; implied Ѻ_b is 0.318 and 0.853 of the observed value.
5. Route C (P_conv = P_eff): s = 7.6e-19 m. Implied Ѻ_b is 2.2e33 times the observed value: rejection criterion R2 met. The Law I relay pressure at the spation scale is not the electropause pressure with this N.

## Scope and limitations
- Route A depends on the wake length w = R_p/4. s scales as sqrt(w). A different closure for a surface-only spation moves s by the square root of the change in w.
- Contaminating-input trace for route A: G (CODATA 2022) — measured by torsion balance, entered at spation_scale.py as G_OBS, used as an observed value of Ѻ_b = G m_p/c². Direction of derivation unchanged: G is a measurement of Ѻ_b, not a law input.
- Route B depends on the bath-pressure factor (P = u/3) and on R_CMB (class X, laws.hpp:198). s_B varies by 1.5 across the two readings.
- The BAO and drag data can fix s only after a rule gives N_BAO in hops independently of a length conversion (relay-range law L(s)).

## Variant comparison (PRE_REGISTRATION_2_VARIANTS.md; output spation_variants_run.txt; V3-V5 met)
1. Closure wake: s = sqrt(Ѻ_b w) gives 1.6163e-35 m for w = hbar/(m_p c) (identically sqrt(hbar G/c^3)) and 1.6164e-35 m for w = R_p/4. R_p/(hbar/(m_p c)) = 4.0008, so R_p = 4 hbar/(m_p c) to 0.02%, inside the R_p uncertainty (about 0.2%). Relation: s = (hbar/(m_p c)) sqrt(alpha_G), alpha_G = G m_p^2/(hbar c) = 5.906e-39 (OBSERVED via G). Other wakes (R_p/2, R_p, R_p/(2 pi)) give 1.41, 2.00, 0.80 of l_P.
2. Jam scale from P_eff: nine variants span 1.16-10.4 fm and 37.45-37.85 octaves above T_CMB; the spread is set by the pressure form (P = u/3 or u) and the choice of characteristic wavelength.
3. Self-similarity exponent gamma (s = n (n/R)^gamma; P is reserved for pressure): only gamma = 1/2 puts any jam scale within a factor 2 of the required n* (6.29 fm; candidates 0.68-1.65 n*). For gamma = 1/3, 2/3, 1, 3/2, 2 the candidates miss by 4 to 22 decades. gamma = 1/2 is the wager (n/s)^2 = R/n.
4. 588 trials (9+5 scales x 6 exponents x 7 factors): none within 2% of s_A; expected chance hits within 2% is 0.13. Nearest: one peak photon per n^3 with P = u/3, s/s_A = 0.924.
5. Coupled era: 27.8 octaves from the jam boundary to z_drag (27.80 at 1060, 27.76 at 1090); uniform extent 8.5 Mpc per octave; if the ruler scales with T the last octave holds half of r_d (118 Mpc). z_drag choice is immaterial.

Cleanliness criterion: the closure route with w = hbar/(m_p c) or R_p/4 meets (i)-(iii), and it is the statement l_P = sqrt(hbar G/c^3) with G read as a measurement of Ѻ_b. No route independent of the observed Ѻ_b met the criterion.

## Next
1. Derive the bath pressure and photon content of the jam state natively; to land on s_A with gamma = 1/2 the jam scale must be 6.29 fm (a 5% shift from the one-photon reading, a pressure factor 2.43 in place of 3).
2. Write the relay-range law L(s); then N_BAO and the drag at lookback become functions of s.

## Age of this iteration (PRE_REGISTRATION_3_AGE.md; spation_age.py; spation_age_run.txt; V6-V8 met)
1. Hop = spation to spation: age = sum of far-frame hop periods. For constant s and constant c, N x t_hop = R_CMB/c0 = 100.70 Gyr for any s (checked at 3e-36, 1.6e-35, 1e-30, 1e-20 m). This is the crossing time of a constant-c, constant-s lattice over R_CMB. No law binds it: it rests on R_CMB (class X, imported distance), c <= c0 earlier (fork A of M-COS-1) and constant-size hops. It is not a bound on the age; the earlier wording 'strict lower bound' (taken from M-COS-1.md item 7) is withdrawn, as is the statement that `cosmology.hpp:135` age_SDT_Gyr = 48.0 contradicts it.
2. F1 (single power law s = (m/N)^q anchored at the jam and now): q = 0.1845, local slope 0.184 against 7.460 from the SN-fitted H0 R_CMB/c0; ratio 40.4: rejected (R1). The 123.5 Gyr estimate quoted in conversation from this family is withdrawn.
3. F2 (beta = 1.28 to z_x, beta_h solved so chi(z_jam) = R_CMB): age = 3.1e10 Gyr (z_x = 1.6), 3.1e9 (z_x = 5), 8.0e4 (z_x = 20); no solution at z_x >= 55 (chi(z_x) reaches R_CMB). The age is not insensitive to z_x: no single value is quoted. Tau to z = 1099 spans 3.9e3 to 7.1e3 Gyr over the same set.
4. Reading: under the fork-A ladder the age is dominated by the earliest hops, where c = c0 (T0/T)^2 is smallest, and it is set by z_x. No z_x-independent statement about the age was found.
5. Contaminating inputs: SN-fitted low-z law (CALIBRATED(2), Pantheon+ processed, diagonal errors), R_CMB (class X), T_jam from stored P_eff.

## Grade of route A (2026-11-27, deep dive S1; GATEWAY_BEHAVIOURAL §3.8)
Route A: provenance SHARED-INPUT; discrimination: not discriminating (the value equals the CODATA ℓ_P because both rest on G). contaminating input: G (CODATA 2022) — measured via torsion-balance determinations — enters at spation_scale.py `G_OBS`. It is a determination of s from one observed koppa (Ѻ_b = G m_p/c²) and the FLM07 lock wake, not a downgrade. A conversational statement that route A was "withdrawn as circular" is itself withdrawn: agreement with the textbook form of Ѻ_b is not a reason to downgrade. Proposal to carry it into the engine: `../SDT_Deep_Dive_2026-11-27/PROPOSALS.md` P3.
