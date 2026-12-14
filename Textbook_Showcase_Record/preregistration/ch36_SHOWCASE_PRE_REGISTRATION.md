# Chapter 36 Showcase pre-registration

Registered 18 November 2026 before the Showcase execution. Object: nine-body integration from J2000 ephemeris state vectors and published source parameters; comparison against DE441 at 360, 1800, 3650 and 7300 days; step refinement; weighted-momentum ledger; and input sensitivity. Horizons data are OBSERVED processed inputs. Perturbation cases are SYNTHETIC. The comparison tests the engine kernel and integrator conditional on fitted ephemeris inputs.

| ID | Registered check | Acceptance |
|---|---|---|
| V1 | Horizons row count, epoch and published source parameter | Exact registered values |
| V2 | Two-body RK4 return | Relative position error at most `1e-9` |
| T1 | Mercury step refinement from 0.125 to 0.0625 d | Angular difference at most 0.1 arcsec |
| T2 | Eight planetary-system positions at four epochs | Angular error at most 60 arcsec and distance error at most `1e-5` |
| T3 | Weighted momentum change and barycentre drift | Momentum change at most `1e-12`; drift agreement within `1e-9 AU` |
| T4 | Three source/initial-state perturbations | Report resulting position changes |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch36_solar_system_tests -Promote`
