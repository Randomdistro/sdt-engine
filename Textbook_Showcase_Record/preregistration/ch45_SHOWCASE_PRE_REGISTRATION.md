# Chapter 45 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: additive and tick-ratio endpoint conventions, composition across intermediate states, first-order branch difference, solar surface-to-AU numerical comparison, and recurrence-count bookkeeping. Solar source length, solar radius, AU and $c$ use stored engine/IAU values. Endpoint grids and frequency-count example are SYNTHETIC. No measured line shift is loaded.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Convention A/B known endpoint values | Relative error at most `1e-14` |
| T1 | $z_B/z_A=1/(1-z_e)$ on endpoint grid | Relative error at most `1e-12` |
| T2 | Three-state composition | B multiplicative; A additive; cross-residuals match analytic products |
| T3 | Difference scaling with depth | Log-log slope in `[0.99,1.02]` |
| T4 | Recurrence-count identity and solar matched example | Count identity error at most `1e-12`; convention difference in `[1e-3,2e-3]` m/s |
| T5 | Strong-depth convention behavior | A bounded by one; B monotone; $B(0.999,0)=999$ |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch45_pressure_origin_redshift -Promote`

## Amendment, 2026-12-29: the closure $e^{-z}$

The author replaced the closure $1-z$ by $e^{-z}$ on 2026-12-28 (`laws.hpp:2866–2871`), so the criteria that tested $1-z$ no longer describe the engine. Convention B is $e^{z_e-z_o}-1$; T1 and T3 test $\ln(1+z_B)=z_A$; the solar difference is $\tfrac12c(z_e-z_o)^2$; T5 tests that the shift is finite and the tick rate positive for $z_e=0.1$ to $5$, and $z_B(1,0)=e-1$. Every other criterion is unchanged. The expected values are algebra of the new closure, fixed before the run was read as a result. Run 8 (`ch45_run8_output.txt`), compiled with GCC, met every criterion and is the run of record; the earlier runs are kept.
