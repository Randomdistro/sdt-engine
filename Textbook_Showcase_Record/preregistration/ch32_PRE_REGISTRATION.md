# Chapter 32 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: cubic elastic stability, Voigt/Reuss bounds, coexistence slope, and periodic thermal penetration. Stiffness triples, phase functions and thermal-grid parameters are SYNTHETIC constructions. No measured material constants enter.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Isotropic constants and Voigt/Reuss reductions | Relative error at most `1e-14` |
| T1 | 20,000 fixed-seed cubic triples, Christoffel eigenvalues and moduli | Cholesky agrees with cubic inequalities; stable directions positive; $G_R\le G_V$ |
| T2 | Coexistence curve at 20 temperatures | $dP/dT=\Delta s/\Delta v=L/(T\Delta v)$ to relative `1e-6` |
| T3 | Crank–Nicolson periodic heat solution | Amplitude relative error at most `3e-3`; phase error at most `5e-3` rad |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch32_condensed_phases_and_materials -Promote`
