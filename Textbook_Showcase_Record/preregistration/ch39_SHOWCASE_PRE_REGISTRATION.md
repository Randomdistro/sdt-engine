# Chapter 39 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: inverse-speed series, straight-path delay, Bouguer ray integral, weak-depth bending coefficients, and second-order branch comparison. Solar boundary values use stored engine constants. Epsilon-index and polynomial profile coefficients are SYNTHETIC constructions. No measured delay or deflection enters the computation.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Path integral and Bouguer known profiles | Registered tolerances in companion |
| T1 | Delay identity, endpoint form and second-order remainder | Registered tolerances in companion |
| T2 | First-order bending coefficient | Within `4e-5` of 4 |
| T3 | Quadratic profile coefficient dependence | Linear increments within 1%; active and alternate branches differ |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch39_lensing_and_propagation_delay -Promote`

## Amendment, 2026-12-29: the closure $e^{-z}$

The author replaced the closure $1-z$ by $e^{-z}$ on 2026-12-28 (`laws.hpp:2866–2871`), so the criteria that tested $1-z$ no longer describe the engine. T1 uses the series of $e^{2z}$ (limit $0.7z^4$) and the second-order term $2\varpi^2/c$; T2 and T3 use the index $e^{2\varpi/r}$; tolerances unchanged. Every other criterion is unchanged. The expected values are algebra of the new closure, fixed before the run was read as a result. Run 6 (`ch39_run6_output.txt`), compiled with GCC, met every criterion and is the run of record; the earlier runs are kept.
