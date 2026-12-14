# Spation scale determination — pre-registration (2026-11-27)

Author: James Christopher Tyndall, Melbourne. Direct execution; no delegated output.

## Question
Which measured quantities constrain the spation length s (the scale that replaces the stored l_P), and what value of s does each imply?
The stored CODATA l_P (laws.hpp:99) is not an input to any route. It is used only as a comparison value in the last table.

## Routes (fixed before the instrument is run)
- A (closure). Ѻ_b = G m_p / c² is an OBSERVED baryon Ѻ (Cavendish G enters as a measurement of Ѻ_b, never as a law input). Closure Ѻ_b = s² / w with w = R_p/4 (laws.hpp:1112-1120). s_A = sqrt(Ѻ_b w).
- B (jam self-similarity). From P_eff (laws.hpp:473): T_j = (3 P_eff / a)^(1/4); n_W = b / T_j (Wien), n_1 = (hc / 3P_eff)^(1/4) (one peak photon per n^3). Wager (n/s)^2 = R_CMB/n, so s_B = sqrt(n^3 / R_CMB).
- C (convergence-pressure match). The relay pressure at the spation scale, P_conv = N u_CMB with N = R_CMB / s (laws.hpp:264, 288), equals P_eff. s_C = R_CMB u_CMB / P_eff.
- D (BAO angle). Hop count of the coupled era N_BAO = r_d / ((c_s/c) s) with r_d = 136.11 Mpc (cos1_bao_afterimage_results.txt). Observable used: fraction N_BAO / N_total.
- E (H-alpha drag). z_g = Ѻ_Sun / R_Sun applied to line wavelengths; drag velocity z_g c.

## Sensitivity rule (instrument)
For each observable O in {Halpha drag, D_M H/c shape, BAO hop fraction, G_out = c^2 s^2/(w m_p), P_conv, koppa_per_baryon, V_disp_e = 3 m_e c^2 s / (u_CMB R_CMB)} the log-slope d ln O / d ln s is evaluated by finite difference over s in [1e-36, 1e-30] m using the engine's formulas. A route constrains s only if |slope| > 0.01. A route with slope 0 is reported as carrying no information on s, not as agreeing with any value.

## Validation before use (known answers)
- V1: with s = 1.616255e-35 m, N = R_CMB/s = 5.894e61 (relative 1e-3), koppa_per_baryon = s^2/(R_p/4) = 1.2418e-54 m (relative 2e-3 of laws.hpp:1120 comment value 1.2419e-54).
- V2: finite-difference slope recovers exactly +2 for f = s^2, -1 for f = 1/s, 0 for a constant (tolerance 1e-6).

## Rejection criteria (each class is populated)
- R1: two constraining routes agree if their s differ by less than a factor 2. Fewer than two agreeing constraining routes means s is not determined jointly; it is reported route by route.
- R2: a route whose implied closure gives Ѻ_b differing from the OBSERVED Ѻ_b by more than 10% is inconsistent with route A within this registration.

## Labels
Constants and measured rows: MEASURED-INPUT. Route values: COMPUTED. No value is tuned. No route is dropped after seeing results.
