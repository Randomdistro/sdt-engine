# Chapter 31 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: stationary-separation criteria, parameterised Mie and Morse reference families, isotope frequency scaling, parameter freedom, and route-dependent barriers. All candidate molecular curves and the two-coordinate route are SYNTHETIC constructions. Stored proton and deuteron masses supply reduced-mass ratios.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Morse second and third derivatives | Absolute error at most `1e-4` |
| T1 | Inverse-radius derivative, Mie stationary radius/depth/curvature, and positive curvature | Analytic identities within `1e-10` relative; positive curvature |
| T2 | H2/HD/D2 frequency ratios for five curve families | Relative error at most `1e-12` |
| T3 | Three-parameter Mie mapping and fourth-derivative discriminator | Mapping relative error at most `1e-10`; third derivative within `1e-3` |
| T4 | Localised route term and barrier change | Endpoint shift below `1e-12`; barrier reduction from 0.1 through 0.4 |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch31_molecular_bonding_and_reactions -Promote`
