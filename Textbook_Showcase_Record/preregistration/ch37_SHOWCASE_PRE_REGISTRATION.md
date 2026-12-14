# Chapter 37 Showcase pre-registration

Registered 18 November 2026 before the Showcase execution. Object: Lane–Emden known-answer solutions; convergence-pressure force dimensional ledger; conditional pressure-domain radius; reduced $n=3$ polytropic scaling; and luminosity-anchored energy-chain accounting. The solar luminosity is a MEASURED-INPUT anchor. The polytropic state is a SYNTHETIC reference closure. The solar source strength is OBSERVED processed ephemeris input.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Lane–Emden $(\xi_1,w_1)$ for $n=0,1,1.5,3$ | Registered relative tolerances in companion |
| T1 | Surface-integrated convergence pressure | Finite positive force; print pressure, force, resulting power scale and luminosity ratio |
| T2 | Pressure-domain radius | Relative error at most `1e-12`; stored value within `2e-3` |
| T3 | Source-length coefficient, $n=3$ scaled structure, hydrostatic identity and mass/radius scaling | Registered tolerances in companion |
| T4 | Solar-chain rate and 1-AU flux definitions | Relative error at most `1e-12` |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch37_stellar_structure -Promote`
