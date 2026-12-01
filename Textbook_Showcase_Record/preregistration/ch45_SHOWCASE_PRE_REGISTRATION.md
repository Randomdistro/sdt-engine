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
