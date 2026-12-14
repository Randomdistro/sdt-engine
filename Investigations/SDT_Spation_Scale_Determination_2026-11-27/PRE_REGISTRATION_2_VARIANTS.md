# Variant comparison — pre-registration (2026-11-27, before spation_variants.py exists)

Extends PRE_REGISTRATION.md. Route A (closure, observed Ѻ_b) is the reference value s_A; no other route is a target.

## Variant sets
1. Wake length w in the closure s = sqrt(Ѻ_b w): R_p/4, hbar/(m_p c), R_p/2, R_p, R_p/(2 pi).
2. Jam-scale n from P_eff = 5.227e31 Pa (stored) and from the engine formula 4 alpha hbar c / (pi R_p^2 r_e^2) (validation V3):
   Wien lambda_peak = b/T with P = aT^4/3 and with P = aT^4; photon-number peak lambda = 3.670e-3/T (P = aT^4/3); mean photon energy 2.701 kT (P = aT^4/3); one peak photon per n^3 (hc/(3P))^(1/4) and (hc/P)^(1/4); V_int^(1/3) with V_int = m_e c^2/P_eff.
3. Self-similarity family s = n (n/R_CMB)^p for p in {1/3, 1/2, 2/3, 1, 3/2, 2}. (p = 1/2 is the wager (n/s)^2 = R/n.)
4. Candidate nuclear scales for n: R_p, R_p/4, hbar/(m_p c), r_e (classical), hbar/(m_e c), and the jam scales of set 2.
5. Integer/pi factors f applied as n -> f n, f in {1, 1/4, 1/2, 2, 4, pi, 4 pi}.
6. Coupled era octave span: z_drag in {1060, 1090}, T_jam from each P_eff form, octaves from jam boundary to z_drag; uniform extent per octave and ruler-weighted (extent per octave doubling toward the cold end).

## Trial count (look-elsewhere)
Set 3 x set 4 x set 5 trials are enumerated and counted. The expected number of chance agreements within 2% is reported as trials x (width of the window in ln s) / (spread of ln s over the trials). A hit is reported with that expectation next to it.

## Validation before use
- V3: engine electropause form with R_p = 8.414e-16 m reproduces stored P_eff within 0.2%.
- V4: sqrt(hbar G / c^3) from CODATA G equals stored l_P within 1e-5.
- V5: s = n (n/R)^p returns exactly s_A when n is set to its solved value for each p (algebra check, 1e-12).

## Cleanliness criterion (all three required)
(i) every input MEASURED-INPUT or an SDT law; (ii) no factor beyond integers, pi and the registered set 5; (iii) s within 2% of s_A. If no variant meets all three, the output reports the nearest variants with their free choices listed and states that no clean route was found.

## Labels
COMPUTED throughout. No variant is removed after the run.
